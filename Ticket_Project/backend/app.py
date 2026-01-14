from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from routes import router

app = FastAPI(
    title="Swisscharge Ticketing API",
    description="Simple MVP API for managing customer support tickets",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api", tags=["tickets"])

@app.get("/test")
def test_endpoint():
    return {"status": "ok"}
