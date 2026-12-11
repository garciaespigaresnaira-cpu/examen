from flask import Flask, jsonify, render_template, request
import psycopg
import os

app = Flask(__name__)


def conectar_bd():
    return psycopg.connect(
        host=os.getenv("POSTGRES_HOST", "db"),
        dbname=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        connect_timeout=3
    )


def quiere_html():
    return (
        request.accept_mimetypes["text/html"]
        > request.accept_mimetypes["application/json"]
    )


@app.route("/")
def inicio():
    with conectar_bd() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(
                "SELECT id, nombre, tipo, estado FROM equipos ORDER BY id"
            )
            equipos = cursor.fetchall()

    datos = [
        {
            "id": equipo[0],
            "nombre": equipo[1],
            "tipo": equipo[2],
            "estado": equipo[3]
        }
        for equipo in equipos
    ]

    if quiere_html():
        return render_template("index.html", equipos=datos)

    return jsonify(datos)


@app.route("/health")
def health():
    try:
        with conectar_bd() as conexion:
            with conexion.cursor() as cursor:
                cursor.execute("SELECT 1")

        if quiere_html():
            return render_template("health.html", correcto=True), 200

        return jsonify({"status": "ok"}), 200

    except psycopg.Error:
        if quiere_html():
            return render_template("health.html", correcto=False), 503

        return jsonify({"status": "error"}), 503


@app.route("/panel")
def panel():
    return inicio()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)

print(variable_inexistente)
