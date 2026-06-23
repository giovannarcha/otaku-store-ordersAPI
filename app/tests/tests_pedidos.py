from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_criar_pedido():

    response = client.post(
        "/pedidos/",
        json={
            "cliente": "Giovanna",
            "produto": "Figure Sakura Haruno",
            "quantidade": 1
        }
    )

    assert response.status_code == 200

    dados = response.json()

    assert dados["cliente"] == "Giovanna"
    assert dados["status"] == "PENDENTE"


def test_listar_pedidos():

    response = client.get("/pedidos/")

    assert response.status_code == 200