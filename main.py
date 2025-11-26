from fastapi import FastAPI
from routers.routers_notes import router

app = FastAPI(title="School Management")

app.include_router(router)

@app.get("/")
def root():
    return {"message": "School Management API Running"}