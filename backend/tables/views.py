from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Table

@api_view(['GET'])
def available_tables(request):
    tables = Table.objects.filter(is_occupied=False).values()
    return Response(tables)
