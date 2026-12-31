
# - Connects Python to Kafka at localhost:9092.
# - Converts Python dictionaries into JSON messages.
# - Publishes each message to employee-location-events.
# - flush() ensures pending messages are sent before returning.

import json
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda value: json.dumps(value).encode("utf-8")
)

def publish_location_event(event: dict):
    producer.send(
        "employee-location-events",
        value=event
    )
    producer.flush()
    print(f"Published event for employee: {event['emp_id']}")
