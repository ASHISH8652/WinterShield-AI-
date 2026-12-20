
"""
WinterShield AI - Amazon Bedrock Integration

Creates a reusable Bedrock Runtime client.
"""

import boto3

from botocore.config import Config

from backend.config import AWS_REGION


# ============================================
# 1. BEDROCK CLIENT CONFIGURATION
# ============================================

BEDROCK_CLIENT_CONFIG = Config(
    region_name=AWS_REGION,
    retries={
        "max_attempts": 3,
        "mode": "standard"
    },
    connect_timeout=10,
    read_timeout=60
)


# ============================================
# 2. CREATE BEDROCK RUNTIME CLIENT
# ============================================

bedrock_client = boto3.client(
    service_name="bedrock-runtime",
    region_name=AWS_REGION,
    config=BEDROCK_CLIENT_CONFIG
)
