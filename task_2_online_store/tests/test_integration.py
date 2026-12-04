"""End-to-end integration scenario and mocked payment."""
from unittest.mock import Mock
import pytest
from app.order_service import OrderService


def test_store_scenario(repo, cart, payment):
    cart.add(1)
    cart.add(2)
    assert cart.total() == 1025
    service = OrderService(repo, payment)
    order = service.checkout(cart)
    assert order['status'] == 'paid' and order['total'] == 1025
    assert repo.get(1).quantity == 4 and repo.get(2).quantity == 9


def test_payment_is_mocked(repo, cart):
    gateway = Mock()
    gateway.pay.return_value = True
    cart.add(2, 3)
    service = OrderService(repo, gateway)
    service.checkout(cart)
    gateway.pay.assert_called_once_with(75)


def test_payment_mock_error_leaves_stock(repo, cart):
    gateway = Mock()
    gateway.pay.side_effect = RuntimeError('payment down')
    cart.add(2)
    stock = repo.get(2).quantity
    with pytest.raises(RuntimeError):
        OrderService(repo, gateway).checkout(cart)
    assert repo.get(2).quantity == stock
