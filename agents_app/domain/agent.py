"""
Domain layer - Pure Python Agent class, no Django dependencies
"""


class Agent:
    def __init__(
        self,
        name: str,
        email: str,
        is_active: bool = True,
        agent_id: int = None,
        created_at=None,
        updated_at=None,
    ):
        self.id = agent_id
        self.name = name
        self.email = email
        self.is_active = is_active
        self.created_at = created_at
        self.updated_at = updated_at

    def __repr__(self) -> str:
        return f"Agent(id={self.id}, name='{self.name}', email='{self.email}', is_active={self.is_active})"
