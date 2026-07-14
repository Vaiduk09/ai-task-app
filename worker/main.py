import redis
import pymongo
import json
import time
from bson.objectid import ObjectId

# 1. Connect to MongoDB
try:
    mongo_client = pymongo.MongoClient("mongodb://127.0.0.1:27017/")
    db = mongo_client["ai_task_platform"]
    tasks_collection = db["tasks"]
    print("Successfully connected to MongoDB!")
except Exception as e:
    print(f"MongoDB Connection Error: {e}")

# 2. Connect to Redis
try:
    redis_client = redis.Redis(host="127.0.0.1", port=6379, db=0, decode_responses=True)
    print("Successfully connected to Redis!")
except Exception as e:
    print(f"Redis Connection Error: {e}")

# 3. Task Processing Logic
def process_task(task_data):
    task_id = task_data.get("taskId")
    input_text = task_data.get("inputText")
    operation = task_data.get("operation")

    print(f"Processing Task {task_id}: {operation} on '{input_text}'")

    # Update task status to 'Running' in MongoDB
    tasks_collection.update_one(
        {"_id": ObjectId(task_id)},
        {"$set": {"status": "Running", "log": "Worker has started processing the task."}}
    )

    # Simulate processing time (just for visual effect)
    time.sleep(2)

    try:
        result = ""
        if operation == "Uppercase":
            result = input_text.upper()
        elif operation == "Lowercase":
            result = input_text.lower()
        elif operation == "Reverse String":
            result = input_text[::-1]
        elif operation == "Word Count":
            result = str(len(input_text.split()))
        else:
            raise ValueError(f"Unknown operation: {operation}")

        # Update task status to 'Success' with the result
        tasks_collection.update_one(
            {"_id": ObjectId(task_id)},
            {
                "$set": {
                    "status": "Success",
                    "result": result,
                    "log": "Task completed successfully without any errors."
                }
            }
        )
        print(f"Task {task_id} completed successfully! Result: {result}")

    except Exception as err:
        # If something goes wrong, mark task as 'Failed'
        tasks_collection.update_one(
            {"_id": ObjectId(task_id)},
            {
                "$set": {
                    "status": "Failed",
                    "log": f"Error occurred during execution: {str(err)}"
                }
            }
        )
        print(f"Task {task_id} failed: {err}")

# 4. Infinite Loop to Listen to Redis Queue
if __name__ == "__main__":
    print("Worker is active and listening for tasks in 'task_queue'...")
    while True:
        try:
            # BLPOP will block/wait until a task is pushed to 'task_queue'
            queue_data = redis_client.blpop("task_queue", timeout=0)
            if queue_data:
                # queue_data is a tuple: (queue_name, message_body)
                message_body = queue_data[1]
                task_data = json.loads(message_body)
                process_task(task_data)
        except Exception as e:
            print(f"Error in main worker loop: {e}")
            time.sleep(5)