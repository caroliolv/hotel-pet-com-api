from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models import Pet, Tutor
from schemas import PetSchema, PetCreate, PetUpdate

router = APIRouter(tags=["Pets"])


def verificar_tutor(tutor_id: int | None, db: Session):
    if tutor_id is not None:
        tutor = db.query(Tutor).filter(Tutor.id == tutor_id).first()
        if tutor is None:
            raise HTTPException(status_code=404, detail="Tutor informado não encontrado")


@router.get("/pets", response_model=list[PetSchema])
def listar_pets(db: Session = Depends(get_db)):
    """Lista todos os pets."""
    return db.query(Pet).order_by(Pet.id).all()


@router.get("/pets/{id}", response_model=PetSchema)
def consultar_pet(id: int, db: Session = Depends(get_db)):
    """Consulta um pet pelo ID."""
    pet = db.query(Pet).filter(Pet.id == id).first()
    if pet is None:
        raise HTTPException(status_code=404, detail="Pet não encontrado")
    return pet


@router.post("/pets", response_model=PetSchema, status_code=status.HTTP_201_CREATED)
def criar_pet(dados: PetCreate, db: Session = Depends(get_db)):
    """Cadastra um pet."""
    verificar_tutor(dados.tutorId, db)
    pet = Pet(**dados.model_dump())
    db.add(pet)
    db.commit()
    db.refresh(pet)
    return pet


@router.patch("/pets/{id}", response_model=PetSchema)
def atualizar_pet(id: int, dados: PetUpdate, db: Session = Depends(get_db)):
    """Atualiza somente os campos enviados."""
    pet = db.query(Pet).filter(Pet.id == id).first()
    if pet is None:
        raise HTTPException(status_code=404, detail="Pet não encontrado")

    alteracoes = dados.model_dump(exclude_unset=True)
    if "tutorId" in alteracoes:
        verificar_tutor(alteracoes["tutorId"], db)

    for campo, valor in alteracoes.items():
        setattr(pet, campo, valor)

    db.commit()
    db.refresh(pet)
    return pet


@router.delete("/pets/{id}")
def excluir_pet(id: int, db: Session = Depends(get_db)):
    """Exclui um pet."""
    pet = db.query(Pet).filter(Pet.id == id).first()
    if pet is None:
        raise HTTPException(status_code=404, detail="Pet não encontrado")

    db.delete(pet)
    db.commit()
    return {"mensagem": "Pet excluído com sucesso"}
