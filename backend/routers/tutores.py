from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models import Tutor, Pet
from schemas import TutorSchema, TutorCreate, TutorUpdate

router = APIRouter(tags=["Tutores"])


@router.get("/tutores", response_model=list[TutorSchema])
def listar_tutores(db: Session = Depends(get_db)):
    """Lista todos os tutores."""
    return db.query(Tutor).order_by(Tutor.id).all()


@router.get("/tutores/{id}", response_model=TutorSchema)
def consultar_tutor(id: int, db: Session = Depends(get_db)):
    """Consulta um tutor pelo ID."""
    tutor = db.query(Tutor).filter(Tutor.id == id).first()
    if tutor is None:
        raise HTTPException(status_code=404, detail="Tutor não encontrado")
    return tutor


@router.post("/tutores", response_model=TutorSchema, status_code=status.HTTP_201_CREATED)
def criar_tutor(dados: TutorCreate, db: Session = Depends(get_db)):
    """Cadastra um tutor."""
    tutor = Tutor(**dados.model_dump())
    db.add(tutor)
    db.commit()
    db.refresh(tutor)
    return tutor


@router.patch("/tutores/{id}", response_model=TutorSchema)
def atualizar_tutor(id: int, dados: TutorUpdate, db: Session = Depends(get_db)):
    """Atualiza somente os campos enviados."""
    tutor = db.query(Tutor).filter(Tutor.id == id).first()
    if tutor is None:
        raise HTTPException(status_code=404, detail="Tutor não encontrado")

    for campo, valor in dados.model_dump(exclude_unset=True).items():
        setattr(tutor, campo, valor)

    db.commit()
    db.refresh(tutor)
    return tutor


@router.delete("/tutores/{id}")
def excluir_tutor(id: int, db: Session = Depends(get_db)):
    """Exclui um tutor somente quando ele não possui pets vinculados."""
    tutor = db.query(Tutor).filter(Tutor.id == id).first()
    if tutor is None:
        raise HTTPException(status_code=404, detail="Tutor não encontrado")

    possui_pets = db.query(Pet).filter(Pet.tutorId == id).first()
    if possui_pets:
        raise HTTPException(
            status_code=409,
            detail="Não é possível excluir este tutor: existem pets vinculados a ele."
        )

    db.delete(tutor)
    db.commit()
    return {"mensagem": "Tutor excluído com sucesso"}
