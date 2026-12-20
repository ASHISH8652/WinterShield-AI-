
"""
WinterShield AI - DynamoDB Integration

Creates a reusable Amazon DynamoDB connection
using the configured AWS credentials and region.
"""

import boto3
from botocore.config import Config

from backend.config import AWS_REGION


# ============================================
# 1. DYNAMODB CONNECTION CONFIGURATION
# ============================================

DYNAMODB_CONFIG = Config(
    retries={
        "max_attempts": 3,
        "mode": "standard"
    },
    connect_timeout=10,
    read_timeout=20
)


# ============================================
# 2. CREATE DYNAMODB RESOURCE
# ============================================

dynamodb = boto3.resource(
    service_name="dynamodb",
    region_name=AWS_REGION,
    config=DYNAMODB_CONFIG
)


# ============================================
# 3. DYNAMODB CLIENT
# ============================================

dynamodb_client = dynamodb.meta.client
