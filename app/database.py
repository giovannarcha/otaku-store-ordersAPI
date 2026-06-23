from motor.motor_asyncio import AsyncIOMotorClient

MONGO_URL = "mongodb://mongodb:27017"

client = AsyncIOMotorClient(MONGO_URL)

database = client["anime_store"]

pedidos_collection = database["pedidos"]