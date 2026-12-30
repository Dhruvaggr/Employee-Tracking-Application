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
