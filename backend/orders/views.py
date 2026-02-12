from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Order, OrderItem
from menu.models import MenuItem
from tables.models import Table
from inventory.models import InventoryItem

@api_view(['POST'])
def create_order(request):
    table_id = request.data.get("table")
    items = request.data.get("items")

    table = Table.objects.get(id=table_id)
    table.is_occupied = True
    table.save()

    order = Order.objects.create(table=table)

    for item in items:
        menu_item = MenuItem.objects.get(id=item["menu_item"])
        quantity = item["quantity"]

        OrderItem.objects.create(
            order=order,
            menu_item=menu_item,
            quantity=quantity
        )

        # SIMPLE inventory deduction (for assignment)
        inv = InventoryItem.objects.filter(name=menu_item.name).first()
        if inv:
            inv.quantity -= quantity
            inv.save()

    return Response({"message": "Order created", "order_id": order.id})


@api_view(['GET'])
def available_tables(request):
    tables = Table.objects.filter(is_occupied=False).values()
    return Response(tables)


@api_view(['POST'])
def complete_order(request, order_id):
    order = Order.objects.get(id=order_id)
    order.is_completed = True
    order.save()

    table = order.table
    table.is_occupied = False
    table.save()

    return Response({"message": "Order completed"})
