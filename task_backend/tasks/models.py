from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    status = models.BooleanField(default=False)  # False = Pending, True = Completed
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title