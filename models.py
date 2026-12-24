"""Data classes and errors for Campus Event Registration."""
from dataclasses import dataclass, field


class RegistrationError(Exception):
    """Raised when a requested operation breaks a business rule."""


@dataclass
class Event:
    """One campus event.

    Attributes:
        event_id: Positive unique number.
        title: Event name.
        capacity: Maximum number of students.
        students: Registered names, keyed by lower-case name.
    """

    event_id: int
    title: str
    capacity: int
    students: dict[str, str] = field(default_factory=dict)

    @property
    def seats_left(self) -> int:
        """Return the number of free seats."""
        return self.capacity - len(self.students)

    def is_full(self) -> bool:
        """Return True when no seat is free."""
        return len(self.students) >= self.capacity
