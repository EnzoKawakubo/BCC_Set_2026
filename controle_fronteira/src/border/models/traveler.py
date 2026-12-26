from dataclasses import dataclass
from datetime import date
from typing import Optional

@dataclass
class Traveler:
    traveler_id: Optional[int]
    full_name: str
    birth_date: date
    nationality_id: int
    created_at: Optional[date] = None