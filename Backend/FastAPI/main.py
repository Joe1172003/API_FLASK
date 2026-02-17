from fastapi import FastAPI
from routers import users, products, basic_auth_user, jwt_aut_users

app = FastAPI()

#routers
app.include_router(users.router)
app.include_router(products.router)
app.include_router(basic_auth_user.router)
app.include_router(jwt_aut_users.router)

@app.get("/")
async def root():
    return {"message": "root"}



