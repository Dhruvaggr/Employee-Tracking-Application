
import json
from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "employee-location-events",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    enable_auto_commit=False,
    group_id="employee-location-consumer"
)

print("Waiting for employee location events...")

try:
    for message in consumer:
        event = message.value
        print("Received employee event:", event)

except KeyboardInterrupt:
    print("Consumer stopped.")

finally:
    consumer.close()
