import os
import pytest
import sqlite3
from app import app, init_db, DB_FILE

@pytest.fixture
def client():
    app.config['TESTING'] = True
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)
    init_db()
    with app.test_client() as client:
        yield client

def test_index_page(client):
    rv = client.get('/')
    assert b'My Expenses' in rv.data
    assert b'Total:' in rv.data

def test_add_expense(client):
    rv = client.post('/add', data=dict(title='Lunch', amount='15.50'), follow_redirects=True)
    assert b'Lunch' in rv.data
    assert b'15.50' in rv.data
    
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('SELECT title, amount FROM expenses WHERE title=?', ('Lunch',))
    expense = c.fetchone()
    conn.close()
    
    assert expense is not None
    assert expense[0] == 'Lunch'
    assert expense[1] == 15.50
