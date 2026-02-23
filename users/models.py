from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    USER_ROLES = (('seeker', 'Job Seeker'), ('recruiter', 'Recruiter'))
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=USER_ROLES)
    bio = models.TextField(blank=True)
    location = models.CharField(max_length=100, blank=True)
    skills = models.CharField(max_length=255, blank=True)  # Comma-separated for seekers
    company = models.CharField(max_length=100, blank=True)  # For recruiters

    def __str__(self):
        return f"{self.user.username}'s Profile"