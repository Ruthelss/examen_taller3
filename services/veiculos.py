from models.veiculos import Veiculo
from schemas.veiculos import VehiculoSchema

db_vehiculos = [] # Lista en memoria para Vehículos

def crear_vehiculo(datos: VehiculoSchema):
    nuevo = Veiculo(datos.id_vehiculos, datos.marca, datos.modelo, datos.cliente_id)
    db_vehiculos.append(nuevo)
    return nuevo

def obtener_vehiculos():
    return db_vehiculos