from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import InventoryItem

@api_view(['GET'])
def inventory_list(request):
    items = InventoryItem.objects.values()
    return Response(items)
