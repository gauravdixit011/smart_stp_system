from django.db import models

# Create your models here.
class Equipment(models.Model):

    equipment_name = models.CharField(
        max_length=200
    )

    equipment_type = models.CharField(
        max_length=200
    )

    installation_date = models.DateField()

    status = models.CharField(
        max_length=100
    )

    runtime_hours = models.FloatField()

    power_consumption = models.FloatField()

    def __str__(self):
        return self.equipment_name
