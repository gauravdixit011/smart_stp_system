from django.db import models
from equipment.models import Equipment

# Create your models here.
class MaintenanceRecord(models.Model):

    equipment = models.ForeignKey(
        Equipment,
        on_delete=models.CASCADE
    )

    maintenance_type = models.CharField(
        max_length=100
    )

    description = models.TextField()

    maintenance_date = models.DateField()

    next_due_date = models.DateField()

    cost = models.FloatField()

    def __str__(self):
        return self.maintenance_type
