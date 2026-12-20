
"""
WinterShield AI - Main FastAPI Application

Provides APIs for:
- Winter risk assessment
- Live weather and air-quality data
- Winter assistance centres
- Winter resource inventory
- Assistance requests and tracking
- Amazon Bedrock AI Assistant with local fallback
- Environmental context for AI recommendations
"""

import logging

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from botocore.exceptions import ClientError, BotoCoreError

from backend.config import (
    CORS_ORIGINS,
    MAX_CHAT_MESSAGE_LENGTH,
    MAX_CONVERSATION_MESSAGES,
)

from backend.services.risk_engine import calculate_winter_risk
from backend.services.environment_service import get_environment_data

from backend.services.ai_service import ask_winter_assistant
from backend.services.fallback_ai_service import get_fallback_response

from backend.services.assistance_service import (
    get_all_centres,
    get_all_inventory,
    create_assistance_request,
    get_request_by_id
)


# ============================================
# 1. APPLICATION CONFIGURATION
# ============================================

logger = logging.getLogger(__name__)

app = FastAPI(
    title="WinterShield AI",
    description="Winter Safety Intelligence API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================
# 2. REQUEST DATA MODELS
# ============================================

class RiskRequest(BaseModel):

    temperature: float = Field(..., ge=-50, le=60)
    visibility: float = Field(..., ge=0, le=100000)
    aqi: float = Field(..., ge=0, le=1000)
    wind_speed: float = Field(..., ge=0, le=500)


class AssistanceRequest(BaseModel):

    resource: str = Field(
        ...,
        min_length=2,
        max_length=50
    )

    quantity: int = Field(
        ...,
        ge=1,
        le=100
    )

    location: str = Field(
        ...,
        min_length=2,
        max_length=150
    )

    description: str = Field(
        default="",
        max_length=500
    )


class ConversationMessage(BaseModel):

    role: str = Field(
        ...,
        pattern="^(user|assistant)$"
    )

    content: str = Field(
        ...,
        min_length=1,
        max_length=MAX_CHAT_MESSAGE_LENGTH
    )


class EnvironmentalContext(BaseModel):

    location: str = Field(
        default="Unknown",
        min_length=1,
        max_length=150
    )

    temperature: float | None = Field(
        default=None,
        ge=-50,
        le=60
    )

    visibility: float | None = Field(
        default=None,
        ge=0,
        le=100000
    )

    aqi: float | None = Field(
        default=None,
        ge=0,
        le=1000
    )

    wind_speed: float | None = Field(
        default=None,
        ge=0,
        le=500
    )

    risk_level: str | None = Field(
        default=None,
        max_length=30
    )


class ChatRequest(BaseModel):

    message: str = Field(
        ...,
        min_length=1,
        max_length=MAX_CHAT_MESSAGE_LENGTH
    )

    conversation_history: list[ConversationMessage] = Field(
        default_factory=list,
        max_length=MAX_CONVERSATION_MESSAGES
    )

    environmental_context: EnvironmentalContext | None = None


# ============================================
# 3. HEALTH CHECK API
# ============================================

@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "project": "WinterShield AI"
    }


# ============================================
# 4. WINTER RISK ASSESSMENT API
# ============================================

@app.post("/risk")
def get_winter_risk(data: RiskRequest):

    result = calculate_winter_risk(
        temperature=data.temperature,
        visibility=data.visibility,
        aqi=data.aqi,
        wind_speed=data.wind_speed
    )

    return result


# ============================================
# 5. LIVE ENVIRONMENT AND RISK API
# ============================================

@app.get("/risk/live")
async def get_live_risk(
    latitude: float,
    longitude: float
):

    if not -90 <= latitude <= 90:

        raise HTTPException(
            status_code=400,
            detail="Invalid latitude"
        )

    if not -180 <= longitude <= 180:

        raise HTTPException(
            status_code=400,
            detail="Invalid longitude"
        )

    environment = await get_environment_data(
        latitude,
        longitude
    )

    risk = calculate_winter_risk(
        temperature=environment["temperature"],
        visibility=environment["visibility"],
        aqi=environment["aqi"],
        wind_speed=environment["wind_speed"]
    )

    return {
        "location": {
            "latitude": latitude,
            "longitude": longitude
        },
        "environment": environment,
        "risk_assessment": risk
    }


# ============================================
# 6. WINTER HELP NETWORK API
# ============================================

@app.get("/centres")
def get_centres():

    return get_all_centres()


@app.get("/inventory")
def get_inventory():

    return get_all_inventory()


# ============================================
# 7. ASSISTANCE REQUEST API
# ============================================

@app.post("/requests")
def submit_assistance_request(data: AssistanceRequest):

    allowed_resources = [
        "Blankets",
        "Warm Clothes"
    ]

    if data.resource not in allowed_resources:

        raise HTTPException(
            status_code=400,
            detail="Unsupported resource type."
        )

    request = create_assistance_request(
        data.model_dump()
    )

    return {
        "message": "Demonstration request received.",
        "request": request,
        "notice": (
            "This is a prototype request only. "
            "No real assistance has been arranged."
        )
    }


@app.get("/requests/{request_id}")
def check_assistance_request(request_id: str):

    request = get_request_by_id(request_id)

    if request is None:

        raise HTTPException(
            status_code=404,
            detail="Assistance request not found."
        )

    return request



# ============================================
# 8. WINTERSHIELD AI ASSISTANT
# ============================================

@app.post("/chat")
def chat_with_winter_assistant(data: ChatRequest):

    history = [
        message.model_dump()
        for message in data.conversation_history
    ]

    # ========================================
    # 8.1 PREPARE ENVIRONMENTAL CONTEXT
    # ========================================

    environmental_context = None

    assistant_message = data.message

    if data.environmental_context is not None:

        environmental_context = (
            data.environmental_context.model_dump(
                exclude_none=True
            )
        )

        context_details = [
            f"{key.replace('_', ' ').title()}: {value}"
            for key, value in environmental_context.items()
        ]

        assistant_message = (
            "Use the following environmental information "
            "when answering the user's question. "
            "Do not assume missing values, invent readings, "
            "or guarantee that conditions are safe.\n\n"
            "Environmental information:\n"
            + "\n".join(context_details)
            + "\n\nUser question:\n"
            + data.message
        )

    # ========================================
    # 8.2 TRY AMAZON BEDROCK FIRST
    # ========================================

    try:

        response = ask_winter_assistant(
            assistant_message,
            conversation_history=history
        )

        response["mode"] = "AMAZON_BEDROCK"

        return response

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except ClientError as error:

        error_details = error.response.get("Error", {})
        metadata = error.response.get("ResponseMetadata", {})

        logger.error(
            "Amazon Bedrock request failed. "
            "Code: %s, Message: %s, Request ID: %s",
            error_details.get("Code"),
            error_details.get("Message"),
            metadata.get("RequestId")
        )

        # ========================================
        # 8.3 USE CONTEXT-AWARE LOCAL FALLBACK
        # ========================================

        logger.warning(
            "Switching to local winter safety fallback."
        )

        return get_fallback_response(
            data.message,
            conversation_history=history,
            environmental_context=environmental_context
        )

    except BotoCoreError:

        logger.exception(
            "Amazon Bedrock connection failed."
        )

        # ========================================
        # 8.4 CONNECTION FAILURE FALLBACK
        # ========================================

        return get_fallback_response(
            data.message,
            conversation_history=history,
            environmental_context=environmental_context
        )


# ============================================
# END OF WINTERSHIELD AI APPLICATION
# ============================================
