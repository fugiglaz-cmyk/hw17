"""Unit tests for BankAccount."""
import pytest
from app.bank_account import BankAccount


@pytest.fixture
def account():
    """Return an account with a known balance."""
    return BankAccount('Alice', 100)


@pytest.fixture
def recipient():
    """Return a second account for transfer tests."""
    return BankAccount('Bob', 25)


@pytest.mark.parametrize('owner', ['', '   ', None])
def test_owner_required(owner):
    with pytest.raises(ValueError):
        BankAccount(owner)


@pytest.mark.parametrize('balance', [-1, -100])
def test_negative_initial_balance(balance):
    with pytest.raises(ValueError):
        BankAccount('A', balance)


def test_zero_initial_balance():
    assert BankAccount('A').get_balance() == 0


def test_initial_balance_boundary():
    assert BankAccount('A', 0).get_balance() == 0


def test_deposit(account):
    account.deposit(20)
    assert account.get_balance() == 120


def test_deposit_boundary(account):
    account.deposit(0.01)
    assert account.get_balance() == pytest.approx(100.01)


@pytest.mark.parametrize('amount', [0, -1, -100])
def test_invalid_deposit_unchanged(account, amount):
    before = account.get_transaction_history()
    with pytest.raises(ValueError):
        account.deposit(amount)
    assert account.get_balance() == 100
    assert account.get_transaction_history() == before


def test_withdraw(account):
    account.withdraw(40)
    assert account.get_balance() == 60


def test_withdraw_exact_balance(account):
    account.withdraw(100)
    assert account.get_balance() == 0


@pytest.mark.parametrize('amount', [0, -1])
def test_invalid_withdraw_unchanged(account, amount):
    before = account.get_transaction_history()
    with pytest.raises(ValueError):
        account.withdraw(amount)
    assert account.get_balance() == 100
    assert account.get_transaction_history() == before


def test_withdraw_too_much_unchanged(account):
    before = account.get_transaction_history()
    with pytest.raises(ValueError):
        account.withdraw(100.01)
    assert account.get_balance() == 100
    assert account.get_transaction_history() == before


def test_transfer(account, recipient):
    account.transfer(recipient, 30)
    assert account.get_balance() == 70 and recipient.get_balance() == 55
    assert len(account.get_transaction_history()) == 1
    assert len(recipient.get_transaction_history()) == 1


def test_transfer_exact_balance(account, recipient):
    account.transfer(recipient, 100)
    assert account.get_balance() == 0 and recipient.get_balance() == 125


@pytest.mark.parametrize('amount', [0, -1])
def test_invalid_transfer_unchanged(account, recipient, amount):
    a = account.get_transaction_history()
    b = recipient.get_transaction_history()
    with pytest.raises(ValueError):
        account.transfer(recipient, amount)
    assert account.get_balance() == 100 and recipient.get_balance() == 25
    assert account.get_transaction_history() == a
    assert recipient.get_transaction_history() == b


def test_transfer_to_self_unchanged(account):
    history = account.get_transaction_history()
    with pytest.raises(ValueError):
        account.transfer(account, 10)
    assert account.get_balance() == 100
    assert account.get_transaction_history() == history


def test_transfer_insufficient_funds(account, recipient):
    a = account.get_transaction_history()
    b = recipient.get_transaction_history()
    with pytest.raises(ValueError):
        account.transfer(recipient, 101)
    assert account.get_balance() == 100 and recipient.get_balance() == 25
    assert account.get_transaction_history() == a
    assert recipient.get_transaction_history() == b


def test_transaction_history(account):
    account.deposit(10)
    account.withdraw(5)
    history = account.get_transaction_history()
    assert [item['type'] for item in history] == ['deposit', 'withdraw']
    assert history[-1]['balance'] == 105


def test_history_copy_is_safe(account):
    history = account.get_transaction_history()
    history.append({'fake': True})
    assert account.get_transaction_history() == []


def test_multiple_operations(account, recipient):
    account.deposit(20)
    account.transfer(recipient, 50)
    account.withdraw(10)
    assert account.get_balance() == 60 and recipient.get_balance() == 75
    assert len(account.get_transaction_history()) == 3
