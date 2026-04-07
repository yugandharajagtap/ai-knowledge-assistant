from fastapi import FastAPI
from app.api.routes import upload, query, health

app = FastAPI()
app.openapi_achema = None

app.include_router(upload.router)
app.include_router(query.router)
app.include_router(health.router)