from dataclasses import dataclass, field

@dataclass
class Task:
    """Represents a single task in the to-do list."""
    id: int
    title: str = ""
    description: str = ""
    status: str = field(default="incomplete")

