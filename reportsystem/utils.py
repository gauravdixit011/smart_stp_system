import io
from datetime import datetime

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

from equipment.models import Equipment
from flowdata.models import FlowData
from maintenance.models import MaintenanceRecord
from waterquality.models import WaterQuality


def build_report():
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter

    title = 'Smart STP Monthly Report'
    c.setFont('Helvetica-Bold', 18)
    c.drawString(72, height - 72, title)
    c.setFont('Helvetica', 10)
    c.drawString(72, height - 90, f'Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}')

    total_flow = FlowData.objects.count()
    latest_flow = FlowData.objects.order_by('-recorded_at').first()
    latest_quality = WaterQuality.objects.order_by('-recorded_at').first()
    total_equipment = Equipment.objects.count()
    active_equipment = Equipment.objects.filter(status__iexact='Running').count()
    maintenance_count = MaintenanceRecord.objects.count()

    y = height - 130
    c.setFont('Helvetica-Bold', 12)
    c.drawString(72, y, 'Key Metrics')
    y -= 20
    c.setFont('Helvetica', 10)
    c.drawString(72, y, f'Total flow records: {total_flow}')
    y -= 16
    c.drawString(72, y, f'Running equipment: {active_equipment}/{total_equipment}')
    y -= 16
    c.drawString(72, y, f'Maintenance records: {maintenance_count}')

    y -= 28
    c.setFont('Helvetica-Bold', 12)
    c.drawString(72, y, 'Latest Measurements')
    y -= 20
    c.setFont('Helvetica', 10)
    if latest_flow:
        c.drawString(72, y, f'Latest inlet flow: {latest_flow.inlet_flow}')
        y -= 16
        c.drawString(72, y, f'Latest treated flow: {latest_flow.treated_flow}')
        y -= 16
        c.drawString(72, y, f'Capacity utilization: {latest_flow.capacity_utilization:.1f}%')
    else:
        c.drawString(72, y, 'No flow records available')
        y -= 16

    y -= 20
    if latest_quality:
        c.drawString(72, y, f'Latest BOD: {latest_quality.bod}')
        y -= 16
        c.drawString(72, y, f'Latest COD: {latest_quality.cod}')
        y -= 16
        c.drawString(72, y, f'Latest TSS: {latest_quality.tss}')
    else:
        c.drawString(72, y, 'No quality records available')
        y -= 16

    c.showPage()
    c.save()
    buffer.seek(0)
    return buffer
