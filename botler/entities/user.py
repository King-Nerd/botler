from dataclasses import dataclass
from uuid import UUID
from datetime import datetime

@dataclass
class User:
    id: int
    discord_tag: str