from django.db import models
from django.contrib.auth.models import User

class LC75Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    topic = models.CharField(max_length=100)
    link = models.URLField(blank=True)
    completed = models.BooleanField(default=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date_assigned = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.title