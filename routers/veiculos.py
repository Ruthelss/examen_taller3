from fastapi import APIRouter
from schemas.veiculos import VehiculoSchema
from services import veiculos as vehiculo_service

router = APIRouter()

@router.post("/vehiculos/", tags=["Vehiculos"])
def crear(vehiculo: VehiculoSchema):
    return vehiculo_service.crear_vehiculo(vehiculo)

@router.get("/vehiculos/", tags=["Vehiculos"])
def listar():
    return vehiculo_service.obtener_vehiculos()