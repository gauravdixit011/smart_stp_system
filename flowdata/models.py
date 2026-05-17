from django.db import models

# Create your models here.
class FlowData(models.Model):

    recorded_at = models.DateTimeField()

    inlet_flow = models.FloatField()

    treated_flow = models.FloatField()

    capacity_utilization = models.FloatField(blank=True, null=True)

    remarks = models.TextField(blank=True, null=True)

    def save(self, *args, **kwargs):

        installed_capacity = 56

        self.capacity_utilization = (
            self.treated_flow / installed_capacity
        ) * 100

        super().save(*args, **kwargs)

    def __str__(self):
        return str(self.recorded_at)
