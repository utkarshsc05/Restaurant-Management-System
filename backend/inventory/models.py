from django.db import models

class InventoryItem(models.Model):
    name = models.CharField(max_length=200)
    quantity = models.IntegerField()
    threshold = models.IntegerField(default=5)  # for stock alert

    def __str__(self):
        return self.name
