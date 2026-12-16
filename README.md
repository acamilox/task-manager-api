# Task Manager API

API REST para crear, listar, actualizar y eliminar tareas. Cada tarea tiene un título, una descripción y un estado de finalización. PostgreSQL asigna el identificador y registra la fecha de creación.

FastAPI expone las rutas y genera la documentación interactiva. La aplicación usa Pydantic para validar las respuestas y Psycopg2 para ejecutar consultas SQL parametrizadas.

## Probar la API en Vercel

La [API pública](https://task-manager-api-iota-jet.vercel.app/) se ejecuta en Vercel y guarda las tareas en PostgreSQL mediante Neon.

**[Abrir Swagger UI](https://task-manager-api-iota-jet.vercel.app/docs)** · [Consultar tareas](https://task-manager-api-iota-jet.vercel.app/tasks/) · [Ver esquema OpenAPI](https://task-manager-api-iota-jet.vercel.app/openapi.json)

Para probar la conexión sin modificar datos, abre Swagger UI, despliega `GET /tasks/` y selecciona **Try it out → Execute**. Una respuesta `200 OK` con una lista JSON confirma que la API pudo consultar PostgreSQL.

La demo comparte los datos entre visitantes. Usa solo datos de prueba y evita modificar o eliminar tareas ajenas.

## Ejecutar en local

Necesitas Git, Python 3.10 o posterior con `venv`, PostgreSQL en ejecución y un usuario con permisos para crear la base de datos y la tabla. Los comandos usan Bash.

### 1. Instalar las dependencias

```bash
git clone https://github.com/acamilox/task-manager-api.git
cd task-manager-api
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp -n .env.example .env
```

### 2. Configurar PostgreSQL

Para usar PostgreSQL local, deja `DATABASE_URL` sin definir tanto en la terminal como en `.env`. Si tiene un valor, [db.py](app/database/db.py) le da prioridad sobre estas cinco variables locales.

```dotenv
DB_HOST=localhost
DB_PORT=5432
DB_NAME=task_manager
DB_USER=tu_usuario
DB_PASSWORD=tu_contraseña
```

Mantén tus credenciales en `.env`. El repositorio incluye [una plantilla](.env.example) y excluye el archivo local mediante `.gitignore`.

Desde pgAdmin o `psql`, conéctate a la base de mantenimiento `postgres` y ejecuta esta sentencia una sola vez si la base aún no existe.

```sql
CREATE DATABASE task_manager;
```

**Cambia la conexión a `task_manager`** antes de crear la tabla. La aplicación espera que exista al atender la primera consulta de tareas.

```sql
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    titulo VARCHAR(150) NOT NULL,
    descripcion TEXT,
    completado BOOLEAN NOT NULL DEFAULT FALSE,
    fecha_creacion TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

### 3. Iniciar la API

Desde la raíz del proyecto, con el entorno virtual activo, ejecuta

```bash
python -m uvicorn app.main:app --reload
```

Abre [Swagger UI](http://127.0.0.1:8000/docs) para probar las operaciones o consulta el [esquema OpenAPI](http://127.0.0.1:8000/openapi.json). Una petición a `GET /tasks/` comprueba la conexión a PostgreSQL y devuelve `[]` si la tabla está vacía.

## Desplegar tu propia instancia en Vercel

1. Importa el repositorio en Vercel. Selecciona **FastAPI** y conserva la raíz del proyecto (`./`), donde está `requirements.txt`. El punto de entrada es [app/main.py](app/main.py).
2. En **Storage**, crea o vincula una base de datos PostgreSQL de Neon al proyecto.
3. En **Settings → Environment Variables**, comprueba que `DATABASE_URL` contiene la cadena de conexión de Neon para **Production**. Mantén su valor fuera del repositorio.
4. En el editor SQL de Neon, ejecuta únicamente el bloque `CREATE TABLE IF NOT EXISTS tasks` de [Configurar PostgreSQL](#2-configurar-postgresql). La base remota empieza sin los registros de tu equipo.
5. Vuelve a desplegar la aplicación para aplicar las variables de entorno. En tu dominio, abre `/docs` y prueba `GET /tasks/`.

## Operaciones

| Método | Ruta | Resultado |
| --- | --- | --- |
| GET | `/` | Mensaje de bienvenida |
| GET | `/info` | Nombre y versión de la API |
| GET | `/tasks/` | Lista de tareas ordenadas por ID |
| GET | `/tasks/{id}` | Tarea con el ID indicado |
| POST | `/tasks/` | Tarea creada con su ID y fecha |
| PUT | `/tasks/{id}` | Tarea actualizada |
| DELETE | `/tasks/{id}` | Tarea eliminada |

### Crear y consultar una tarea

En esta versión, POST y PUT requieren `titulo`, `descripcion` y `completado` como parámetros de consulta en la URL. Usa un título de 1 a 150 caracteres. Puedes enviar `descripcion=` si quieres dejarla vacía.

```bash
curl -X POST 'http://127.0.0.1:8000/tasks/?titulo=Preparar%20entrevista&descripcion=Repasar%20SQL&completado=false'
```

Ejemplo de respuesta

```json
{
  "titulo": "Preparar entrevista",
  "descripcion": "Repasar SQL",
  "completado": false,
  "id": 1,
  "fecha_creacion": "2026-12-16T15:30:00Z"
}
```

Para marcarla como completada, sustituye el `1` por el ID devuelto al crearla. Después consulta la lista para verificar el cambio.

```bash
curl -X PUT 'http://127.0.0.1:8000/tasks/1?titulo=Preparar%20entrevista&descripcion=Repasar%20SQL&completado=true'
curl 'http://127.0.0.1:8000/tasks/'
```

## Pruebas desde Swagger UI

Estas capturas muestran las pruebas locales de las operaciones de tareas.

<details>
<summary>Vista general y conexión</summary>

![Operaciones agrupadas en Swagger UI](https://github.com/user-attachments/assets/2b17c7b2-964b-498e-81b1-0b3c0a26bcab)

![Respuesta HTTP 200 de la API](https://github.com/user-attachments/assets/6fe41850-c7a9-42a1-b213-ec3ca817ecea)

</details>

<details>
<summary>Listar tareas</summary>

![Consulta de tareas](https://github.com/user-attachments/assets/e2d1031c-2acb-4298-a0f7-79129a3d5d70)

![Ejecución de la consulta](https://github.com/user-attachments/assets/89794fe5-99b2-4a8e-b6bd-6b0930541220)

![Lista de tareas devuelta](https://github.com/user-attachments/assets/4cd41b81-e933-4ea9-b0f6-e3fb3c46f796)

</details>

<details>
<summary>Crear una tarea y verificarla en PostgreSQL</summary>

![Parámetros de la tarea](https://github.com/user-attachments/assets/90ab0597-449b-459c-9a98-38511e39944f)

![Respuesta de creación](https://github.com/user-attachments/assets/905c36a9-3cbf-4428-a8f5-f3609c274096)

![Registro en PostgreSQL](https://github.com/user-attachments/assets/42977f5b-b71d-44c2-bad7-1538ba536957)

</details>

<details>
<summary>Consultar, actualizar y eliminar por ID</summary>

![Consulta individual de la tarea 7 en desarrollo](https://github.com/user-attachments/assets/0a605bee-a52b-46ff-91a6-865aa0d7f308)

![Actualización por ID](https://github.com/user-attachments/assets/1ad6633d-983e-46c6-a61f-ea9311946b6a)

![Eliminación por ID](https://github.com/user-attachments/assets/f3703434-7894-43cc-8ab2-abd690019e62)

</details>

## Organización del código

| Archivo | Responsabilidad |
| --- | --- |
| [app/main.py](app/main.py) | Inicializa FastAPI y registra el router. |
| [app/routers/task.py](app/routers/task.py) | Define las operaciones HTTP y ejecuta las consultas de tareas. |
| [app/database/db.py](app/database/db.py) | Gestiona la conexión, los cursores y las transacciones. |
| [app/schemas/task.py](app/schemas/task.py) | Define los modelos de datos de Pydantic. |
| [app/crud/task.py](app/crud/task.py) | Contiene funciones de acceso a tareas pendientes de integrar con el router. |
