# Asset Maintenance System

A Django-based backend system for managing industrial equipment inventory, maintenance logs, and inspection reports. Built for engineering teams managing physical assets across multiple sites.

---

## Features

- Equipment inventory with status tracking
- Maintenance log management (preventive, corrective, calibration)
- Inspection reports with pass/fail results and certification tracking
- REST API with JSON responses
- Dashboard endpoint with live summary statistics
- Overdue maintenance detection

---

## Structure

```
asset-maintenance-system/
├── assets/           # Equipment inventory models
├── maintenance/      # Maintenance log models
├── inspections/      # Inspection report models
├── api/
│   ├── views.py      # REST API endpoint handlers
│   └── urls.py       # URL routing
└── README.md
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/assets/` | List all assets (filter by `?status=active`) |
| GET | `/api/assets/<id>/` | Asset detail |
| GET | `/api/assets/<id>/maintenance/` | Maintenance history for asset |
| GET | `/api/assets/<id>/inspections/` | Inspection history for asset |
| GET | `/api/maintenance/` | All maintenance logs |
| GET | `/api/maintenance/overdue/` | Overdue maintenance items |
| GET | `/api/inspections/` | All inspection reports |
| GET | `/api/dashboard/` | Summary statistics |

---

## Sample API Response

```json
// GET /api/dashboard/
{
  "total_assets": 42,
  "active_assets": 38,
  "assets_under_maintenance": 3,
  "total_maintenance_logs": 127,
  "overdue_maintenance": 4,
  "total_inspections": 89,
  "failed_inspections": 2
}
```

---

## Setup

```bash
pip install django
python manage.py migrate
python manage.py runserver
```

---

## About

Built by **Collins Simiyu** — Technical Manager with 10+ years experience managing physical assets including weighbridges, sensors, CCTV systems, servers, and industrial equipment across Kenya.

This system reflects real-world asset management workflows used in engineering operations.

---

## Tech Stack

- Python 3.10+
- Django 4.x
- SQLite (development) / PostgreSQL (production)
