from flask import Flask
import os
import psycopg

app = Flask(__name__)


@app.get("/")
def index():
    try:
        with psycopg.connect(
            host=os.getenv("DB_HOST", "db"),
            port=os.getenv("DB_PORT", "5432"),
            dbname=os.getenv("POSTGRES_DB", "homework8"),
            user=os.getenv("POSTGRES_USER", "homework8"),
            password=os.getenv("POSTGRES_PASSWORD", "homework8pass"),
            connect_timeout=3,
        ) as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT current_database(), current_user")
                database, user = cursor.fetchone()
        return {"application": "Flask db_client", "connection": "ok", "database": database, "user": user}
    except psycopg.OperationalError as error:
        return {"application": "Flask db_client", "connection": "failed", "error": str(error)}, 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=6701)
