
import socket
import pytest
from unittest.mock import Mock, call

from payment_service import PaymentService, GatewayTimeout


# Prevent tests from opening network connections
@pytest.fixture(autouse=True)
def block_network(monkeypatch):
    def blocked(*args, **kwargs):
        raise AssertionError("Network access is blocked during tests")

    monkeypatch.setattr(socket, "socket", blocked)
    monkeypatch.setattr(socket, "create_connection", blocked)


def test_successful_payment():
    gateway = Mock()
    gateway.charge.return_value = {"status": "ok"}

    service = PaymentService(gateway)

    result = service.pay(500, "tok_123")

    assert result == "PAID"

    gateway.charge.assert_called_once_with(500, "tok_123")


def test_payment_timeout_retries_three_times():
    gateway = Mock()
    gateway.charge.side_effect = GatewayTimeout

    service = PaymentService(gateway)

    result = service.pay(500, "tok_123")

    assert result == "FAILED"

    assert gateway.charge.call_count == 3

    gateway.charge.assert_has_calls([
        call(500, "tok_123"),
        call(500, "tok_123"),
        call(500, "tok_123")
    ])


def test_payment_failure_response():
    gateway = Mock()
    gateway.charge.return_value = {"status": "failed"}

    service = PaymentService(gateway)

    result = service.pay(500, "tok_123")

    assert result == "FAILED"
    gateway.charge.assert_called_once_with(500, "tok_123")
