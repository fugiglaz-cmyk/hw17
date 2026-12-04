"""API behavior tests."""
import pytest


def test_create(client, sample):
    r = client.post('/users', json=sample)
    assert r.status_code == 201 and r.json()['email'] == sample['email']


def test_list_empty(client):
    assert client.get('/users').json() == []


def test_list(client, sample):
    client.post('/users', json=sample)
    assert len(client.get('/users').json()) == 1


def test_get(client, sample):
    u = client.post('/users', json=sample).json()
    r = client.get(f"/users/{u['id']}")
    assert r.status_code == 200 and r.json() == u


@pytest.mark.parametrize('uid', [0, 999])
def test_missing_user(client, uid):
    assert client.get(f'/users/{uid}').status_code == 404


def test_duplicate_email(client, sample):
    client.post('/users', json=sample)
    assert client.post('/users', json=sample).status_code == 409


@pytest.mark.parametrize(
    'payload',
    [
        {'name': '', 'email': 'a@b.com', 'age': 20},
        {'name': 'A', 'email': 'a', 'age': 20},
        {'name': 'A', 'email': 'a@b.com', 'age': -1},
        {'name': 'A', 'email': 'a@b.com', 'age': 121},
        {'name': 'A', 'email': 'a@b.com', 'age': 'old'},
    ],
)
def test_validation(client, payload):
    assert client.post('/users', json=payload).status_code == 422


def test_update(client, sample):
    uid = client.post('/users', json=sample).json()['id']
    sample['name'] = 'Updated'
    r = client.put(f'/users/{uid}', json=sample)
    assert r.status_code == 200 and r.json()['name'] == 'Updated'


def test_update_missing(client, sample):
    assert client.put('/users/999', json=sample).status_code == 404


def test_update_duplicate_email(client, sample):
    client.post('/users', json=sample)
    other = {'name': 'Bob', 'email': 'bob@example.com', 'age': 22}
    uid = client.post('/users', json=other).json()['id']
    assert client.put(f'/users/{uid}', json=sample).status_code == 409


def test_delete(client, sample):
    uid = client.post('/users', json=sample).json()['id']
    assert client.delete(f'/users/{uid}').status_code == 204
    assert client.get(f'/users/{uid}').status_code == 404


def test_delete_missing(client):
    assert client.delete('/users/999').status_code == 404


def test_bad_path(client):
    assert client.get('/users/not-an-id').status_code == 422


def test_isolation(client, sample):
    client.post('/users', json=sample)
    client2 = client
    assert len(client2.get('/users').json()) == 1


def test_json_response_fields(client, sample):
    response = client.post('/users', json=sample)
    assert set(response.json()) == {'id', 'name', 'email', 'age'}
