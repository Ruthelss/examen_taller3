from fastapi import FastAPI
# CORRECCIÓN: Usamos 'orden_servisio' en lugar de 'ordenes'
from routers import clientes, veiculos, orden_servisio 

app = FastAPI()

app.include_router(clientes.router)
app.include_router(veiculos.router)
# CORRECCIÓN: Aquí también cambiamos a orden_servisio
app.include_router(orden_servisio.router)

@app.get("/")
def home():
    return {"mensaje": "API Modular Funcionando Correctamente"}