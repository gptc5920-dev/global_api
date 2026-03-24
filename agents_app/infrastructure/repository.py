"""
Repository pattern implementation for Agent persistence
"""

from agents_app.domain.agent import Agent
from agents_app.infrastructure.models import AgentModel
from django.contrib.auth.hashers import check_password, make_password


class AgentRepository:
    """
    Repository for Agent domain objects.
    
    Handles the persistence of Agent objects to the database
    (via AgentModel) while maintaining a clear separation between
    the domain layer and the database layer.
    """

    model = AgentModel

    def save(self, agent: Agent, password: str = None) -> Agent:
        """
        Save an agent to the database.
        
        Args:
            agent: The Agent domain object to save
            password: The plain text password to hash and save (optional)
            
        Returns:
            Agent: The saved agent with its database ID
        """
        # Hash password if provided
        hashed_password = None
        if password:
            hashed_password = make_password(password)
        
        # Create or update the database model
        agent_model = AgentModel.objects.create(
            name=agent.name,
            email=agent.email,
            password=hashed_password,
            is_active=agent.is_active,
        )

        return self._model_to_domain(agent_model)

    def get_by_id(self, agent_id: int) -> Agent:
        """
        Retrieve an agent by ID.
        
        Args:
            agent_id: The ID of the agent
            
        Returns:
            Agent: The agent domain object
        """
        agent_model = AgentModel.objects.get(id=agent_id)
        return self._model_to_domain(agent_model)

    def get_by_email(self, email: str) -> Agent:
        """
        Retrieve an agent by email.
        
        Args:
            email: The email of the agent
            
        Returns:
            Agent: The agent domain object
        """
        agent_model = AgentModel.objects.get(email=email)
        return self._model_to_domain(agent_model)

    def email_exists(self, email: str, exclude_id: int = None) -> bool:
        query = AgentModel.objects.filter(email=email)
        if exclude_id is not None:
            query = query.exclude(id=exclude_id)
        return query.exists()

    def authenticate(self, email: str, password: str) -> Agent | None:
        try:
            agent_model = AgentModel.objects.get(email=email)
        except AgentModel.DoesNotExist:
            return None

        if not check_password(password, agent_model.password):
            return None

        return self._model_to_domain(agent_model)

    def list_all(self) -> list:
        """
        Retrieve all agents.
        
        Returns:
            list: List of Agent domain objects
        """
        agent_models = AgentModel.objects.all()
        return [self._model_to_domain(model) for model in agent_models]

    def update(self, agent: Agent) -> Agent:
        """
        Update an existing agent in the database.
        
        Args:
            agent: The Agent domain object with updated fields
            
        Returns:
            Agent: The updated agent object
        """
        agent_model = AgentModel.objects.get(id=agent.id)
        agent_model.name = agent.name
        agent_model.email = agent.email
        agent_model.is_active = agent.is_active
        agent_model.save()
        return self._model_to_domain(agent_model)

    def delete(self, agent_id: int) -> bool:
        """
        Delete an agent from the database.
        
        Args:
            agent_id: The ID of the agent to delete
            
        Returns:
            bool: True if deletion was successful
        """
        agent_model = AgentModel.objects.get(id=agent_id)
        agent_model.delete()
        return True

    def _model_to_domain(self, agent_model: AgentModel) -> Agent:
        """
        Convert a database model to a domain object.
        
        Args:
            agent_model: The AgentModel instance
            
        Returns:
            Agent: The agent domain object
        """
        return Agent(
            agent_id=agent_model.id,
            name=agent_model.name,
            email=agent_model.email,
            is_active=agent_model.is_active,
            created_at=agent_model.created_at,
            updated_at=agent_model.updated_at,
        )
