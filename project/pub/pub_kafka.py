from fastapi import FastAPI
from kafka import KafkaProducer
from sklearn.datasets import fetch_20newsgroups
import json
import random
import script

app = FastAPI()

# Kafka Producer
producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

data = script.Data()
@app.get("/publish")
def publish_messages():
    """ שולף הודעות מה-dataset ושולח ל-Kafka לפי topic """
    # נבחר 10 הודעות רנדומליות מכל קטגוריה
    interesting_msgs = data.get_interesting()
    not_interesting_msgs = data.get_not_interesting()

    for msg in interesting_msgs:
        producer.send("interesting", {"text": msg})
    for msg in not_interesting_msgs:
        producer.send("not_interesting", {"text": msg})

    producer.flush()
    return {"status": "20 messages published"}
