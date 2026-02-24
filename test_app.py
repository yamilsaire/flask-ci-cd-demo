from app import app

def test_home():
    client = app.test_client()
    response = client.get("/")
    # Nota: Asegúrate de que el texto coincida exactamente con tu app.py
    assert response.data == "¡Hola, CI/CD con DevOps!"