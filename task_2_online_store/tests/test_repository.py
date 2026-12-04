import pytest
from app.product import Product
from app.repository import ProductRepository


def test_add_and_get(repo):
    assert repo.get(1).name == 'Laptop'


def test_get_all(repo):
    assert len(repo.get_all()) == 2


@pytest.mark.parametrize('pid', [99, -1])
def test_missing_product(repo, pid):
    with pytest.raises(KeyError):
        repo.get(pid)


def test_delete(repo):
    repo.delete(2)
    assert len(repo.get_all()) == 1


def test_delete_missing(repo):
    with pytest.raises(KeyError):
        repo.delete(99)


@pytest.mark.parametrize('price,qty', [(-1, 1), (1, -1)])
def test_invalid_product(price, qty):
    with pytest.raises(ValueError):
        ProductRepository().add(Product(1, 'bad', price, qty))


def test_duplicate(repo):
    with pytest.raises(ValueError):
        repo.add(Product(1, 'duplicate', 1, 1))
