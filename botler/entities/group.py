from dataclasses import dataclass
from uuid import UUID
from datetime import datetime

@dataclass
class Group:
    id: UUID
    name: str