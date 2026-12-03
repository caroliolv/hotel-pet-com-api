from typing import Optional
from pydantic import BaseModel, ConfigDict


class TutorCreate(BaseModel):
    nome: str
    telefone: str
    cpf: Optional[str] = None
    email: Optional[str] = None
    nascimento: Optional[str] = None
    rua: Optional[str] = None
    numero: Optional[str] = None
    bairro: Optional[str] = None
    cidade: Optional[str] = None
    estado: Optional[str] = None
    cep: Optional[str] = None


class TutorUpdate(BaseModel):
    nome: Optional[str] = None
    telefone: Optional[str] = None
    cpf: Optional[str] = None
    email: Optional[str] = None
    nascimento: Optional[str] = None
    rua: Optional[str] = None
    numero: Optional[str] = None
    bairro: Optional[str] = None
    cidade: Optional[str] = None
    estado: Optional[str] = None
    cep: Optional[str] = None


class TutorSchema(TutorCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)


class PetCreate(BaseModel):
    nome: str
    especie: str
    tutorId: Optional[int] = None


class PetUpdate(BaseModel):
    nome: Optional[str] = None
    especie: Optional[str] = None
    tutorId: Optional[int] = None


class PetSchema(PetCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)
