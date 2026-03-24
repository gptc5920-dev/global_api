"""
API layer - URL routing configuration
"""

from django.urls import path
from agents_app.api.views import (
    CreateAgentView,
    LoginAgentView,
    ListAgentsView,
    GetAgentView,
    UpdateAgentView,
    DeleteAgentView
)


urlpatterns = [
    path('signup/', CreateAgentView.as_view(), name='create-agent'),
    path('login/', LoginAgentView.as_view(), name='login-agent'),
    path('list/', ListAgentsView.as_view(), name='list-agents'),
    path('<int:agent_id>/', GetAgentView.as_view(), name='get-agent'),
    path('<int:agent_id>/update/', UpdateAgentView.as_view(), name='update-agent'),
    path('<int:agent_id>/delete/', DeleteAgentView.as_view(), name='delete-agent'),
]
