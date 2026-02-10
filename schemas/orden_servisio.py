from pydantic import BaseModel

class OrdenSchema(BaseModel):
    id_orden: int
    id_veiculo: int
    falla: str