import pytest


def test_add(cart):
    cart.add(1, 2)
    assert cart.items() == {1: 2}


def test_remove(cart):
    cart.add(2)
    cart.remove(2)
    assert cart.items() == {}


def test_set_quantity(cart):
    cart.add(1)
    cart.set_quantity(1, 3)
    assert cart.items()[1] == 3


def test_set_zero_removes(cart):
    cart.add(1)
    cart.set_quantity(1, 0)
    assert cart.items() == {}


def test_total(cart):
    cart.add(1)
    cart.add(2, 2)
    assert cart.total() == 1050


@pytest.mark.parametrize('quantity', [0, -1])
def test_invalid_add_quantity(cart, quantity):
    with pytest.raises(ValueError):
        cart.add(1, quantity)


def test_add_exceeds_stock(cart):
    with pytest.raises(ValueError):
        cart.add(1, 6)


def test_add_missing_product(cart):
    with pytest.raises(KeyError):
        cart.add(99)


def test_remove_missing(cart):
    with pytest.raises(KeyError):
        cart.remove(99)


def test_set_quantity_missing(cart):
    with pytest.raises(KeyError):
        cart.set_quantity(1, 2)


def test_set_quantity_overstock(cart):
    cart.add(1)
    with pytest.raises(ValueError):
        cart.set_quantity(1, 6)
