from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Inspect:
    inspection_id: Optional[int]
    traveler_id: int
    agent_id: int
    decision: str
    justification: str
    inspection_date: Optional[datetime] = None