
"""
WinterShield AI - Winter Help Network

DynamoDB-backed prototype assistance directory and request service.

All centre and inventory records are demonstration data.
They do not represent verified real-world services.
"""

from datetime import datetime, timezone
from uuid import uuid4

from backend.services.dynamodb_service import (
    centres_table,
    inventory_table,
    requests_table
)


# ============================================
# 1. DEMONSTRATION CENTRE DATA
# ============================================

DEMO_CENTRES = [
    {
        "centre_id": "DEMO-001",
        "name": "Demo Winter Support Centre 01",
        "location": "Bhubaneswar (demonstration record)",
        "description": "Example winter assistance centre.",
        "is_demo": True
    },
    {
        "centre_id": "DEMO-002",
        "name": "Demo Winter Support Centre 02",
        "location": "Puri (demonstration record)",
        "description": "Example winter assistance centre.",
        "is_demo": True
    }
]


# ============================================
# 2. DEMONSTRATION INVENTORY DATA
# ============================================

DEMO_INVENTORY = [
    {
        "inventory_id": "INV-DEMO-001",
        "centre_id": "DEMO-001",
        "resource": "Blankets",
        "quantity": 50,
        "unit": "pieces",
        "is_demo": True
    },
    {
        "inventory_id": "INV-DEMO-002",
        "centre_id": "DEMO-001",
        "resource": "Warm Clothes",
        "quantity": 30,
        "unit": "sets",
        "is_demo": True
    },
    {
        "inventory_id": "INV-DEMO-003",
        "centre_id": "DEMO-002",
        "resource": "Blankets",
        "quantity": 25,
        "unit": "pieces",
        "is_demo": True
    },
    {
        "inventory_id": "INV-DEMO-004",
        "centre_id": "DEMO-002",
        "resource": "Warm Clothes",
        "quantity": 15,
        "unit": "sets",
        "is_demo": True
    }
]


# ============================================
# 3. SEED DEMONSTRATION DATA INTO DYNAMODB
# ============================================

def seed_demo_data():
    """
    Insert demonstration records into DynamoDB.

    Existing records are not duplicated or overwritten.
    """

    for centre in DEMO_CENTRES:
        existing = centres_table.get_item(
            Key={"centre_id": centre["centre_id"]}
        )

        if "Item" not in existing:
            centres_table.put_item(Item=centre)

    for stock in DEMO_INVENTORY:
        existing = inventory_table.get_item(
            Key={"inventory_id": stock["inventory_id"]}
        )

        if "Item" not in existing:
            inventory_table.put_item(Item=stock)

    return {
        "message": "Demonstration data checked and seeded.",
        "centres": len(DEMO_CENTRES),
        "inventory_records": len(DEMO_INVENTORY)
    }


# ============================================
# 4. PAGINATED DATABASE SCAN
# ============================================

def _scan_all_items(table):
    """
    Retrieve all records from a DynamoDB table.

    Handles pagination so large tables are not
    limited to the first scan response.
    """

    items = []

    response = table.scan()
    items.extend(response.get("Items", []))

    while "LastEvaluatedKey" in response:
        response = table.scan(
            ExclusiveStartKey=response["LastEvaluatedKey"]
        )

        items.extend(response.get("Items", []))

    return items


# ============================================
# 5. GET ALL ASSISTANCE CENTRES
# ============================================

def get_all_centres():

    return {
        "data_type": "DEMONSTRATION DATA",
        "centres": _scan_all_items(centres_table)
    }


# ============================================
# 6. GET RESOURCE INVENTORY
# ============================================

def get_all_inventory():

    return {
        "data_type": "DEMONSTRATION DATA",
        "inventory": _scan_all_items(inventory_table)
    }


# ============================================
# 7. CREATE AN ASSISTANCE REQUEST
# ============================================

def create_assistance_request(request_data):
    """
    Save a demonstration assistance request in DynamoDB.

    Each request receives a unique identifier.
    """

    if not isinstance(request_data, dict):
        raise ValueError("Invalid assistance request.")

    resource = request_data.get("resource")
    quantity = request_data.get("quantity")
    location = request_data.get("location")
    description = request_data.get("description", "")

    if resource not in ("Blankets", "Warm Clothes"):
        raise ValueError("Unsupported assistance resource.")

    if isinstance(quantity, bool) or not isinstance(quantity, int):
        raise ValueError("Quantity must be a valid integer.")

    if not 1 <= quantity <= 100:
        raise ValueError("Quantity must be between 1 and 100.")

    if not isinstance(location, str) or not location.strip():
        raise ValueError("A valid location is required.")

    if not isinstance(description, str) or len(description) > 500:
        raise ValueError("Invalid request description.")

    new_request = {
        "request_id": "REQ-" + uuid4().hex[:12].upper(),
        "resource": resource,
        "quantity": quantity,
        "location": location.strip(),
        "description": description.strip(),
        "status": "DEMO_REQUEST_RECEIVED",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "is_demo": True
    }

    requests_table.put_item(
        Item=new_request,
        ConditionExpression="attribute_not_exists(request_id)"
    )

    return new_request


# ============================================
# 8. GET AN ASSISTANCE REQUEST BY ID
# ============================================

def get_request_by_id(request_id):

    if not isinstance(request_id, str) or not request_id.strip():
        raise ValueError("A valid request ID is required.")

    response = requests_table.get_item(
        Key={"request_id": request_id.strip()}
    )

    return response.get("Item")
