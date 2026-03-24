"""
Infrastructure layer - Database models and repository implementation
"""

from django.db import models
from django.contrib.auth.hashers import make_password, check_password


class AgentModel(models.Model):
    """
    Django model for persisting Agent data.
    
    This model represents the Agent entity in the database.
    """

    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'agents'
        verbose_name = 'Agent'
        verbose_name_plural = 'Agents'

    def __str__(self):
        return f"{self.name} ({self.email})"
