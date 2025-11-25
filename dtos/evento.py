from datetime import datetime
from decimal import Decimal
from typing import Optional
from sqlmodel import Field, SQLModel
from enum import StrEnum
from sqlalchemy import Enum as sa_Enum

class StatusEvento(StrEnum):
    ongoing =  'em-andamento'
    archived = 'arquivado'
    receive = 'receber'

class EventoMaterialInput(SQLModel):
    id: int
    quantidade: int

class EventoCreate(SQLModel):
    nome: str = Field(max_length=255, unique=True)
    dataInicio: datetime
    dataFim : Optional[datetime]
    valorBruto: Decimal = Field(default= 0, max_digits=10, decimal_places=2)
    sinal: Optional[Decimal] = Field(default= 0, max_digits=10, decimal_places=2)
    status: StatusEvento = Field(
        sa_column=sa_Enum(StatusEvento, name="status_evento", create_type=False)
    )
    local_id: int = Field(foreign_key="locais.id")
    material: list[EventoMaterialInput]

class EventoPublic(SQLModel):
    id: int
    nome: str = Field(max_length=255, unique=True)
    dataInicio: datetime
    dataFim : Optional[datetime]
    valorBruto: Decimal = Field(default= 0, max_digits=10, decimal_places=2)
    sinal: Optional[Decimal] = Field(default= 0, max_digits=10, decimal_places=2)
    status: StatusEvento = Field(
        sa_column=sa_Enum(StatusEvento, name="status_evento", create_type=False)
    )
    local_id: int = Field(foreign_key="locais.id")