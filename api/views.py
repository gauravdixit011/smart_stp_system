from django.shortcuts import render



from rest_framework.decorators import api_view
from rest_framework.response import Response
from flowdata.models import FlowData
# Create your views here.

@api_view(['GET'])

def flow_api(request):

    data = list(
        FlowData.objects.values()
    )

    return Response(data)
