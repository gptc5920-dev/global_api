class AgentError(Exception):
    """Base application exception for agent-related use cases."""


class AgentNotFoundError(AgentError):
    """Raised when an agent cannot be found."""


class DuplicateAgentEmailError(AgentError):
    """Raised when an email is already used by another agent."""


class InvalidAgentCredentialsError(AgentError):
    """Raised when login credentials are invalid."""


class InactiveAgentError(AgentError):
    """Raised when an agent exists but cannot authenticate because it is inactive."""
