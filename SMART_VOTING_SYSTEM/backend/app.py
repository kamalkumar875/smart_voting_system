from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.routes.admin import admin_router
from backend.routes.booth import booth_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(admin_router, prefix="/admin")
app.include_router(booth_router, prefix="/booth")

@app.get("/")
def root():
    return {"status": "ok"}


