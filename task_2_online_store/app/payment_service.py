"""Payment service simulation."""


class PaymentService:
    """Simulate payment processing with optional failure."""

    def __init__(self, fail: bool = False):
        self.fail = fail

    def pay(self, amount: float) -> bool:
        """Return True on simulated payment success."""
        if amount <= 0:
            raise ValueError('Payment must be positive')
        if self.fail:
            raise RuntimeError('Payment provider error')
        return True
