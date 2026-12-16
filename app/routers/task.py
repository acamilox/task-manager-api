from fastapi import APIRouter
from app.database.db import fetch_all, fetch_one

# Creación de los endpoints
# Agrupar los endpoints en una sola categoría llamada Tareas
router = APIRouter(
    prefix="/tasks",
    tags=["Tareas"]
)

@router.get("/", summary="Listar tareas", description="Obtiene el listado de todas las tareas")
def get_all_tasks():
    return fetch_all("SELECT * FROM tasks ORDER BY id ASC")


@router.get("/{id}", summary="Listar tarea por id", description="Obtiene una tarea específica por su ID")
def get_task_by_id(id: int):
    query = """
            SELECT * FROM tasks
            WHERE id = %s
            """
    values = (id,)
    return fetch_one(query, values)


@router.post("/", summary="Crear una tarea nueva")
def create_task(titulo: str, descripcion: str, completado: bool):
    query = """
            INSERT INTO tasks (titulo, descripcion, completado)
            VALUES (%s, %s, %s)
            RETURNING *; \
            """
    values = (titulo, descripcion, completado)
    return fetch_one(query, values)


@router.put("/{id}", summary="Actualizar una tarea por id")
def update_task(id: int, titulo: str, descripcion: str, completado: bool):
    query = """
            UPDATE tasks
            SET titulo = %s, descripcion = %s, completado = %s
            WHERE id = %s
            RETURNING *; \
            """
    values = (titulo, descripcion, completado, id)
    return fetch_one(query, values)

@router.delete("/{id}", summary="Eliminar una tarea por id")
def delete_task(id: int):
    query = """
            DELETE FROM tasks
            WHERE id = %s
            RETURNING *; \
            """
    values = (id,)
    return fetch_one(query, values)
