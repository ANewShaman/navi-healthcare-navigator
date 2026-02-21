from fastapi import FastAPI
from app.routers.triage import router as triage_router

app = FastAPI()

# Register triage endpoint
app.include_router(triage_router)


@app.get("/")
def root():
    return {"message": "Navi backend running"}


@app.get("/health")
def health():
    return {"status": "ok"}