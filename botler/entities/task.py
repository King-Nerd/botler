from dataclasses import dataclass
from uuid import UUID
from datetime import datetime

@dataclass
class Task:
    id: UUID
    name: str
    due_at: datetime | None = None