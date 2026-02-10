from pydantic import BaseModel

class VehiculoSchema(BaseModel):
    id_vehiculos: int
    marca: str
    modelo: str
    cliente_id: int