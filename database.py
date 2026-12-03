import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("DB_NAME", "ecommerce_db")

client = AsyncIOMotorClient(MONGO_URI)
database = client[DB_NAME]

# Collections
users_collection = database.get_collection("users")
products_collection = database.get_collection("products")
orders_collection = database.get_collection("orders")

# Added db alias to fix import errors across modules
db = database