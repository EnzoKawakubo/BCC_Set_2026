from dataclasses import dataclass
from typing import Optional

@dataclass
class Nation:
    nation_id: Optional[int]
    nation_name: str
    nation_code: str