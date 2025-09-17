import pytest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app


@pytest.fixture
def client():
    app.testing = True
    with app.test_client() as client:
        yield client

def test_home_status_code(client):
    res = client.get("/")
    assert res.status_code == 200

def test_home_content(client):
    res = client.get("/")
    # ajuste aqui se o seu app.py retorna outra mensagem!
    assert "Olá, Juliana" in res.get_data(as_text=True)

def test_home_content_type(client):
    res = client.get("/")
    assert "text/html" in res.content_type

def test_404_for_missing_route(client):
    res = client.get("/rota-que-nao-existe")
    assert res.status_code == 404

def test_home_view_registered():
    assert "home" in app.view_functions
