from fastapi import FastAPI
from kafka import KafkaConsumer
from pymongo import MongoClient
from datetime import datetime
import threading
import json

app = FastAPI()

# MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["news_db"]
collection = db["interesting"]

# Kafka Consumer
consumer = KafkaConsumer(
    "interesting",
    bootstrap_servers="localhost:9092",
    value_deserializer=lambda v: json.loads(v.decode("utf-8")),
    auto_offset_reset="earliest",
    enable_auto_commit=True,
    group_id="sub1-group"
)

def consume():
    for message in consumer:
        doc = {
            "text": message.value["text"],
            "timestamp": datetime.utcnow()
        }
        collection.insert_one(doc)

thread = threading.Thread(target=consume, daemon=True)
thread.start()

@app.get("/messages")
def get_messages():
    docs = list(collection.find({}, {"_id": 0}))
    return {"messages": docs}
