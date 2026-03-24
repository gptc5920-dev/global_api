from agents_app.domain.agent import Agent
from agents_app.application.exceptions import (
    AgentNotFoundError,
    DuplicateAgentEmailError,
    InactiveAgentError,
    InvalidAgentCredentialsError,
)


class CreateAgentUseCase:
    def __init__(self, repository):
        self.repository = repository

    def execute(self, name: str, email: str, password: str = None) -> Agent:
        if self.repository.email_exists(email=email):
            raise DuplicateAgentEmailError("An agent with this email already exists.")

        agent = Agent(name=name, email=email, is_active=True)
        return self.repository.save(agent, password=password)


class LoginAgentUseCase:
    def __init__(self, repository):
        self.repository = repository

    def execute(self, email: str, password: str) -> Agent:
        agent = self.repository.authenticate(email=email, password=password)
        if agent is None:
            raise InvalidAgentCredentialsError("Invalid email or password")
        if not agent.is_active:
            raise InactiveAgentError("Agent account is inactive")
        return agent


class GetAgentUseCase:
    def __init__(self, repository):
        self.repository = repository

    def execute(self, agent_id: int) -> Agent:
        try:
            return self.repository.get_by_id(agent_id)
        except self.repository.model.DoesNotExist:
            raise AgentNotFoundError("Agent not found")


class ListAgentsUseCase:
    def __init__(self, repository):
        self.repository = repository

    def execute(self) -> list:
        return self.repository.list_all()


class UpdateAgentUseCase:
    def __init__(self, repository):
        self.repository = repository

    def execute(self, agent_id: int, name: str = None, email: str = None, is_active: bool = None) -> Agent:
        try:
            agent = self.repository.get_by_id(agent_id)
        except self.repository.model.DoesNotExist:
            raise AgentNotFoundError("Agent not found")

        if email and self.repository.email_exists(email=email, exclude_id=agent_id):
            raise DuplicateAgentEmailError("An agent with this email already exists.")

        if name is not None:
            agent.name = name
        if email is not None:
            agent.email = email
        if is_active is not None:
            agent.is_active = is_active

        return self.repository.update(agent)


class DeleteAgentUseCase:
    def __init__(self, repository):
        self.repository = repository

    def execute(self, agent_id: int) -> bool:
        try:
            return self.repository.delete(agent_id)
        except self.repository.model.DoesNotExist:
            raise AgentNotFoundError("Agent not found")
