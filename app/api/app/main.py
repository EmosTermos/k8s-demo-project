import time
import logging

from fastapi import FastAPI, Request, Response
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST

from .core.logging import setup_logging
from .routers.health import router as health_router
from .routers.items import router as items_router
from .metrics import REQUESTS, LATENCY

setup_logging()
log = logging.getLogger("api")

app = FastAPI(title="k8s-demo-api")

app.include_router(health_router)
app.include_router(items_router)


@app.middleware("http")
async def metrics_middleware(request: Request, call_next):
    start = time.perf_counter()
    response: Response = await call_next(request)
    duration = time.perf_counter() - start

    path = request.url.path
    method = request.method
    status = str(response.status_code)

    REQUESTS.labels(method=method, path=path, status=status).inc()
    LATENCY.labels(method=method, path=path).observe(duration)
    return response


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)


@app.get("/")
def root():
    return {"service": "api", "status": "running"}
