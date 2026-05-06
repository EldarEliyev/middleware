from django.db import models


class RequestLog(models.Model):
    endpoint = models.CharField(max_length=100)
    method = models.CharField(max_length=10)
    response_code = models.IntegerField()
    duration = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.method} {self.endpoint} - {self.response_code}"


        