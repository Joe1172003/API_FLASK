from fastapi import FastAPI, HTTPException, Depends, Query
from sqlmodel import Field, Session, create_engine, SQLModel, select
from typing import Annotated, Optional
from datetime import datetime


app = FastAPI()

url_conection = "mysql+pymysql://root:root@localhost:3306/crud_user"
engine = create_engine(url_conection)

def get_session():
    with Session(engine) as session:
        yield session

session_dep = Annotated[Session, Depends(get_session)]

# -------- Modelos --------

# Modelo base con los campos comunes
class PersonaBase(SQLModel):
    nombre: str
    apellido: str
    email: str
    edad: int
    telefono: str | None = None
    direccion: str | None = None

# Modelo de tabla - mapea directamente a la tabla "persona" en MySQL
class Persona(PersonaBase, table=True):
    __tablename__ = "persona"
    id: int | None = Field(default=None, primary_key=True)
    created_at: datetime | None = None
    updated_at: datetime | None = None

# Modelo para respuestas publicas
class PersonaPublic(PersonaBase):
    id: int
    created_at: datetime | None = None
    updated_at: datetime | None = None

# Modelo para crear (no incluye id, created_at, updated_at)
class PersonaCreate(PersonaBase):
    pass

# Modelo para actualizar (todos los campos opcionales)
class PersonaUpdate(SQLModel):
    nombre: str | None = None
    apellido: str | None = None
    email: str | None = None
    edad: int | None = None
    telefono: str | None = None
    direccion: str | None = None

# -------- Endpoints --------

@app.get("/")
async def root():
    return {"message": "API CRUD Persona - MySQL"}

# Obtener todas las personas
@app.get("/personas", response_model=list[PersonaPublic])
async def get_personas(session: session_dep, offset: int = 0, limit: Annotated[int, Query(le=100)] = 100):
    personas = session.exec(select(Persona).offset(offset).limit(limit)).all()
    return personas

# Obtener persona por ID
@app.get("/personas/{id}", response_model=PersonaPublic)
async def get_persona(session: session_dep, id: int):
    persona = session.get(Persona, id)
    if not persona:
        raise HTTPException(status_code=404, detail="Persona no encontrada")
    return persona

# Crear persona
@app.post("/personas", response_model=PersonaPublic, status_code=201)
async def create_persona(persona: PersonaCreate, session: session_dep):
    persona_db = Persona.model_validate(persona)
    session.add(persona_db)
    session.commit()
    session.refresh(persona_db)
    return persona_db

# Actualizar persona (parcial)
@app.patch("/personas/{id}", response_model=PersonaPublic)
async def update_persona(session: session_dep, id: int, persona: PersonaUpdate):
    persona_db = session.get(Persona, id)
    if not persona_db:
        raise HTTPException(status_code=404, detail="Persona no encontrada")
    persona_data = persona.model_dump(exclude_unset=True)
    persona_db.sqlmodel_update(persona_data)
    session.add(persona_db)
    session.commit()
    session.refresh(persona_db)
    return persona_db

# Eliminar persona
@app.delete("/personas/{id}", response_model=PersonaPublic)
async def delete_persona(session: session_dep, id: int):
    persona = session.get(Persona, id)
    if not persona:
        raise HTTPException(status_code=404, detail="Persona no encontrada")
    session.delete(persona)
    session.commit()
    return persona