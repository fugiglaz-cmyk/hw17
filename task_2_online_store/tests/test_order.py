import pytest


def test_checkout_success(repo, cart, order_service):
    cart.add(1)
    cart.add(2, 2)
    order = order_service.checkout(cart)
    assert order['status'] == 'paid' and order['total'] == 1050
    assert repo.get(1).quantity == 4 and repo.get(2).quantity == 8


def test_empty_cart(cart, order_service):
    with pytest.raises(ValueError):
        order_service.checkout(cart)


def test_insufficient_stock_at_checkout(repo, cart, order_service):
    cart.add(1, 2)
    repo.get(1).quantity = 1
    with pytest.raises(ValueError):
        order_service.checkout(cart)


def test_payment_failure_no_stock_change(repo, cart):
    from app.order_service import OrderService
    from app.payment_service import PaymentService
    cart.add(1)
    service = OrderService(repo, PaymentService(fail=True))
    stock = repo.get(1).quantity
    with pytest.raises(RuntimeError):
        service.checkout(cart)
    assert repo.get(1).quantity == stock


@pytest.mark.parametrize('amount', [0, -1])
def test_invalid_payment(amount, payment):
    with pytest.raises(ValueError):
        payment.pay(amount)


def test_order_list(order_service, cart):
    cart.add(2)
    order_service.checkout(cart)
    assert len(order_service.orders()) == 1
