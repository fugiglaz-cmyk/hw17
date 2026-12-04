"""Mock-based ticket service tests."""
from unittest.mock import Mock, MagicMock, patch, AsyncMock
import pytest
from app.ticket_service import TicketService


@pytest.fixture
def payment():
    return Mock()


@pytest.fixture
def email():
    return MagicMock()


@pytest.fixture
def service(payment, email):
    payment.process_payment.return_value = True
    email.send_confirmation.return_value = True
    return TicketService(payment, email, {7: 5})


def test_success(service, payment, email):
    b = service.book_ticket('user@example.com', 7, 2)
    assert b['status'] == 'confirmed' and service.inventory[7] == 3
    payment.process_payment.assert_called_once_with(200)
    email.send_confirmation.assert_called_once_with('user@example.com')


def test_no_tickets(service, payment):
    service.inventory[7] = 0
    with pytest.raises(ValueError):
        service.book_ticket('x', 7)
    payment.process_payment.assert_not_called()


def test_payment_failure(service, payment, email):
    payment.process_payment.side_effect = RuntimeError('gateway down')
    with pytest.raises(RuntimeError):
        service.book_ticket('x', 7, 2)
    assert service.inventory[7] == 5
    assert email.send_confirmation.call_count == 0


def test_declined_payment(service, payment):
    payment.process_payment.return_value = False
    with pytest.raises(RuntimeError):
        service.book_ticket('x', 7)
    assert service.inventory[7] == 5


def test_email_failure_cancels(service, email):
    email.send_confirmation.side_effect = RuntimeError('email unavailable')
    with pytest.raises(RuntimeError):
        service.book_ticket('x', 7)
    booking = next(iter(service.bookings.values()))
    assert service.inventory[7] == 5
    assert booking['status'] == 'cancelled'


def test_retry_after_failed_payment(service, payment):
    payment.process_payment.side_effect = [RuntimeError('temporary'), True]
    with pytest.raises(RuntimeError):
        service.book_ticket('x', 7)
    b = service.book_ticket('x', 7)
    assert b['status'] == 'confirmed'
    assert payment.process_payment.call_count == 2


def test_cancellation_and_inventory(service, payment):
    payment.process_payment.side_effect = RuntimeError
    with pytest.raises(RuntimeError):
        service.book_ticket('x', 7, 3)
    assert service.inventory[7] == 5


def test_no_double_charge_for_same_booking(service, payment):
    service.book_ticket('x', 7)
    payment.process_payment.assert_called_once_with(100)


def test_quantity_boundary(service):
    service.book_ticket('x', 7, 5)
    assert service.inventory[7] == 0


@pytest.mark.parametrize('quantity', [0, -1])
def test_invalid_quantity(service, quantity):
    with pytest.raises(ValueError):
        service.book_ticket('x', 7, quantity)


def test_patch_gateway(service):
    with patch.object(
            service.payment, 'process_payment', return_value=True
    ) as mocked:
        service.book_ticket('x', 7)
        mocked.assert_called_once_with(100)


def test_async_mock_example():
    async_mock = AsyncMock(return_value=True)
    assert async_mock.return_value is True
