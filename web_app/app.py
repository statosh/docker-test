from flask import Flask, jsonify
import os
import time
import psycopg

app = Flask(__name__)


def connect():
    return psycopg.connect(
        host=os.getenv("DB_HOST", "db"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("POSTGRES_DB", "homework8"),
        user=os.getenv("POSTGRES_USER", "homework8"),
        password=os.getenv("POSTGRES_PASSWORD", "homework8pass"),
        connect_timeout=3,
    )


def read_message():
    for _ in range(20):
        try:
            with connect() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY, text TEXT NOT NULL)")
                    cursor.execute("INSERT INTO messages (id, text) VALUES (1, %s) ON CONFLICT (id) DO NOTHING", ("Привет из PostgreSQL!",))
                    cursor.execute("SELECT text FROM messages WHERE id = 1")
                    result = cursor.fetchone()
                    return result[0]
        except psycopg.OperationalError:
            time.sleep(1)
    raise RuntimeError("Не удалось подключиться к PostgreSQL")


@app.get("/")
def index():
    return jsonify(application="Flask web_app", database_message=read_message())


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=6700)
