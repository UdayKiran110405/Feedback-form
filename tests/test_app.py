import os
import tempfile
import pytest
from app import app, init_db

@pytest.fixture
def client():
    db_fd, app.config['DATABASE'] = tempfile.mkstemp()
    app.config['TESTING'] = True
    client = app.test_client()

    with app.app_context():
        init_db()

    yield client
    os.close(db_fd)
    os.unlink(app.config['DATABASE'])

def test_home_route(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Submit Your Feedback' in response.data

def test_feedback_submission(client):
    response = client.post('/', data={'name': 'Uday', 'comments': 'Great project!'}, follow_redirects=True)
    assert response.status_code == 200
    assert b'Thanks for your feedback!' in response.data

def test_admin_route(client):
    client.post('/', data={'name': 'Uday', 'comments': 'Test comment'}, follow_redirects=True)
    response = client.get('/admin')
    assert response.status_code == 200
    assert b'Submitted Feedback' in response.data
    assert b'Uday' in response.data 
