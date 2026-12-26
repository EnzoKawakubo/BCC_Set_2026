from dataclasses import dataclass
from datetime import date
from typing import Optional

@dataclass
class Document:
    document_id: Optional[int]
    traveler_id: int
    document_number: str
    document_type: str
    issue_date: date
    expiration_date: date
    issuing_country_id: int