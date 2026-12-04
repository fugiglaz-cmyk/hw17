"""Order creation and stock reservation."""
from app.cart_service import CartService
from app.repository import ProductRepository
from app.payment_service import PaymentService


class OrderService:
    """Validate and process orders; inventory is deducted after payment."""

    def __init__(self, repo: ProductRepository, payment: PaymentService):
        self.repo = repo
        self.payment = payment
        self._orders = []

    def checkout(self, cart: CartService) -> dict:
        """Create and pay for an order, leaving stock unchanged on failure."""
        items = cart.items()
        if not items:
            raise ValueError('Cart is empty')
        for pid, qty in items.items():
            if self.repo.get(pid).quantity < qty:
                raise ValueError('Insufficient stock')
        total = cart.total()
        self.payment.pay(total)
        for pid, qty in items.items():
            self.repo.get(pid).quantity -= qty
        order = {
            'id': len(self._orders) + 1,
            'items': items.copy(),
            'total': total,
            'status': 'paid',
        }
        self._orders.append(order)
        return order.copy()

    def orders(self) -> list[dict]:
        """Return a copy of orders list."""
        return [o.copy() for o in self._orders]
