from fastapi import FastAPI
from app.api.api_router import api_router

app = FastAPI(title="EHES_QUICKTARGET")

app.include_router(api_router)

@app.get("/")
def root():
    return {"message": "HES API running"}