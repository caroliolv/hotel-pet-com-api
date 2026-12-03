from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from database import Base


class Tutor(Base):
    __tablename__ = "tutores"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nome = Column(String(150), nullable=False)
    telefone = Column(String(30), nullable=False)
    cpf = Column(String(20), nullable=True)
    email = Column(String(150), nullable=True)
    nascimento = Column(String(20), nullable=True)
    rua = Column(String(150), nullable=True)
    numero = Column(String(20), nullable=True)
    bairro = Column(String(100), nullable=True)
    cidade = Column(String(100), nullable=True)
    estado = Column(String(2), nullable=True)
    cep = Column(String(15), nullable=True)

    pets = relationship("Pet", back_populates="tutor")


class Pet(Base):
    __tablename__ = "pets"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    especie = Column(String(50), nullable=False)
    tutorId = Column(Integer, ForeignKey("tutores.id"), nullable=True)

    tutor = relationship("Tutor", back_populates="pets")
