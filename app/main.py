from fastapi import FastAPI
from app.routers.task import router

app = FastAPI()
app.include_router(router)

@app.get("/", tags=["Task Manager API"], summary="Endpoint raíz", description="Devuelve un mensaje de bienvenida.")
def root():
    return {"message": "Bienvenidos a la API de Task Manager!"}


# Endpoint para obtener información sobre la API
@app.get("/info", tags=["Task Manager API"], summary="Información de la API", description="Devuelve información sobre la API de Task Manager.")
def get_api_info():
    return {"name": "Task Manager API", "version": "1.0.0"}
