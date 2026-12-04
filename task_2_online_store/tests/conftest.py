"""Shared store fixtures."""
import pytest
from app.product import Product
from app.repository import ProductRepository
from app.cart_service import CartService
from app.payment_service import PaymentService
from app.order_service import OrderService


@pytest.fixture
def repo():
    r = ProductRepository()
    r.add(Product(1, 'Laptop', 1000, 5))
    r.add(Product(2, 'Mouse', 25, 10))
    return r


@pytest.fixture
def cart(repo):
    return CartService(repo)


@pytest.fixture
def payment():
    return PaymentService()


@pytest.fixture
def order_service(repo, payment):
    return OrderService(repo, payment)
