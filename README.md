# Employee Tracking System

## Project Structure

```text
employee-tracking/
│
├── app/
│   ├── main.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── security.py
│   │   └── database.py
│   │
│   ├── models/
│   │
│   ├── schemas/
│   │
│   ├── api/
│   │   └── v1/
│   │       ├── employees.py
│   │       ├── managers.py
│   │       ├── auth.py
│   │       ├── geofences.py
│   │       ├── locations.py
│   │       └── alerts.py
│   │
│   ├── services/
│   │   ├── employee_service.py
│   │   ├── geofence_service.py
│   │   ├── location_service.py
│   │   └── notification_service.py
│   │
│   ├── repositories/
│   │
│   ├── middleware/
│   │
│   └── utils/
│
├── tests/
│
├── alembic/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```


#### Kafka - Python Implementation  -- Dhruv

1. Docker starting the compose file so that to pull the kafka image and work on its container

    - docker compose up -d

2. Our actual Python producer and consumer will also run on Windows and connect to Kafka through localhost:9092
    - This is connection addresse through which an application running on your computer communicates with software running inside a Docker container.

    ##  What is localhost:9092?
        - localhost means your own computer.
        - 9092 is the port through which Kafka accepts connections from applications.
        - It makes the container's port accessible through the host's specified port.

3. ![Visula understanding of mapping](data/image.png)
    - Your Python application connects through the mapped port. Docker forwards that connection to Kafka inside the container.

4.  Python application
       |
       | localhost:9092
       v
    Docker port mapping
        |
        v
    Kafka container
        |
        v
    Kafka topic: employee-location-events

5. Creation of kafka topic
    - docker exec employee-kafka /opt/kafka/bin/kafka-topics.sh --create --topic employee-location-events --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1

    - # Verify
    docker exec employee-kafka /opt/kafka/bin/kafka-topics.sh --list --bootstrap-server localhost:9092

    ![Powershell Repsonse](data/image-1.png)

6. Install the Kafka Python client in our application to communicate the Kafka with pythin application


7. ![Flow to be used here](data/image-2.png)

8. Important distinction of CSV:
    - official_location: Employee's assigned workplace address.
    - latitude and longitude: Employee's current GPS coordinates.
    - Each CSV row will become one Kafka message.


9. Live Kafka Communication
![Kafka Communication](data/image-3.png)

## Producer

1. Command to publish the event in Kafka
   - python -m app.kafka.csv_producer

    -Respons:
        kafka.serializer.Serializer
        from app.kafka.producer import publish_location_event
        Published event for employee: EMP1001
        Published event for employee: EMP1002
        Published event for employee: EMP1003
        Published event for employee: EMP1004
        Published event for employee: EMP1005
        All employee events published!

2. 


## Consumer

1. Command (It will listen for the new message coming to kafka whenever an even is published to kafka)
   - python -m app.kafka.consumer
   - Response: Waiting for new messages/events from kafka
      ![Response](data/image-4.png)


## Test new event
1. test_new_event.py file to test new event publish to kafka topic

2. Command:
    python -m app.kafka.test_new_event



######## Please add your work in the same readme file below this mark, Do not mix it ##################






    
