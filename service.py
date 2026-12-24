"""Business rules (service layer). No input() or print() here."""
from models import Event, RegistrationError

MAX_TEXT = 60
MAX_CAPACITY = 1000


def clean_text(value: str, label: str) -> str:
    """Return value with extra spaces removed.

    Args:
        value: Raw user text.
        label: Field name used in the error message.

    Raises:
        RegistrationError: If empty, too long or not printable.
    """
    text = " ".join(value.split())
    if not text:
        raise RegistrationError(f"{label} cannot be empty.")
    if len(text) > MAX_TEXT or not text.isprintable():
        raise RegistrationError(f"{label} is invalid (max {MAX_TEXT} characters).")
    return text


class EventService:
    """Keeps events in memory and applies the registration rules."""

    def __init__(self) -> None:
        self._events: dict[int, Event] = {}
        self._next_id = 1

    def add_event(self, title: str, capacity: int) -> Event:
        """Create, store and return a new event.

        Raises:
            RegistrationError: If the title or capacity is invalid.
        """
        title = clean_text(title, "Event title")
        if not 1 <= capacity <= MAX_CAPACITY:
            raise RegistrationError(f"Capacity must be 1 to {MAX_CAPACITY}.")
        event = Event(self._next_id, title, capacity)
        self._events[event.event_id] = event
        self._next_id += 1
        return event

    def list_events(self) -> list[Event]:
        """Return all events in the order they were added."""
        return list(self._events.values())

    def get_event(self, event_id: int) -> Event:
        """Return the event with this ID.

        Raises:
            RegistrationError: If the ID does not exist.
        """
        if event_id not in self._events:
            raise RegistrationError("Invalid event ID.")
        return self._events[event_id]

    def register(self, event_id: int, student: str) -> None:
        """Register a student; changes the event's student list.

        Raises:
            RegistrationError: Invalid name or ID, duplicate, or event full.
        """
        name = clean_text(student, "Student name")
        event = self.get_event(event_id)
        key = name.casefold()
        if key in event.students:
            raise RegistrationError("Student is already registered.")
        if event.is_full():
            raise RegistrationError("Event is full.")
        event.students[key] = name

    def cancel(self, event_id: int, student: str) -> None:
        """Remove a registration; changes the event's student list.

        Raises:
            RegistrationError: Invalid name or ID, or not registered.
        """
        name = clean_text(student, "Student name")
        event = self.get_event(event_id)
        if event.students.pop(name.casefold(), None) is None:
            raise RegistrationError("Student is not registered for this event.")
