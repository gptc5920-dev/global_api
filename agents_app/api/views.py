"""
API layer - Views for handling HTTP requests
"""

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from agents_app.application.exceptions import (
    AgentNotFoundError,
    DuplicateAgentEmailError,
    InactiveAgentError,
    InvalidAgentCredentialsError,
)
from agents_app.application.use_cases import CreateAgentUseCase, LoginAgentUseCase, GetAgentUseCase, ListAgentsUseCase, UpdateAgentUseCase, DeleteAgentUseCase
from agents_app.infrastructure.repository import AgentRepository
from agents_app.api.serializers import (
    CreateAgentSerializer,
    AgentSerializer,
    LoginAgentSerializer,
    LoginResponseSerializer,
    UpdateAgentSerializer
)


class AgentAPIView(APIView):
    repository_class = AgentRepository

    def get_repository(self):
        return self.repository_class()


class CreateAgentView(AgentAPIView):
    """
    API view for creating a new agent.
    
    POST /api/agents/create/
    {
        "name": "John Doe",
        "email": "john@example.com",
        "password": "securepass123"
    }
    """

    def post(self, request):
        """
        Handle POST request to create a new agent.
        
        Validates input, calls the use case, and returns the created agent.
        
        Args:
            request: The HTTP request object
            
        Returns:
            Response: JSON response with the created agent data or error messages
        """
        # Validate the input
        serializer = CreateAgentSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        # Extract validated data
        name = serializer.validated_data['name']
        email = serializer.validated_data['email']
        password = serializer.validated_data['password']

        repository = self.get_repository()
        use_case = CreateAgentUseCase(repository)

        try:
            agent = use_case.execute(name=name, email=email, password=password)
        except DuplicateAgentEmailError as e:
            return Response(
                {"email": [str(e)]},
                status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

        response_serializer = AgentSerializer(agent)

        return Response(
            response_serializer.data,
            status=status.HTTP_201_CREATED
        )


class LoginAgentView(AgentAPIView):
    """
    API view for agent login.
    
    POST /api/agents/login/
    {
        "email": "john@example.com",
        "password": "securepass123"
    }
    """

    def post(self, request):
        """
        Handle POST request to authenticate an agent.
        
        Validates credentials and returns agent information if authentication succeeds.
        
        Args:
            request: The HTTP request object
            
        Returns:
            Response: JSON response with agent data or error message
        """
        # Validate the input
        serializer = LoginAgentSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        # Extract validated data
        email = serializer.validated_data['email']
        password = serializer.validated_data['password']

        repository = self.get_repository()
        use_case = LoginAgentUseCase(repository)

        try:
            agent = use_case.execute(email=email, password=password)
        except (InvalidAgentCredentialsError, InactiveAgentError) as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_401_UNAUTHORIZED
            )
        except Exception as e:
            return Response(
                {"error": "An error occurred during login"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Prepare response
        response_data = {
            "id": agent.id,
            "name": agent.name,
            "email": agent.email,
            "is_active": agent.is_active,
            "message": "Login successful"
        }

        response_serializer = LoginResponseSerializer(response_data)
        return Response(response_serializer.data, status=status.HTTP_200_OK)


class ListAgentsView(AgentAPIView):
    """
    API view for listing all agents.
    
    GET /api/agents/list/
    """

    def get(self, request):
        """
        Handle GET request to list all agents.
        
        Args:
            request: The HTTP request object
            
        Returns:
            Response: JSON response with list of agents
        """
        repository = self.get_repository()
        use_case = ListAgentsUseCase(repository)

        try:
            agents = use_case.execute()
            serializer = AgentSerializer(agents, many=True)
            return Response(
                {
                    "count": len(agents),
                    "agents": serializer.data
                },
                status=status.HTTP_200_OK
            )
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )


class GetAgentView(AgentAPIView):
    """
    API view for retrieving a specific agent.
    
    GET /api/agents/<id>/
    """

    def get(self, request, agent_id):
        """
        Handle GET request to retrieve a specific agent.
        
        Args:
            request: The HTTP request object
            agent_id: The ID of the agent to retrieve
            
        Returns:
            Response: JSON response with agent data or error message
        """
        repository = self.get_repository()
        use_case = GetAgentUseCase(repository)

        try:
            agent = use_case.execute(agent_id)
            serializer = AgentSerializer(agent)
            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )
        except AgentNotFoundError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )


class UpdateAgentView(AgentAPIView):
    """
    API view for updating an agent.
    
    PATCH /api/agents/<id>/
    {
        "name": "Updated Name",
        "email": "updated@example.com",
        "is_active": true
    }
    """

    def patch(self, request, agent_id):
        """
        Handle PATCH request to update an agent.
        
        Args:
            request: The HTTP request object
            agent_id: The ID of the agent to update
            
        Returns:
            Response: JSON response with updated agent data or error message
        """
        # Validate the input
        serializer = UpdateAgentSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        # Extract validated data (only provided fields)
        name = serializer.validated_data.get('name')
        email = serializer.validated_data.get('email')
        is_active = serializer.validated_data.get('is_active')

        repository = self.get_repository()
        use_case = UpdateAgentUseCase(repository)

        try:
            agent = use_case.execute(
                agent_id=agent_id,
                name=name,
                email=email,
                is_active=is_active
            )
            response_serializer = AgentSerializer(agent)
            return Response(
                response_serializer.data,
                status=status.HTTP_200_OK
            )
        except DuplicateAgentEmailError as e:
            return Response(
                {"email": [str(e)]},
                status=status.HTTP_400_BAD_REQUEST
            )
        except AgentNotFoundError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )


class DeleteAgentView(AgentAPIView):
    """
    API view for deleting an agent.
    
    DELETE /api/agents/<id>/
    """

    def delete(self, request, agent_id):
        """
        Handle DELETE request to delete an agent.
        
        Args:
            request: The HTTP request object
            agent_id: The ID of the agent to delete
            
        Returns:
            Response: JSON response confirming deletion or error message
        """
        repository = self.get_repository()
        use_case = DeleteAgentUseCase(repository)

        try:
            use_case.execute(agent_id)
            return Response(
                {"message": "Agent deleted successfully"},
                status=status.HTTP_204_NO_CONTENT
            )
        except AgentNotFoundError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
