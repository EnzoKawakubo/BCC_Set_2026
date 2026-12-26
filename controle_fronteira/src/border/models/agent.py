from dataclasses import dataclass
from typing import Optional

@dataclass
class Agent:
    agent_id: Optional[int]
    full_name: str
    username: str
    active: bool = True