from django.db import models

class Monitor(models.Model):

    temp_min = models.FloatField()
    temp_max = models.FloatField()

    humi_min = models.FloatField()
    humi_max = models.FloatField()

    temperature = models.FloatField(null=True, blank=True)
    humidity = models.FloatField(null=True, blank=True)

    status = models.BooleanField(default=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "PharmaGuard Monitor"