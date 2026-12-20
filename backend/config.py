
"""
WinterShield AI - Application Configuration

Central configuration for AWS services and AI settings.
"""

import os


# ============================================
# 1. AWS CONFIGURATION
# ============================================

AWS_REGION = os.getenv(
    "AWS_DEFAULT_REGION",
    "ap-south-1"
)


# ============================================
# 2. AMAZON BEDROCK CONFIGURATION
# ============================================

BEDROCK_MODEL_ID = os.getenv(
    "BEDROCK_MODEL_ID",
    "apac.amazon.nova-lite-v1:0"
)

BEDROCK_MAX_TOKENS = int(
    os.getenv("BEDROCK_MAX_TOKENS", "500")
)

BEDROCK_TEMPERATURE = float(
    os.getenv("BEDROCK_TEMPERATURE", "0.4")
)


# ============================================
# 3. AI CONVERSATION CONFIGURATION
# ============================================

MAX_CHAT_MESSAGE_LENGTH = 2000

MAX_CONVERSATION_MESSAGES = 10


# ============================================
# 4. FRONTEND CONFIGURATION
# ============================================

DEFAULT_CORS_ORIGINS = (
    "http://localhost:5500,"
    "http://127.0.0.1:5500,"
    "https://wintershield-ai-240brc.amplify.app"
)

CORS_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "CORS_ORIGINS",
        DEFAULT_CORS_ORIGINS
    ).split(",")
    if origin.strip()
]
