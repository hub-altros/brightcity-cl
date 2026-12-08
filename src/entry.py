import os
from fastapi import FastAPI, Request

app = FastAPI(title="Яркий!Город — API")


@app.get("/")
async def root():
    return {
        "service": "Яркий!Город — API",
        "status": "ok",
        "docs": "API endpoints под /api/*",
    }


@app.get("/api/health/db")
async def health_db(request: Request):
    """Проверка, что биндинг D1 подключён и база отвечает."""
    db = request.scope["env"].DB
    result = await db.prepare("SELECT 1 AS ok").first()
    return {"db": "ok" if result else "empty", "result": result}


@app.get("/api/health/kv")
async def health_kv(request: Request):
    """Проверка биндинга KV для сессий."""
    kv = request.scope["env"].SESSIONS
    await kv.put("ping", "pong")
    value = await kv.get("ping")
    return {"kv": "ok" if value == "pong" else "fail"}


Default = asgi.entrypoint(app)
