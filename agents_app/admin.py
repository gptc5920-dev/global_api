"""
Django admin configuration for agents application
"""

from django.contrib import admin
from agents_app.infrastructure.models import AgentModel


@admin.register(AgentModel)
class AgentModelAdmin(admin.ModelAdmin):
    """
    Admin interface for Agent model.
    
    Allows CRUD operations on agents through Django admin panel.
    """

    list_display = ('id', 'name', 'email', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'email')
    ordering = ('-created_at',)
    readonly_fields = ('id', 'created_at', 'updated_at')

    fieldsets = (
        ('Agent Information', {
            'fields': ('id', 'name', 'email')
        }),
        ('Security', {
            'fields': ('password', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def save_model(self, request, obj, form, change):
        """
        Override save to handle password hashing.
        
        If password is changed, it will be hashed before saving.
        """
        if change and 'password' in form.changed_data:
            from django.contrib.auth.hashers import make_password
            obj.password = make_password(obj.password)
        super().save_model(request, obj, form, change)
