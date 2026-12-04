"""Product model."""
from dataclasses import dataclass


@dataclass
class Product:
    """Store product details and inventory count."""
    id: int
    name: str
    price: float
    quantity: int
