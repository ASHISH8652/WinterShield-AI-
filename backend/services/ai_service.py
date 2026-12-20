
"""
WinterShield AI - Personal AI Assistant

Uses Amazon Bedrock Converse API with Amazon Nova Lite.
Supports multi-turn conversations and winter safety guidance.
"""

from botocore.exceptions import ClientError

from backend.config import (
    BEDROCK_MODEL_ID,
    BEDROCK_MAX_TOKENS,
    BEDROCK_TEMPERATURE,
    MAX_CHAT_MESSAGE_LENGTH,
    MAX_CONVERSATION_MESSAGES,
)

from backend.integrations.bedrock_client import bedrock_client


# ============================================
# 1. AI ASSISTANT SYSTEM INSTRUCTIONS
# ============================================

SYSTEM_PROMPT = """
You are WinterShield AI, a friendly personal winter safety assistant.

Your responsibilities:
1. Have natural, helpful conversations with users.
2. Explain cold weather, fog, air quality and visibility risks.
3. Provide practical winter safety precautions.
4. Help users understand when they should seek assistance.
5. Explain how users can use the WinterShield Help Network.
6. Use previous conversation messages to understand follow-up questions.
7. Personalise answers using context explicitly provided to you.

Conversation rules:
- Maintain context throughout the conversation.
- Do not ask users to repeat information they have already provided.
- Ask relevant follow-up questions when necessary.
- Use simple, friendly and understandable language.
- Respond in English or Odia when requested.
- Never pretend to remember information outside the supplied conversation.

Safety rules:
- Never diagnose diseases or medical conditions.
- Never prescribe medicines or dosages.
- Never replace qualified healthcare professionals.
- Never guarantee that travelling or outdoor activities are safe.
- For emergencies, advise users to contact local emergency services.
- Never invent assistance centres or available resources.
- Clearly distinguish demonstration data from verified information.
- Never claim access to live information unless supplied in the context.
"""


# ============================================
# 2. GENERATE PERSONAL AI RESPONSE
# ============================================

def ask_winter_assistant(user_message, conversation_history=None):

    # Validate the latest user message
    if not isinstance(user_message, str) or not user_message.strip():
        raise ValueError("Please enter a valid message.")

    if len(user_message) > MAX_CHAT_MESSAGE_LENGTH:
        raise ValueError(
            f"Message must not exceed {MAX_CHAT_MESSAGE_LENGTH} characters."
        )

    if conversation_history is None:
        conversation_history = []

    if not isinstance(conversation_history, list):
        raise ValueError("Invalid conversation history.")

    if len(conversation_history) > MAX_CONVERSATION_MESSAGES:
        raise ValueError(
            f"Only the latest {MAX_CONVERSATION_MESSAGES} "
            "conversation messages are allowed."
        )

    messages = []

    # Validate and prepare previous conversation messages
    for item in conversation_history:

        if not isinstance(item, dict):
            raise ValueError("Invalid conversation message.")

        role = item.get("role")
        content = item.get("content")

        if role not in ("user", "assistant"):
            raise ValueError("Invalid conversation role.")

        if not isinstance(content, str) or not content.strip():
            raise ValueError("Invalid conversation content.")

        if len(content) > MAX_CHAT_MESSAGE_LENGTH:
            raise ValueError("Conversation message is too long.")

        # Bedrock requires alternating user and assistant messages.
        if messages and messages[-1]["role"] == role:
            raise ValueError("Conversation messages must alternate roles.")

        messages.append({
            "role": role,
            "content": [{"text": content.strip()}]
        })

    # Previous conversation must end with an assistant response.
    if messages and messages[-1]["role"] != "assistant":
        raise ValueError(
            "Conversation history must end with an assistant message."
        )

    # Add the latest user message
    messages.append({
        "role": "user",
        "content": [{"text": user_message.strip()}]
    })

    # ============================================
    # 3. AMAZON BEDROCK CONVERSE API
    # ============================================

    try:

        response = bedrock_client.converse(
            modelId=BEDROCK_MODEL_ID,

            system=[
                {
                    "text": SYSTEM_PROMPT
                }
            ],

            messages=messages,

            inferenceConfig={
                "maxTokens": BEDROCK_MAX_TOKENS,
                "temperature": BEDROCK_TEMPERATURE
            }
        )

        answer = response["output"]["message"]["content"][0]["text"]

        return {
            "success": True,
            "assistant": "WinterShield AI",
            "response": answer,
            "model": BEDROCK_MODEL_ID
        }

    except ClientError:
        # Let the API layer handle AWS errors safely.
        raise
