from typing import Union
from fastapi import Depends, FastAPI
from sqlmodel import Session, select
from database import  engine
from models import Locais, Materiais, Eventos
from dtos import LocalCreate, LocalPublic, EventoPublic

app = FastAPI()

def get_session():
    with Session(engine) as session:
        yield session
        pass

@app.get("/materiais")
def get_materiais(session: Session = Depends(get_session)):
    materiais = session.exec(select(Materiais)).all()
    return materiais

@app.post("/materiais", response_model= Materiais) # response vai falar o que deve retornar
def create_material(material: Materiais, Session: Session = Depends(get_session)):
    Session.add(material)
    Session.commit()
    Session.refresh(material)
    return material


@app.get("/locais")
def get_locais(session: Session = Depends(get_session)):
    locais = session.exec(select(Locais)).all()
    return locais

@app.post("/locais", response_model= LocalPublic)
def create_local(local: LocalCreate, session: Session = Depends(get_session)):
    loc = Locais.model_validate(local)
    session.add(loc)
    session.commit()
    session.refresh(loc)
    return loc


@app.get("/eventos", response_model= list[EventoPublic])
def get_evento(session: Session = Depends(get_session)):
    eventos = session.exec(select(Eventos)).all()
    return eventos
