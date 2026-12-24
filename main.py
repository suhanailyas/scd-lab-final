"""Command-line interface. Run with: python main.py"""
import hmac
import os

from models import RegistrationError
from service import EventService

MENU = """
1. View events
2. Register for an event
3. Cancel registration
4. Add event (admin)
0. Exit"""


def read_number(prompt: str) -> int:
    """Ask for a whole number; raise RegistrationError if it is not one."""
    try:
        return int(input(prompt))
    except ValueError:
        raise RegistrationError("Please enter a whole number.") from None


def is_admin() -> bool:
    """Check the typed PIN against the CAMPUS_ADMIN_PIN environment variable."""
    pin = os.environ.get("CAMPUS_ADMIN_PIN", "")
    if not pin:
        print("Admin is disabled. Set CAMPUS_ADMIN_PIN first.")
        return False
    if hmac.compare_digest(input("Admin PIN: ").encode(), pin.encode()):
        return True
    print("Wrong PIN.")
    return False


def show_events(service: EventService) -> None:
    """Print every event with its free seats."""
    for event in service.list_events():
        print(f"[{event.event_id}] {event.title} - "
              f"{event.seats_left}/{event.capacity} seats left")


def handle(choice: str, service: EventService) -> None:
    """Run one menu choice and print the result."""
    if choice == "1":
        show_events(service)
    elif choice in ("2", "3"):
        event_id = read_number("Event ID: ")
        name = input("Student name: ")
        if choice == "2":
            service.register(event_id, name)
            print("Registration successful.")
        else:
            service.cancel(event_id, name)
            print("Registration cancelled.")
    elif choice == "4":
        if is_admin():
            title = input("Event title: ")
            event = service.add_event(title, read_number("Capacity: "))
            print(f"Event added with ID {event.event_id}.")
    else:
        print("Invalid choice.")


def main() -> None:
    """Load sample events and show the menu until the user exits."""
    service = EventService()
    service.add_event("AI Workshop", 30)
    service.add_event("Coding Competition", 2)
    while True:
        print(MENU)
        try:
            choice = input("Choice: ").strip()
            if choice == "0":
                break
            handle(choice, service)
        except RegistrationError as error:
            print(f"Error: {error}")
        except (EOFError, KeyboardInterrupt):
            break
    print("Goodbye!")


if __name__ == "__main__":
    main()
