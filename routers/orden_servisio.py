from fastapi import APIRouter
from schemas.orden_servisio import OrdenSchema
from services import orden_servisio as orden_service

router = APIRouter()

@router.post("/ordenes/", tags=["Ordenes"])
def crear(orden: OrdenSchema):
    return orden_service.crear_orden(orden)

@router.get("/ordenes/", tags=["Ordenes"])
def listar():
    return orden_service.obtener_ordenes()