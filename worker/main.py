import redis
import pymongo
import json
import time
import os
from bson.objectid import ObjectId

# Get environment variables or use defaults
MONGO_URI = os.getenv("MONGO_URI", "mongodb://127.0.0.1:27017/")
REDIS_HOST = os.getenv("REDIS_HOST", "127.0.0.1")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

# 1. Connect to MongoDB
try:
    mongo_client = pymongo.MongoClient(MONGO_URI)
    db = mongo_client["ai_task_platform"]
    tasks_collection = db["tasks"]
    print("Successfully connected to MongoDB!")
except Exception as e:
    print(f"MongoDB Connection Error: {e}")

# 2. Connect to Redis
try:
    redis_client = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=0, decode_responses=True)
    print("Successfully connected to Redis!")
except Exception as e:
    print(f"Redis Connection Error: {e}")