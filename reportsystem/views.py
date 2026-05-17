import io

from django.contrib.auth.decorators import login_required
from django.http import FileResponse
from django.shortcuts import render

from .utils import build_report


@login_required
def report_home(request):
    return render(request, 'reportsystem/home.html')


@login_required
def generate_report(request):
    buffer = build_report()
    return FileResponse(buffer, as_attachment=True, filename='smart_stp_report.pdf')
