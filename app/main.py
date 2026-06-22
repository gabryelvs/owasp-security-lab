from fastapi import FastAPI


def create_app() -> FastAPI:
    app = FastAPI(title="OWASP Security Lab", docs_url="/docs")

    @app.get("/health")
    def health() -> dict:
        return {"status": "ok"}

    # Vulnerability routers are mounted here as they are implemented.
    return app


app = create_app()
