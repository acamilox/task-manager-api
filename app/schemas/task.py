from datetime import datetime
from pydantic import BaseModel, Field


# Creo el esquema de datos para las tareas
class TareaBase(BaseModel):
    titulo: str = Field(min_length=1, max_length=150)
    descripcion: str | None = None
    completado: bool = False


# Creo el esquema de datos para la creación de tareas
class CrearTarea(TareaBase): ...


# Creo el esquema de datos para la actualización de tareas
class ActualizarTarea(TareaBase):
    titulo: str = Field(min_length=1, max_length=150)
    descripcion: str | None = None
    completado: bool


# Creo el esquema de datos para la respuesta de las tareas
class RespuestaTareas(TareaBase):
    id: int
    fecha_creacion: datetime