import os
from motor.motor_asyncio import AsyncIOMotorClient

MONGO_URI = os.getenv("MONGODB_URI", "mongodb://admin:changeme@localhost:27017")
MONGO_DB_NAME = os.getenv("MONGODB_DB_NAME", "lexmind_db")

client = AsyncIOMotorClient(MONGO_URI)
db = client[MONGO_DB_NAME]

async def init_db():
    # Setup core indexes
    await db.cases.create_index([("case_id", 1)], unique=True)
    await db.cases.create_index([("metadata.court", 1), ("metadata.date_of_judgment", -1)])
    await db.cases.create_index([("structured.sections_of_law.section", 1)])
    await db.cases.create_index([("structured.final_judgment.outcome", 1)])
    await db.cases.create_index([("status", 1), ("created_at", -1)])
    print("MongoDB indexes verified.")
