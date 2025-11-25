from datetime import datetime
from decimal import Decimal
from typing import Optional
from sqlmodel import Field, Relationship, SQLModel
from enum import StrEnum
from sqlalchemy import Enum as sa_Enum

class StatusEvento(StrEnum):
    ongoing =  'em-andamento'
    archived = 'arquivado'
    receive = 'receber'


class Users(SQLModel, table= True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(max_length=100, unique=True)
    hashed_password: str = Field(max_length=255)

class Locais(SQLModel, table= True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nome: str = Field(max_length=255, unique=True)
    endereco: str

    eventoLocal: list["Eventos"] = Relationship(back_populates="local")

class Materiais(SQLModel, table= True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nome: str = Field(max_length=255, unique=True)
    stock_quantity: Optional[int] = Field(default= 0)
    using_quantity: Optional[int] = Field(default= 0)
    repair_quantity: Optional[int] = Field(default= 0)
      
    eventoMaterial: list["Evento_Materiais"] = Relationship(back_populates="material")

class Eventos(SQLModel, table= True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nome: str = Field(max_length=255, unique=True)
    dataInicio: datetime
    dataFim : Optional[datetime]
    valorBruto: Decimal = Field(default= 0, max_digits=10, decimal_places=2)
    sinal: Optional[Decimal] = Field(default= 0, max_digits=10, decimal_places=2)
    status: StatusEvento = Field(
        sa_column=sa_Enum(StatusEvento, name="status_evento", create_type=False)
    )
    local_id: int = Field(foreign_key="locais.id")

    local: "Locais" = Relationship(back_populates="eventoLocal")    
    eventoMaterial: list["Evento_Materiais"] = Relationship(back_populates="evento")

class Evento_Materiais(SQLModel, table= True):
    id_evento: Optional[int] = Field(default=None, foreign_key="eventos.id" , primary_key=True)
    id_material: Optional[int] = Field(default=None, foreign_key="materiais.id", primary_key=True)
    quantidade: Optional[int] = Field(default= 0)

    evento: "Eventos" = Relationship(back_populates="eventoMaterial")
    material: "Materiais" = Relationship(back_populates="eventoMaterial")





