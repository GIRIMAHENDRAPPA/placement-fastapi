from fastapi import FastAPI
from customer_endpoints import customer_router

app = FastAPI()

app.include_router(customer_router)