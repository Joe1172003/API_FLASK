from fastapi import  APIRouter, HTTPException
from pydantic import BaseModel


router = APIRouter(prefix="/users", tags=["users"])

# Entidad User
class User(BaseModel):
    id: int
    name: str
    age: int

users_db = [User(id=1, name="John", age=30), 
            User(id=2, name="Jane", age=25),
            User(id=3, name="Bob", age=35)]

@router.get("/")
async def users():
    return users_db

# Parametros de ruta
@router.get("/{id}")
async def user(id: int):
    return search_user(id)

# Parametros de query
@router.get("/", status_code=200)
async def user(id: int):
    return search_user(id)



@router.post("/add",response_model=User, status_code=201)
async def add_user(user: User):
    if type(search_user(user.id)) == User:
        raise HTTPException(status_code=404, detail="User already exists")
    users_db.append(user)
    return user

@router.put("/update")
async def update_user(user: User):
    for index, saved_user in enumerate(users_db):
        if saved_user.id == user.id:
            users_db[index] = user
            return user
    return {"error": "User not found"}

@router.delete("/{id}")
async def delete_user(id: int):
    for index, saved_user in enumerate(users_db):
        if saved_user.id == id:
            del users_db[index]
            return {"message": f"User {id} deleted"}
    return {"error": "User not found"}

def search_user(id: int):
    user = filter(lambda user: user.id == id, users_db)
    try:
        return list(user)[0]
    except:
        return {"error": "User not found"}