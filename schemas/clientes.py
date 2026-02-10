from pydantic import BaseModel

class ClienteSchema(BaseModel):
    id_cliente: int
    nombre: str
    email: str
    telefono: str