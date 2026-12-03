from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import Base, engine
import models
from routers import tutores, pets

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Hotel Pet",
    description="API para cadastro, consulta, atualização e exclusão de tutores e pets.",
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(tutores.router)
app.include_router(pets.router)


@app.get("/")
def inicio():
    return {"mensagem": "API Hotel Pet funcionando!"}
