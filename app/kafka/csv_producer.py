
import csv
from pathlib import Path
from app.kafka.producer import publish_location_event

CSV_FILE = Path("data/initial_employee_locations.csv")

with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        event = {
            "event_id": row["entry_id"],
            "emp_id": row["emp_id"],
            "emp_name": row["emp_name"],
            "system_uuid": row["system_uuid"],
            "latitude": float(row["latitude"]),
            "longitude": float(row["longitude"]),
            "official_location": row["official_location"]
        }

        publish_location_event(event)

print("All employee events published!")
