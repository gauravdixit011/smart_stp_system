from django.shortcuts import render
from django.utils import timezone
from datetime import datetime, time

from flowdata.models import FlowData
from waterquality.models import WaterQuality
from equipment.models import Equipment
from maintenance.models import MaintenanceRecord


def dashboard(request):

    selected_date = request.GET.get('date')

    if selected_date:
        selected_date_obj = datetime.strptime(
            selected_date,
            "%Y-%m-%d"
        ).date()
    else:
        selected_date_obj = timezone.now().date()

    # Morning time range: 06:00 AM to 12:00 PM
    morning_start = datetime.combine(
        selected_date_obj,
        time(6, 0)
    )

    morning_end = datetime.combine(
        selected_date_obj,
        time(12, 0)
    )

    # Evening time range: 04:00 PM to 08:00 PM
    evening_start = datetime.combine(
        selected_date_obj,
        time(16, 0)
    )

    evening_end = datetime.combine(
        selected_date_obj,
        time(20, 0)
    )

    morning_records = FlowData.objects.filter(
        recorded_at__range=(
            morning_start,
            morning_end
        )
    )

    evening_records = FlowData.objects.filter(
        recorded_at__range=(
            evening_start,
            evening_end
        )
    )

    # Morning average inlet flow
    morning_inlet_values = [
        record.inlet_flow
        for record in morning_records
    ]

    # Morning average treated flow
    morning_treated_values = [
        record.treated_flow
        for record in morning_records
    ]

    # Evening average inlet flow
    evening_inlet_values = [
        record.inlet_flow
        for record in evening_records
    ]

    # Evening average treated flow
    evening_treated_values = [
        record.treated_flow
        for record in evening_records
    ]

    morning_inlet_avg = round(
        sum(morning_inlet_values) / len(morning_inlet_values),
        2
    ) if morning_inlet_values else 0

    morning_treated_avg = round(
        sum(morning_treated_values) / len(morning_treated_values),
        2
    ) if morning_treated_values else 0

    evening_inlet_avg = round(
        sum(evening_inlet_values) / len(evening_inlet_values),
        2
    ) if evening_inlet_values else 0

    evening_treated_avg = round(
        sum(evening_treated_values) / len(evening_treated_values),
        2
    ) if evening_treated_values else 0

    latest_flow = FlowData.objects.order_by(
        '-recorded_at'
    ).first()

    latest_quality = WaterQuality.objects.order_by(
        '-recorded_at'
    ).first()

    total_flow = FlowData.objects.count()

    total_equipment = Equipment.objects.count()

    active_equipment = Equipment.objects.filter(
        status='Running'
    ).count()

    maintenance_count = MaintenanceRecord.objects.count()

    context = {

        'selected_date': selected_date_obj,

        'total_flow': total_flow,
        'latest_flow': latest_flow,
        'latest_quality': latest_quality,

        'total_equipment': total_equipment,
        'active_equipment': active_equipment,
        'maintenance_count': maintenance_count,

        # Graph data
        'flow_labels': [
            'Morning',
            'Evening'
        ],

        'inlet_flow_data': [
            morning_inlet_avg,
            evening_inlet_avg
        ],

        'treated_flow_data': [
            morning_treated_avg,
            evening_treated_avg
        ],

        # KPI display values
        'morning_inlet_avg': morning_inlet_avg,
        'morning_treated_avg': morning_treated_avg,
        'evening_inlet_avg': evening_inlet_avg,
        'evening_treated_avg': evening_treated_avg,
    }

    return render(
        request,
        'dashboard/index.html',
        context
    )