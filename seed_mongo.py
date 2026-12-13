from mongo_database import product_inspections, warehouse_observations
from datetime import datetime, timezone

# Sample product inspections
product_inspections.insert_many([
    {
        "product_id": 1,
        "inspection_date": datetime.now(timezone.utc),
        "condition": "Good",
        "inspector": "Salon Manager",
        "findings": ["Packaging intact", "Product label readable"],
        "additional_notes": "No issues found."
    },
    {
        "product_id": 2,
        "inspection_date": datetime.now(timezone.utc),
        "condition": "Needs Attention",
        "inspector": "Inventory Associate",
        "findings": ["Damaged packaging", "Low remaining quantity"],
        "additional_notes": "Check before next restock."
    }
])

# Sample warehouse observations
warehouse_observations.insert_many([
    {
        "warehouse_id": 1,
        "recorded_at": datetime.now(timezone.utc),
        "observation_type": "Storage Condition",
        "temperature": 72,
        "humidity": 45,
        "notes": "Storage area within normal conditions."
    },
    {
        "warehouse_id": 2,
        "recorded_at": datetime.now(timezone.utc),
        "observation_type": "Inventory Condition",
        "temperature": 75,
        "humidity": 50,
        "notes": "Routine warehouse observation."
    }
])

print("Sample MongoDB records added successfully!")
