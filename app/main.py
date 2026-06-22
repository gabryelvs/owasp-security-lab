from fastapi import FastAPI


def create_app() -> FastAPI:
    app = FastAPI(title="OWASP Security Lab", docs_url="/docs")

    @app.get("/health")
    def health() -> dict:
        return {"status": "ok"}

    from app.vulns.a01_access_control import secure as a01_secure
    from app.vulns.a01_access_control import vulnerable as a01_vulnerable

    app.include_router(a01_vulnerable.router, prefix="/vulnerable", tags=["vulnerable"])
    app.include_router(a01_secure.router, prefix="/secure", tags=["secure"])

    from app.vulns.a03_injection import secure as a03_secure
    from app.vulns.a03_injection import vulnerable as a03_vulnerable

    app.include_router(a03_vulnerable.router, prefix="/vulnerable", tags=["vulnerable"])
    app.include_router(a03_secure.router, prefix="/secure", tags=["secure"])

    from app.vulns.a02_crypto import secure as a02_secure
    from app.vulns.a02_crypto import vulnerable as a02_vulnerable

    app.include_router(a02_vulnerable.router, prefix="/vulnerable", tags=["vulnerable"])
    app.include_router(a02_secure.router, prefix="/secure", tags=["secure"])

    from app.vulns.a05_misconfig import secure as a05_secure
    from app.vulns.a05_misconfig import vulnerable as a05_vulnerable

    app.include_router(a05_vulnerable.router, prefix="/vulnerable", tags=["vulnerable"])
    app.include_router(a05_secure.router, prefix="/secure", tags=["secure"])

    from app.vulns.a07_auth import secure as a07_secure
    from app.vulns.a07_auth import vulnerable as a07_vulnerable

    app.include_router(a07_vulnerable.router, prefix="/vulnerable", tags=["vulnerable"])
    app.include_router(a07_secure.router, prefix="/secure", tags=["secure"])

    from app.vulns.a10_ssrf import secure as a10_secure
    from app.vulns.a10_ssrf import vulnerable as a10_vulnerable

    app.include_router(a10_vulnerable.router, prefix="/vulnerable", tags=["vulnerable"])
    app.include_router(a10_secure.router, prefix="/secure", tags=["secure"])

    # Vulnerability routers are mounted here as they are implemented.
    return app


app = create_app()
