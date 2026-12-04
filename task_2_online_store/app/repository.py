"""In-memory product repository."""
from app.product import Product


class ProductRepository:
    """CRUD operations for products."""

    def __init__(self):
        self._products: dict[int, Product] = {}

    def add(self, product: Product) -> None:
        """Add a product; reject duplicate IDs and invalid values."""
        if product.id in self._products:
            raise ValueError('Duplicate product ID')
        if product.price < 0 or product.quantity < 0:
            raise ValueError('Invalid product values')
        self._products[product.id] = product

    def get(self, product_id: int) -> Product:
        """Get product by ID or raise KeyError."""
        if product_id not in self._products:
            raise KeyError('Product not found')
        return self._products[product_id]

    def get_all(self) -> list[Product]:
        """Return catalog list."""
        return list(self._products.values())

    def delete(self, product_id: int) -> None:
        """Delete product or raise KeyError."""
        if product_id not in self._products:
            raise KeyError('Product not found')
        del self._products[product_id]
