# Creación de los endpoints
from fastapi import APIRouter
from app.database.db import fetch_all, fetch_one
from app.schemas.task import RespuestaTareas

router = APIRouter()

# Creación del GET para listar tareas
@router.get("/tasks", response_model=list[RespuestaTareas], tags=["Listado de Tareas"])
def get_all_tasks():
    return fetch_all("SELECT * FROM tasks ORDER BY id ASC")


# Creación del POST para establecer una nueva tarea
@router.post("/tasks", response_model=RespuestaTareas, tags=["Creación de Tareas"])
def create_task(titulo: str, descripcion: str, completado: bool):
    query = """
            INSERT INTO tasks (titulo, descripcion, completado)
            VALUES (%s, %s, %s)
            RETURNING *; \
            """
    values = (titulo, descripcion, completado)
    return fetch_one(query, values)


# Creación del PUT para actualizar una nueva tarea
@router.put("/tasks/{id}", response_model=RespuestaTareas, tags=["Actualización de Tareas"])
def update_task(id: int, titulo: str, descripcion: str, completado: bool):
    query = """
            UPDATE tasks
            SET titulo = %s, descripcion = %s, completado = %s
            WHERE id = %s
            RETURNING *; \
            """
    values = (titulo, descripcion, completado, id)
    return fetch_one(query, values)


# Creación del DELETE para borrar una tarea
@router.delete("/tasks/{id}", response_model=RespuestaTareas, tags=["Eliminación de Tareas"])
def delete_task(id: int):
    query = """
            DELETE FROM tasks
            WHERE id = %s
            RETURNING *; \
            """
    values = (id,)
    return fetch_one(query, values)