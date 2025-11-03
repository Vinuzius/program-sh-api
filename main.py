from typing import Union
from fastapi import Depends, FastAPI
from sqlmodel import Session, select, col
from database import create_db_and_tables, engine
from models import Locais, Materiais


## testes
# def create_material():
#     m1 = Materiais(nome="Caixa de Som Amplificada Amvox",stock_quantity=3)
#     with Session(engine) as s:
#         s.add(m1)
#         s.commit()

# def select_material():
#     with Session(engine) as s:
#         m = s.exec(select(Materiais).where(col(Materiais.using_quantity) > 1))
#         for material in m:
#             print(material)
    
# def main():
#     create_db_and_tables()
#     #create_material()
#     select_material()

# if __name__ == "__main__":
#     main()



app = FastAPI()

def get_session():
    with Session(engine) as session:
        yield session
        pass

@app.get("/materiais")
def get_materiais(session: Session = Depends(get_session)):
    materiais = session.exec(select(Materiais)).all()
    return materiais

@app.post("/materiais")
def create_material(nome: str, ):
    newMaterial = Materiais(nome="Caixa de Som Amplificada Amvox",stock_quantity=3)
    with Session(engine) as s:
        s.add(newMaterial)
        s.commit()

@app.get("/locais")
def get_locais(session: Session = Depends(get_session)):
    locais = session.exec(select(Locais)).all()
    return locais
