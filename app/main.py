from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import engine, Base, get_db
from app import models
from app.schemas import UserCreate

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def root():
    return {"message": "FastAPI PostgreSQL connected"}

@app.post("/users")
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    new_user = models.User(name=user.name, email=user.email)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.get("/users")
def get_users(db: Session = Depends(get_db)):
    return db.query(models.User).all()

@app.get("/users/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.put("/users/{user_id}")
def update_user(user_id: int, updated_user: UserCreate, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.name = updated_user.name
    user.email = updated_user.email
    db.commit()
    db.refresh(user)
    return user
async def common_parameters(q: str | None = None, skip: int = 0, limit: int = 10):
    return {"q": q, "skip": skip, "limit": limit}

@app.get("/users-list")
def read_users(commons: dict = Depends(common_parameters), db: Session = Depends(get_db)):
    users = db.query(models.User).offset(commons["skip"]).limit(commons["limit"]).all()
    return {
        "q": commons["q"],
        "skip": commons["skip"],
        "limit": commons["limit"],
        "users": [{"id": u.id, "name": u.name, "email": u.email} for u in users]
    }
    
class CommonParams:
    def __init__(self, q: str | None = None, skip: int = 0, limit: int = 10):
        self.q = q
        self.skip = skip
        self.limit = limit

@app.get("/users-class")
def read_users_class(commons: CommonParams = Depends(CommonParams), db: Session = Depends(get_db)):
    users = db.query(models.User).offset(commons.skip).limit(commons.limit).all()
    return {
        "q": commons.q,
        "skip": commons.skip,
        "limit": commons.limit,
        "users": [{"id": u.id, "name": u.name, "email": u.email} for u in users]
    }
    
async def pagination_params(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}

async def search_params(q: str | None = None, pagination: dict = Depends(pagination_params)):
    return {"q": q, "skip": pagination["skip"], "limit": pagination["limit"]}

@app.get("/users-sub")
def read_users_sub(commons: dict = Depends(search_params), db: Session = Depends(get_db)):
    users = db.query(models.User).offset(commons["skip"]).limit(commons["limit"]).all()
    return {
        "q": commons["q"],
        "skip": commons["skip"],
        "limit": commons["limit"],
        "users": [{"id": u.id, "name": u.name, "email": u.email} for u in users]
    }
    
async def log_dependency():
    print("START: Request started")
    yield
    print("END: Request finished")

@app.get("/users-yield", dependencies=[Depends(log_dependency)])
def read_users_yield(db: Session = Depends(get_db)):
    users = db.query(models.User).all()
    return [{"id": u.id, "name": u.name, "email": u.email} for u in users]
