import os
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    secret_path = os.getenv("APP_SECRET_FILE", "/mnt/secrets/app-secret")
    try:
        with open(secret_path, "r") as f:
            secret_val = f.read().strip()
    except Exception:
        secret_val = None

    return {"msg": "i am alive", "secret_present": secret_val is not None}

@app.get("/health")
def health():
    return {"status": "ok"}

