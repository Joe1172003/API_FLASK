from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

router = APIRouter()
outh2 = OAuth2PasswordBearer(tokenUrl="login" )

# Entidad User
class User(BaseModel):
    username: str
    email: str
    full_name: str
    disabled: bool 
    age: int

class UserDB(User):
    password: str

users_db  = {
    "sergicode": {
        "username": "sergicode",
        "email": "sergicode@gmail.com",
        "password": "123",
        "full_name": "sergio rodas",
        "disabled": False,
        "age": 23
    },
    "sergicode2": {
        "username": "sergicode2",
        "email": "sergicode2@gmail.com",
        "password": "abc",
        "full_name": "sergio rodas",
        "disabled": True,
        "age": 23
    }
}

def search_user_db(username: str):
    if username in users_db:
        return UserDB(**users_db[username])
    return None

def search_user(username: str):
    if username in users_db:
        return User(**users_db[username])
    return None

async def current_user(token: str = Depends(outh2)):
    user = search_user(token)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales invalidas de autenticacion",
            headers={"WWW-Authenticate": "Bearer"})
    
    if user.disabled:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario inactivo",
            headers={"WWW-Authenticate": "Bearer"})
    return user

@router.post("/login/basic")
async def login(form: OAuth2PasswordRequestForm = Depends()):
    user_db = users_db.get(form.username)
    if not user_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    user = search_user_db(form.username)
    if user.password != form.password:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    
    return {"access_token": user.username, "token_type": "bearer"}

@router.get("/users/me")
async def user_me(user: User = Depends(current_user)):
    return user