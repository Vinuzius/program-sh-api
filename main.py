from typing import Union

from fastapi import FastAPI
from sqlmodel import Session, select, col
from database import create_db_and_tables, engine
from models import Materiais


## testes
def create_material():
    m1 = Materiais(nome="Caixa de Som Amplificada Amvox",stock_quantity=3)
    with Session(engine) as s:
        s.add(m1)
        s.commit()

def select_material():
    with Session(engine) as s:
        m = s.exec(select(Materiais).where(col(Materiais.using_quantity) > 2))
        for material in m:
            print(material)
    
def main():
    create_db_and_tables()
    #create_material()
    select_material()

if __name__ == "__main__":
    main()



app = FastAPI()

@app.get("/")
async def read_root():
    return {"Hello": "World"}
