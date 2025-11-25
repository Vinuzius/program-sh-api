from sqlmodel import Field, SQLModel

class LocalCreate(SQLModel):
    nome: str = Field(max_length=255)
    endereco: str

class LocalPublic(SQLModel):
    id: int
    nome: str = Field(max_length=255)
    endereco: str