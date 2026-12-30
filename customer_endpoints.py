from pydantic import BaseModel
from fastapi import APIRouter

router = APIRouter

# Creating a separate customer router
customer_router = APIRouter(
    prefix="/customers",
    tags=["Customer Management"]
)


# First customer API
@customer_router.get("/")
async def display_customers():
    return {
        "message": "Customer details fetched successfully",
        "customers": [
            {
                "id": 101,
                "name": "Rahul",
                "city": "Jalandhar"
            },
            {
                "id": 102,
                "name": "Arun",
                "city": "Delhi"
            }
        ]
    }

# Get customer by ID

@customer_router.get("/{customer_id}")
async def get_customer(customer_id: int):

    return {
        "message": "Customer fetched successfully",
        "customer_id": customer_id
    }
    
    
# get customers by city

@customer_router.get("/search/")
async def search_customers(city: str):
    
    return {
        "message": "Customer search successful",
        "city": city
    } 
    
@customer_router.get("/age/")
async def search_customers_by_age(age: int):
    
    return {
        "message": "Customer search successful",
        "age": age
    } 
    
    
# customer request model

class Customer(BaseModel):
    id:int
    name:str
    city:str
    age:int
    
    
# Create a new customer

@customer_router.post("/")
async def create_customer(customer: Customer):

    return {
        "message": "Customer created successfully",
        "customer": customer
    }