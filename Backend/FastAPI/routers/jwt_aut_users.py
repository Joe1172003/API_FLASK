import jwt
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pwdlib import PasswordHash
from datetime import datetime, timedelta, timezone

ALGORTIMO = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 1
SECRET_KEY = "123"

router = APIRouter()
outh2 = OAuth2PasswordBearer(tokenUrl="login" )

password_hash = PasswordHash.recommended()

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
        "password": "$argon2id$v=19$m=65536,t=3,p=4$dwd3bIEkzES63AjApqOrHA$bXXPuVhXkhujX2GGtkxdhyZDSzd2U2nERarXUuNwwm8",
        "full_name": "sergio rodas",
        "disabled": False,
        "age": 23
    },
    "sergicode2": {
        "username": "sergicode2",
        "email": "sergicode2@gmail.com",
        "password": "$argon2id$v=19$m=65536,t=3,p=4$89SjQ/W1tLOBpnHb043mxw$9uwXO3scjuGuw/Np40cedXOn4qAD6auZOdYGHCrvOHE",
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

async def auth_user(token: str =  Depends(outh2)):
    
    exception = HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales invalidas de autenticacion",
            headers={"WWW-Authenticate": "Bearer"})

    try:
        username = jwt.decode(token, SECRET_KEY, algorithms=[ALGORTIMO]).get("sub")
        if username is None:
            raise exception

        return search_user(username)
        
    except jwt.PyJWTError:
        raise exception
    
async def current_user(user: User = Depends(auth_user)):
    if user.disabled:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario inactivo",
            headers={"WWW-Authenticate": "Bearer"})
    return user


@router.post("/login")
async def login(form: OAuth2PasswordRequestForm = Depends()):
    user_db = users_db.get(form.username)
    if not user_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    user = search_user_db(form.username)
    
    if not password_hash.verify(form.password, user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    acces_token = {"sub": user.username, "exp": expire}

    return {"access_token": jwt.encode(acces_token, SECRET_KEY, algorithm=ALGORTIMO), "token_type": "bearer"}


@router.get("/users/me")
async def user_me(user: User = Depends(current_user)):
    return user