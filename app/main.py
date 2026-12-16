from fastapi import FastAPI
from app.routers.task import router

app = FastAPI(
    title="Task Manager API",
    version="1.0.0",
    openapi_tags=[
        {"name": "Información General de la API"},
        {"name": "Tareas"}
    ]
)
app.include_router(router)

@app.get("/", tags=["Información General de la API"], summary="Endpoint raíz", description="Devuelve un mensaje de bienvenida.")
def root():
    return {"message": "Bienvenidos a la API de Task Manager!"}


# Endpoint para obtener información sobre la API
@app.get("/info", tags=["Información General de la API"], summary="Información de la API", description="Devuelve información sobre la API de Task Manager.")
def get_api_info():
    return {"name": "Task Manager API", "version": "1.0.0"}
