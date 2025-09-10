from flask import Flask


def create_app() -> Flask:
    app = Flask(__name__)
    # Configuration minimale; surchargée via variables d'environnement ou config.py
    app.config.from_mapping(
        ENV="development",
        DEBUG=True,
        SECRET_KEY="dev",
    )

    @app.get("/health")
    def healthcheck():
        return {"status": "ok"}

    return app

