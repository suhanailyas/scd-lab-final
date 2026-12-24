import main


def test_admin_disabled_without_pin(monkeypatch):
    monkeypatch.delenv("CAMPUS_ADMIN_PIN", raising=False)
    assert main.is_admin() is False


def test_admin_pin_checked(monkeypatch):
    monkeypatch.setenv("CAMPUS_ADMIN_PIN", "4321")
    monkeypatch.setattr("builtins.input", lambda _: "0000")
    assert main.is_admin() is False
    monkeypatch.setattr("builtins.input", lambda _: "4321")
    assert main.is_admin() is True
