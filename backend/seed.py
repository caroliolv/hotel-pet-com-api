
from database import SessionLocal, Base, engine
from models import Tutor, Pet

Base.metadata.create_all(bind=engine)

db = SessionLocal()

if db.query(Tutor).count() == 0:
    tutores = [
        Tutor(id=1, nome="Ana Oliveira", telefone="47999990001"),
        Tutor(id=2, nome="Maria Silva", telefone="47988887777"),
        Tutor(id=3, nome="João Santos", telefone="47977776666")
    ]

    db.add_all(tutores)
    db.commit()

if db.query(Pet).count() == 0:
    pets = [
        Pet(id=1, nome="Luna", especie="Gato", tutorId=1),
        Pet(id=2, nome="Thor", especie="Cachorro", tutorId=2),
        Pet(id=3, nome="Mel", especie="Cachorro", tutorId=1),
        Pet(id=4, nome="Nina", especie="Gato", tutorId=3)
    ]

    db.add_all(pets)
    db.commit()

db.close()
