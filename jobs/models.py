from django.db import models
from users.models import Profile

class Job(models.Model):
    JOB_CATEGORIES = (('it', 'IT'), ('marketing', 'Marketing'), ('finance', 'Finance'), ('other', 'Other'))
    title = models.CharField(max_length=200)
    description = models.TextField()
    requirements = models.TextField()
    category = models.CharField(max_length=20, choices=JOB_CATEGORIES)
    location = models.CharField(max_length=100)
    salary = models.CharField(max_length=50, blank=True)
    posted_by = models.ForeignKey(Profile, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title