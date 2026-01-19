from app.routes.order_routes import router
from fastapi import FastAPI

app = FastAPI()
app.include_router(router)