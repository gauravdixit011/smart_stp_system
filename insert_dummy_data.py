import os
import sys
import random
from datetime import datetime, timedelta

# -------------------------------------------------
# Django Project Setup
# -------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

sys.path.append(BASE_DIR)

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "core.settings"
)

import django
django.setup()

# -------------------------------------------------
# Import Models
# -------------------------------------------------

from flowdata.models import FlowData
from waterquality.models import WaterQuality
from equipment.models import Equipment
from maintenance.models import MaintenanceRecord


# -------------------------------------------------
# Helper Functions 
# -------------------------------------------------

def random_date(days_back=200):
    """
    Generate random datetime within previous days.
    """
    return datetime.now() - timedelta(days=random.randint(0, days_back))


def get_compliance_status(bod, cod, tss, ph):
    """
    Simple STP compliance logic.
    """
    if bod <= 30 and cod <= 250 and tss <= 100 and 6.5 <= ph <= 8.5:
        return "Compliant"
    return "Non-Compliant"


# -------------------------------------------------
# Clear Old Dummy Data
# -------------------------------------------------

def clear_old_data():
    FlowData.objects.all().delete()
    WaterQuality.objects.all().delete()
    MaintenanceRecord.objects.all().delete()
    Equipment.objects.all().delete()

    print("Old data deleted successfully.")


# -------------------------------------------------
# Insert Equipment Data
# -------------------------------------------------

def insert_equipment():
    equipment_list = [
        ("Inlet Pump 1", "Pump"),
        ("Inlet Pump 2", "Pump"),
        ("Aeration Blower 1", "Blower"),
        ("Aeration Blower 2", "Blower"),
        ("Clarifier Motor", "Motor"),
        ("Sludge Pump", "Pump"),
        ("Chlorination Unit", "Chemical Unit"),
        ("Control Panel", "Electrical"),
        ("Generator", "Power Backup"),
        ("Screening Machine", "Screening"),
    ]

    equipment_objects = []

    for name, eq_type in equipment_list:
        equipment = Equipment.objects.create(
            equipment_name=name,
            equipment_type=eq_type,
            installation_date=random_date(1000).date(),
            status=random.choice([
                "Running",
                "Stopped",
                "Maintenance"
            ]),
            runtime_hours=random.randint(100, 5000),
            power_consumption=random.randint(1000, 12000)
        )

        equipment_objects.append(equipment)

    print("Equipment data inserted successfully.")

    return equipment_objects


# -------------------------------------------------
# Insert Flow Data
# -------------------------------------------------

def insert_flow_data(total_records=200):
    for i in range(total_records):

        inlet_flow = round(
            random.uniform(48.0, 56.0),
            2
        )

        treated_flow = round(
            inlet_flow - random.uniform(0.3, 2.0),
            2
        )

        FlowData.objects.create(
            recorded_at=random_date(200),
            inlet_flow=inlet_flow,
            treated_flow=treated_flow,
            remarks=random.choice([
                "Normal operation",
                "High inlet load",
                "Stable treatment",
                "Minor variation observed",
                "Flow under control"
            ])
        )

    print(f"{total_records} FlowData records inserted successfully.")


# -------------------------------------------------
# Insert Water Quality Data
# -------------------------------------------------

def insert_water_quality(total_records=200):
    for i in range(total_records):

        bod = round(random.uniform(15, 35), 2)
        cod = round(random.uniform(60, 120), 2)
        tss = round(random.uniform(20, 45), 2)
        ph = round(random.uniform(6.8, 8.2), 2)
        temperature = round(random.uniform(22, 35), 2)

        compliance_status = get_compliance_status(
            bod,
            cod,
            tss,
            ph
        )

        WaterQuality.objects.create(
            recorded_at=random_date(200),
            bod=bod,
            cod=cod,
            tss=tss,
            ph=ph,
            temperature=temperature,
            compliance_status=compliance_status
        )

    print(f"{total_records} WaterQuality records inserted successfully.")


# -------------------------------------------------
# Insert Maintenance Records
# -------------------------------------------------

def insert_maintenance_records(equipment_objects, total_records=200):
    for i in range(total_records):

        maintenance_date = random_date(200).date()

        MaintenanceRecord.objects.create(
            equipment=random.choice(equipment_objects),
            maintenance_type=random.choice([
                "Preventive",
                "Corrective",
                "Emergency",
                "Inspection",
                "Lubrication"
            ]),
            description=random.choice([
                "Routine inspection completed.",
                "Bearing lubrication performed.",
                "Minor electrical issue fixed.",
                "Pump vibration checked.",
                "Motor temperature inspected.",
                "Panel wiring tightened.",
                "Filter cleaning completed."
            ]),
            maintenance_date=maintenance_date,
            next_due_date=maintenance_date + timedelta(
                days=random.randint(15, 90)
            ),
            cost=random.randint(500, 15000)
        )

    print(f"{total_records} Maintenance records inserted successfully.")


# -------------------------------------------------
# Main Function
# -------------------------------------------------

def main():

    print("Starting dummy data insertion...")

    clear_old_data()

    equipment_objects = insert_equipment()

    insert_flow_data(200)

    insert_water_quality(200)

    insert_maintenance_records(
        equipment_objects,
        200
    )

    print("--------------------------------")
    print("Dummy data inserted successfully.")
    print("--------------------------------")


# -------------------------------------------------
# Run Script
# -------------------------------------------------

if __name__ == "__main__":
    main()