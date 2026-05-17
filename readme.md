# Smart STP Monitoring & Analytics System

## Daulatganj Sewage Treatment Plant Dashboard

A professional industrial-grade Sewage Treatment Plant (STP) Monitoring and Analytics Dashboard developed using Django and SQLite.

This project demonstrates how software engineering, analytics, and environmental infrastructure can work together to monitor plant performance, water quality, energy consumption, equipment health, and operational compliance.

Based on the Daulatganj STP Project Summary under the Namami Gange Programme. 

---

# Project Overview

The Smart STP Dashboard is an advanced monitoring platform designed for sewage treatment plant operations.

The system provides:

* Real-time KPI Monitoring
* Water Quality Analysis
* Equipment Monitoring
* Maintenance Tracking
* Flow Analytics
* Compliance Monitoring
* Energy Consumption Analysis
* REST APIs
* PDF/Excel Reporting
* AI-Based Analytics Support

---

# Main Features

## Dashboard Features

* Professional Industrial Dashboard
* Live KPI Cards
* Flow Trend Analysis
* Water Quality Monitoring
* Equipment Status Tracking
* Maintenance Analytics
* Compliance Indicators
* Responsive UI

---

## Analytics Features

* Capacity Utilization Calculation
* Trend Analysis
* Data Cleaning
* Data Preprocessing
* Anomaly Detection
* Energy Efficiency Monitoring
* Predictive Analytics Ready

---

## Security Features

* Django Authentication
* Role-Based Access
* Admin Panel
* Session Protection
* CSRF Protection
* SQL Injection Prevention

---

# Technology Stack

| Technology            | Purpose              |
| --------------------- | -------------------- |
| Python                | Backend Programming  |
| Django                | Web Framework        |
| SQLite                | Database             |
| Bootstrap 5           | UI Framework         |
| Chart.js              | Charts               |
| Pandas                | Data Analysis        |
| NumPy                 | Numerical Operations |
| Scikit-learn          | AI Analytics         |
| ReportLab             | PDF Reports          |
| Django REST Framework | APIs and Web dev.    |

---

# Project Architecture

```text
smart_stp_system/
│
├── accounts/
├── dashboard/
├── flowdata/
├── waterquality/
├── equipment/
├── maintenance/
├── analyticsengine/
├── reportsystem/
├── api/
│
├── templates/
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── media/
├── db.sqlite3
├── manage.py
└── requirements.txt
```

---

# System Modules

## 1. Authentication Module

Features:

* Login
* Logout
* Admin Authentication
* User Roles

---

## 2. Dashboard Module

Displays:

* Total Flow Records
* Inlet Flow
* Treated Flow
* Capacity Utilization
* BOD/COD/TSS Levels
* Equipment Status
* Maintenance Records

---

## 3. Water Quality Module

Tracks:

* BOD
* COD
* TSS
* pH
* Temperature
* Compliance Status

---

## 4. Equipment Monitoring Module

Tracks:

* Equipment Runtime
* Power Consumption
* Equipment Status
* Downtime

---

## 5. Maintenance Module

Tracks:

* Maintenance Schedule
* Repair Logs
* Maintenance Cost
* Next Due Date

---

## 6. Analytics Engine

Provides:

* KPI Calculations
* Trend Analysis
* Anomaly Detection
* Predictive Analytics

---

## 7. Reporting Module

Generates:

* PDF Reports
* Excel Reports
* Daily Reports
* Monthly Reports

---

# Database Tables

## flowdata_flowdata

Stores:

* Inlet Flow
* Treated Flow
* Capacity Utilization

---

## waterquality_waterquality

Stores:

* BOD
* COD
* TSS
* pH

---

## equipment_equipment

Stores:

* Equipment Information
* Runtime
* Power Consumption

---

## maintenance_maintenancerecord

Stores:

* Maintenance History
* Repair Records

---

# KPIs Used

| KPI                    | Formula                                      |
| ---------------------- | -------------------------------------------- |
| Capacity Utilization   | (Treated Flow / Installed Capacity) × 100    |
| Equipment Availability | ((Total Time - Downtime) / Total Time) × 100 |
| Energy Efficiency      | Treated Flow / Power Consumption             |

---

# Sample STP Operational Values

| Parameter                 | Value      |
| ------------------------- | ---------- |
| Installed Capacity        | 56 MLD     |
| Average Inlet Flow        | 53.7 MLD   |
| Average Treated Flow      | 52.9 MLD   |
| Capacity Utilization      | 94.5%      |
| BOD                       | 22 mg/L    |
| COD                       | 81 mg/L    |
| TSS                       | 31 mg/L    |
| pH                        | 7.2        |
| Monthly Power Consumption | 118000 kWh |
| Equipment Downtime        | 17 Hours   |

---

# Software Requirements

## Required Software

* Python 3.11+
* VS Code
* Git
* SQLite

---

# Installation Guide

## Step 1 — Clone Project

```bash
git clone https://github.com/yourusername/smart_stp_system.git
```

---

## Step 2 — Open Project

```bash
cd smart_stp_system
```

---

# Create Virtual Environment

## Windows

```bash
python -m venv venv
```

## Linux/Mac

```bash
python3 -m venv venv
```

---

# Activate Virtual Environment

## Windows

```bash
venv\Scripts\activate
```

## Linux/Mac

```bash
source venv/bin/activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Main Dependencies

```bash
pip install django
pip install djangorestframework
pip install pandas
pip install numpy
pip install plotly
pip install openpyxl
pip install reportlab
pip install scikit-learn
pip install django-filter
pip install pillow
pip install crispy-bootstrap5
```

---

# Database Migration

```bash
python manage.py makemigrations
python manage.py migrate
```

---

# Create Admin User

```bash
python manage.py createsuperuser
```

---

# Run Server

```bash
python manage.py runserver
```

---

# Access Application

## Main Dashboard

```text
http://127.0.0.1:8000/
```

---

## Admin Panel

```text
http://127.0.0.1:8000/admin/
```

---

# API Endpoints

| Endpoint            | Description       |
| ------------------- | ----------------- |
| /api/flow/          | Flow Data API     |
| /api/water-quality/ | Water Quality API |
| /api/equipment/     | Equipment API     |
| /api/maintenance/   | Maintenance API   |

---

# Dashboard UI Components

## KPI Cards

Displays:

* Total Flow
* Inlet Flow
* Treated Flow
* Capacity Utilization
* BOD/COD/TSS
* Running Equipment

---

## Charts

Uses:

* Line Charts
* Doughnut Charts
* Trend Graphs

---

# Sample Analytics Features

## Capacity Utilization

```python
capacity_utilization = (
    treated_flow / installed_capacity
) * 100
```

---

## Compliance Monitoring

```python
if bod > 30:
    print("BOD LIMIT EXCEEDED")
```

---

## Anomaly Detection

```python
from sklearn.ensemble import IsolationForest
```

---

# Admin Features

The Django Admin Panel allows:

* Data Entry
* Equipment Management
* Maintenance Updates
* User Management
* Report Monitoring

---

# Static & Media Configuration

## Static Files

```python
STATIC_URL = 'static/'
```

## Media Files

```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

---

# Export Features

Supports:

* PDF Export
* Excel Export
* CSV Export

---

# Future Scope

## Industrial Upgrades

* IoT Sensor Integration
* Live SCADA Monitoring
* MQTT Integration
* AI Prediction Models
* Cloud Deployment
* Mobile Application
* GIS Integration

---

# Production Deployment

Recommended:

* PostgreSQL
* Docker
* Nginx
* Gunicorn
* Redis
* Celery

---

# Recommended VS Code Extensions

* Python
* Django
* SQLite Viewer
* Thunder Client
* Material Icon Theme

---

# Troubleshooting

## Migration Error

```bash
python manage.py migrate --run-syncdb
```

---

## Static Files Not Loading

```bash
python manage.py collectstatic
```

---

## Port Already In Use

```bash
python manage.py runserver 8001
```

---

# Requirements.txt Example

```text
Django
djangorestframework
pandas
numpy
plotly
openpyxl
reportlab
scikit-learn
django-filter
pillow
crispy-bootstrap5
```

---

# Screens Included

* Dashboard Screen
* Admin Panel
* Analytics Graphs
* Water Quality Charts
* Equipment Monitoring

---

# License

This project is developed for educational, analytics, and environmental monitoring purposes.

---

# Developer Notes

The system is designed as a foundation for real industrial sewage treatment monitoring systems. It can be expanded into a full SCADA-integrated platform with AI-based predictive monitoring and IoT sensor integration.

Water carries memory. Machines carry fatigue. Data carries warning.
A monitoring system exists to hear those warnings before the city pays the price.
