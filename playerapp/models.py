from django.db import models
from django.contrib.auth.models import User

class Stats(models.Model):
    player = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    score = models.IntegerField()

    def __str__(self):
        return f"{self.player.username} - {self.date} - {self.score}"

class Remarks(models.Model):
    player = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    remark = models.TextField()

    def __str__(self):
        return f"{self.player.username} - {self.date} - {self.remark}"