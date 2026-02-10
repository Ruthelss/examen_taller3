from fastapi import APIRouter
from schemas.clientes import ClienteSchema
from services import clientes as cliente_service

router = APIRouter()

@router.post("/clientes/", tags=["Clientes"])
def crear(cliente: ClienteSchema):
    return cliente_service.crear_cliente(cliente)

@router.get("/clientes/", tags=["Clientes"])
def listar():
    return cliente_service.obtener_clientes()