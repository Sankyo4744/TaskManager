from django.db import models

class Task(models.Model):
    VALUE_PRIORITY = [("H", "HIGH"), ("M", "MEDIUM"), ("L", "LOW")]
    title = models.CharField(max_length=50)
    description = models.TextField()
    priority = models.CharField(max_length=1, choices = VALUE_PRIORITY)
    completed = models.BooleanField(default= False)

    def __str__(self):
        return self.title



