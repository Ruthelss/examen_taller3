from models.orden_servisio import OrdenServicio
from schemas.orden_servisio import OrdenSchema

db_ordenes = [] 

def crear_orden(datos: OrdenSchema):
    nuevo = OrdenServicio(datos.id_orden, datos.id_veiculo, datos.falla)
    db_ordenes.append(nuevo)
    return nuevo

def obtener_ordenes():
    return db_ordenes