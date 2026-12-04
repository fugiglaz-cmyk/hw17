"""Cart service."""
from app.repository import ProductRepository


class CartService:
    """Manage a cart of product IDs and quantities."""

    def __init__(self, repository: ProductRepository):
        self.repository = repository
        self._items: dict[int, int] = {}

    def add(self, product_id: int, quantity: int = 1) -> None:
        """Add product quantity to cart after inventory validation."""
        product = self.repository.get(product_id)
        if quantity <= 0:
            raise ValueError('Quantity must be positive')
        if self._items.get(product_id, 0) + quantity > product.quantity:
            raise ValueError('Insufficient stock')
        self._items[product_id] = self._items.get(product_id, 0) + quantity

    def remove(self, product_id: int) -> None:
        """Remove an item from cart."""
        if product_id not in self._items:
            raise KeyError('Item not in cart')
        del self._items[product_id]

    def set_quantity(self, product_id: int, quantity: int) -> None:
        """Set cart quantity; zero removes the item."""
        product = self.repository.get(product_id)
        if product_id not in self._items:
            raise KeyError('Item not in cart')
        if quantity < 0 or quantity > product.quantity:
            raise ValueError('Invalid quantity')
        if quantity == 0:
            self.remove(product_id)
        else:
            self._items[product_id] = quantity

    def total(self) -> float:
        """Calculate cart subtotal."""
        return sum(
            self.repository.get(product_id).price * quantity
            for product_id, quantity in self._items.items()
        )

    def items(self) -> dict[int, int]:
        """Return a defensive copy of cart contents."""
        return self._items.copy()
