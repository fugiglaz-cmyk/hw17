"""A small bank-account model used for pytest practice."""
from typing import Any


class BankAccount:
    """Represent a bank account and its successful transaction history."""

    def __init__(self, owner: str, initial_balance: float = 0) -> None:
        """Create an account, rejecting empty owners and negative balances."""
        if not isinstance(owner, str) or not owner.strip():
            raise ValueError('Owner is required')
        if initial_balance < 0:
            raise ValueError('Initial balance cannot be negative')
        self.owner = owner
        self._balance = initial_balance
        self._history: list[dict[str, Any]] = []

    def deposit(self, amount: float) -> None:
        """Add a positive amount and record the transaction."""
        if amount <= 0:
            raise ValueError('Amount must be positive')
        self._balance += amount
        self._history.append(
            {'type': 'deposit', 'amount': amount, 'balance': self._balance}
        )

    def withdraw(self, amount: float) -> None:
        """Withdraw a positive amount not exceeding the balance."""
        if amount <= 0:
            raise ValueError('Amount must be positive')
        if amount > self._balance:
            raise ValueError('Insufficient funds')
        self._balance -= amount
        self._history.append(
            {'type': 'withdraw', 'amount': amount, 'balance': self._balance}
        )

    def transfer(self, another_account: 'BankAccount', amount: float) -> None:
        """Transfer money atomically between two different accounts."""
        if another_account is self:
            raise ValueError('Cannot transfer to same account')
        if amount <= 0:
            raise ValueError('Amount must be positive')
        if amount > self._balance:
            raise ValueError('Insufficient funds')
        self._balance -= amount
        another_account._balance += amount
        self._history.append(
            {
                'type': 'transfer_out',
                'amount': amount,
                'to': another_account.owner,
                'balance': self._balance,
            }
        )
        another_account._history.append(
            {
                'type': 'transfer_in',
                'amount': amount,
                'from': self.owner,
                'balance': another_account._balance,
            }
        )

    def get_balance(self) -> float:
        """Return the current balance."""
        return self._balance

    def get_transaction_history(self) -> list[dict[str, Any]]:
        """Return a copy of the history to prevent external mutation."""
        return [entry.copy() for entry in self._history]
