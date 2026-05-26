from fastapi import FastAPI
from core.routers.student import router 

app = FastAPI(
    title = "omni-test",
    version='0.0.0'
)

app.include_router(router)