from django.db import models

# Create your models here.
class WaterQuality(models.Model):
    CATEGORY_CHOICES = (
        ('Treated Water', 'Treated Water'),
        ('Wasted', 'Wasted'),
    )

    recorded_at = models.DateTimeField()

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default='Treated Water'
    )

    bod = models.FloatField()

    cod = models.FloatField()

    tss = models.FloatField()

    ph = models.FloatField()

    temperature = models.FloatField()

    compliance_status = models.CharField(
        max_length=100
    )

    def __str__(self):
        return f"{self.category} - {self.recorded_at}"
