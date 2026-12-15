from app.database.db import fetch_one, fetch_all
from app.schemas.task import CrearTarea, ActualizarTarea


# Crear una tarea
def create_task(task: CrearTarea):
    query = """
        INSERT INTO tasks (titulo, descripcion, completado)
        VALUES (%s, %s, %s)
        RETURNING *;
    """

    params = (
        task.titulo,
        task.descripcion,
        task.completado
    )

    return fetch_one(query, params)


# Obtener todas las tareas
def get_all_tasks():
    return fetch_all("SELECT * FROM tasks ORDER BY id ASC")


# Obtener una tarea por ID
def get_task_by_id(task_id: int):
    return fetch_one("SELECT * FROM tasks WHERE id = %s", (task_id,))


# Actualizar una tarea
def update_task(task_id: int, task: ActualizarTarea):
    query = """
            UPDATE tasks
            SET titulo      = %s,
                descripcion = %s,
                completado  = %s
            WHERE id = %s RETURNING *; \
            """

    params = (
        task.titulo,
        task.descripcion,
        task.completado,
        task_id
    )

    return fetch_one(query, params)


# Eliminar una tarea
def delete_task(task_id: int):
    return fetch_one("DELETE FROM tasks WHERE id = %s RETURNING id", (task_id,))