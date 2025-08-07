from django.db import models

# Create your models here.
class student(models.Model):
    roll = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100)
    phone = models.IntegerField()
    address = models.TextField()
    marks = models.IntegerField()

    def __str__(self):
        return f"{self.roll} - {self.name}"