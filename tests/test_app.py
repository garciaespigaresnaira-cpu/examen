from unittest.mock import MagicMock
import psycopg
import app as aplicacion


def test_health_ok(monkeypatch):
    conexion = MagicMock()

    monkeypatch.setattr(
        aplicacion, "conectar_bd", lambda: conexion
    )

    cliente = aplicacion.app.test_client()
    respuesta = cliente.get("/health")

    assert respuesta.status_code == 200
    assert respuesta.get_json() == {"status": "ok"}


def test_health_error(monkeypatch):
    def fallo_bd():
        raise psycopg.OperationalError("Error de conexion")

    monkeypatch.setattr(
        aplicacion, "conectar_bd", fallo_bd
    )

    cliente = aplicacion.app.test_client()
    respuesta = cliente.get("/health")

    assert respuesta.status_code == 503
    assert respuesta.get_json() == {"status": "error"}


def test_equipos(monkeypatch):
    conexion = MagicMock()

    cursor = conexion.__enter__.return_value.cursor.return_value.__enter__.return_value

    cursor.fetchall.return_value = [
        (1, "Servidor Debian 13", "Servidor", "Operativo")
    ]

    monkeypatch.setattr(
        aplicacion, "conectar_bd", lambda: conexion
    )

    cliente = aplicacion.app.test_client()
    respuesta = cliente.get("/")

    assert respuesta.status_code == 200
    assert respuesta.get_json()[0]["nombre"] == "Servidor Debian 13"
