import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

client = MongoClient(
    os.getenv("MONGODB_URI"),
    serverSelectionTimeoutMS=5000
)

db = client["storeroom_nosql"]

product_inspections = db["product_inspections"]
warehouse_observations = db["warehouse_observations"]

def get_mongo_db():
    return db
product_inspections.create_index([
    ("product_id", 1),
    ("inspection_date", -1)
])

warehouse_observations.create_index([
    ("warehouse_id", 1),
    ("recorded_at", -1)
])
