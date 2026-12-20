
"""
WinterShield AI - AWS Lambda Entry Point

Mangum adapts the FastAPI application for AWS Lambda
and Amazon API Gateway.
"""

from mangum import Mangum

from backend.main import app


# AWS Lambda handler
handler = Mangum(app)
