from django.db import models

class Goal(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    target = models.IntegerField()
    weightage = models.IntegerField()
    status = models.CharField(max_length=50)

    def __str__(self):
        return self.title