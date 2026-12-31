
from app.kafka.producer import publish_location_event

new_event = {
    "event_id": "ENT0006",
    "emp_id": "EMP1006",
    "emp_name": "Ayush Sharma",
    "system_uuid": "SYS006",
    "latitude": 28.5355,
    "longitude": 77.3910,
    "official_location": "Sector 18 Noida"
}

publish_location_event(new_event)

print("New event sent to Kafka!")
