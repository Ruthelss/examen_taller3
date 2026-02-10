from models.clientes import Cliente
from schemas.clientes import ClienteSchema

db_clientes = []  # Lista en memoria para Clientes

def crear_cliente(datos: ClienteSchema):
    nuevo = Cliente(datos.id_cliente, datos.nombre, datos.email, datos.telefono)
    db_clientes.append(nuevo)
    return nuevo

def obtener_clientes():
    return db_clientes