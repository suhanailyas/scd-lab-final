import pytest

from models import RegistrationError
from service import EventService


@pytest.fixture
def service():
    s = EventService()
    s.add_event("AI Workshop", 2)
    return s


def test_add_and_list_events(service):
    service.add_event("Seminar", 5)
    assert [e.title for e in service.list_events()] == ["AI Workshop", "Seminar"]


def test_successful_registration(service):
    service.register(1, "Ali")
    assert service.get_event(1).seats_left == 1


def test_duplicate_registration_ignores_case_and_spaces(service):
    service.register(1, "Ali Khan")
    with pytest.raises(RegistrationError, match="already"):
        service.register(1, "  ali   KHAN ")


def test_invalid_event_id(service):
    with pytest.raises(RegistrationError, match="Invalid event ID"):
        service.register(99, "Ali")


def test_capacity_limit(service):
    service.register(1, "Ali")
    service.register(1, "Sara")
    with pytest.raises(RegistrationError, match="full"):
        service.register(1, "Ahmed")


def test_cancel_frees_a_seat(service):
    service.register(1, "Ali")
    service.cancel(1, "ali")
    assert service.get_event(1).seats_left == 2


def test_cancel_unregistered_student(service):
    with pytest.raises(RegistrationError, match="not registered"):
        service.cancel(1, "Ali")


@pytest.mark.parametrize("name", ["", "   ", "x" * 61, "bad\x00name"])
def test_invalid_student_name(service, name):
    with pytest.raises(RegistrationError):
        service.register(1, name)


@pytest.mark.parametrize("capacity", [0, -1, 1001])
def test_invalid_capacity(service, capacity):
    with pytest.raises(RegistrationError, match="Capacity"):
        service.add_event("Bad", capacity)


@pytest.mark.parametrize("capacity", [1, 1000])
def test_capacity_boundaries_accepted(service, capacity):
    assert service.add_event("Edge", capacity).capacity == capacity
