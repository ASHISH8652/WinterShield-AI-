
"""
WinterShield AI - DynamoDB Service

Provides reusable references to WinterShield AI database tables
and verifies DynamoDB connectivity.
"""

from backend.integrations.dynamodb_client import (
    dynamodb,
    dynamodb_client
)


# ============================================
# 1. WINTERSHIELD DATABASE TABLES
# ============================================

centres_table = dynamodb.Table("WinterCentres")
inventory_table = dynamodb.Table("WinterInventory")
requests_table = dynamodb.Table("WinterRequests")


# ============================================
# 2. TEST DYNAMODB CONNECTION
# ============================================

def test_dynamodb_connection():
    """
    Verify that all three DynamoDB tables are accessible.

    Returns each table's current status.
    """

    tables = [
        centres_table,
        inventory_table,
        requests_table
    ]

    results = []

    for table in tables:

        response = dynamodb_client.describe_table(
            TableName=table.name
        )

        results.append({
            "table": table.name,
            "status": response["Table"]["TableStatus"]
        })

    return results
