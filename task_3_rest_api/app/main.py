"""FastAPI user CRUD application."""
from fastapi import FastAPI, HTTPException
from app.database import connect
from app.models import UserInput, UserOut

app = FastAPI(title='Users API')


def row_dict(row):
    return dict(row)


@app.post('/users', response_model=UserOut, status_code=201)
def create_user(user: UserInput):
    """Create a user; reject duplicate emails."""
    db = connect()
    try:
        cur = db.execute(
            'INSERT INTO users(name, email, age) VALUES(?, ?, ?)',
            (user.name, user.email, user.age),
        )
        db.commit()
        row = db.execute(
            'SELECT * FROM users WHERE id = ?', (cur.lastrowid,)
        ).fetchone()
        return row_dict(row)
    except Exception as exc:
        db.rollback()
        if 'UNIQUE' in str(exc):
            raise HTTPException(409, 'Email already exists')
        raise HTTPException(400, 'Could not create user')
    finally:
        db.close()


@app.get('/users', response_model=list[UserOut])
def list_users():
    """Return all users."""
    db = connect()
    rows = db.execute('SELECT * FROM users ORDER BY id').fetchall()
    db.close()
    return [row_dict(r) for r in rows]


@app.get('/users/{user_id}', response_model=UserOut)
def get_user(user_id: int):
    """Return one user or 404."""
    db = connect()
    row = db.execute('SELECT * FROM users WHERE id=?', (user_id,)).fetchone()
    db.close()
    if row is None:
        raise HTTPException(404, 'User not found')
    return row_dict(row)


@app.put('/users/{user_id}', response_model=UserOut)
def update_user(user_id: int, user: UserInput):
    """Replace user data or return 404/409."""
    db = connect()
    try:
        exists = db.execute(
            'SELECT id FROM users WHERE id = ?', (user_id,)
        ).fetchone()
        if exists is None:
            raise HTTPException(404, 'User not found')
        db.execute(
            'UPDATE users SET name = ?, email = ?, age = ? WHERE id = ?',
            (user.name, user.email, user.age, user_id),
        )
        db.commit()
        updated_row = db.execute(
            'SELECT * FROM users WHERE id = ?', (user_id,)
        ).fetchone()
        return row_dict(updated_row)
    except HTTPException:
        db.rollback()
        raise
    except Exception as exc:
        db.rollback()
        if 'UNIQUE' in str(exc):
            raise HTTPException(409, 'Email already exists')
        raise HTTPException(400, 'Could not update user')
    finally:
        db.close()


@app.delete('/users/{user_id}', status_code=204)
def delete_user(user_id: int):
    """Delete a user or return 404."""
    db = connect()
    cur = db.execute('DELETE FROM users WHERE id=?', (user_id,))
    db.commit()
    db.close()
    if cur.rowcount == 0:
        raise HTTPException(404, 'User not found')
