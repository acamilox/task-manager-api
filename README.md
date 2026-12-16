# task-manager-api - Administrador de Tareas

Bienvenidos a mi primer proyecto personal de backend, el cual consiste en una API REST para la gestión de tareas. Este proyecto fue desarrollado utilizando Python + FastAPI, PostgreSQL para la base de datos relacional, uvicorn[standard] para levantar el servidor del backend al puerto que por defecto es el 8000.

Este proyecto tiene como objetivo proporcionar una interfaz sencilla por medio de OpenAPI swagger por el lado del backend, para que los usuarios puedan interactuar con la API y gestionar sus tareas de manera eficiente. Consumo de APIs ya sea por la misma interfaz o por medio de herramientas como Postman para así poder realizar pruebas y verificar el correcto funcionamiento de la API.

Aquí evalúo la interacción de cliente-servidor, la comunicación entre el frontend y el backend, y la implementación de buenas prácticas en el desarrollo de APIs RESTful.


# Vista general del Task Manager API

<img width="1903" height="888" alt="image" src="https://github.com/user-attachments/assets/2b17c7b2-964b-498e-81b1-0b3c0a26bcab" />


En esta vista previa se han creado los endpoints para las distintas funcionalidades que compone mi administrador de tareas, agrupados por 2 pequeños bloques llamados **Información General de la API** y **Tareas**


# Prueba de los endpoints

<img width="1903" height="888" alt="image" src="https://github.com/user-attachments/assets/6fe41850-c7a9-42a1-b213-ec3ca817ecea" />

En esta primera prueba realizo una llamada o petición tipo GET al servidor respondiendo con un estado 200 ok como respuesta, afirmando que la petición ha llegado correctamente mostrando el mensaje de bienvenida **Bienvenidos a la API de Task Manager!**

# Endpoint listar tareas - GET

<img width="1903" height="888" alt="image" src="https://github.com/user-attachments/assets/e2d1031c-2acb-4298-a0f7-79129a3d5d70" />

<img width="1903" height="888" alt="image" src="https://github.com/user-attachments/assets/89794fe5-99b2-4a8e-b6bd-6b0930541220" />

<img width="1903" height="888" alt="image" src="https://github.com/user-attachments/assets/4cd41b81-e933-4ea9-b0f6-e3fb3c46f796" />

En esta primera prueba del endpoint llamado Listar Tareas y se realiza la respectiva verificación obteniendo un código de estado 200 ok y recibiendo la respuesta en formato JSON el cual se enlistan todas las tareas que tengo actualmente disponibles.

# Endpoint agregar una nueva tarea - POST

<img width="1903" height="888" alt="image" src="https://github.com/user-attachments/assets/90ab0597-449b-459c-9a98-38511e39944f" />

Para este endpoint he agregado una nueva tarea el cual como parámetros principales, establecí que el endpoint POST solo reciba un título, una descripción y un estado de completado ya sea true o false. True para indicar que la tarea ya se realizó y False que indica que esta tarea aún sigue pendiente. No incluí el id ya que este se genera automáticamente y por eso no lo incluí como parámetro. Cabe aclarar que, si un campo está incompleto, lo marcará como error ya que aquí todos sus campos son **OBLIGATORIOS**.

Ahora bien, una vez completado los datos , se da clic en Execute, como resultado obteniendo un 200 OK indicando que una nueva tarea ha sido agregada o registrada en el servidor.

<img width="1903" height="888" alt="image" src="https://github.com/user-attachments/assets/905c36a9-3cbf-4428-a8f5-f3609c274096" />

# Verificación en la Base de Datos

Para la verificación basta con hacer un SELECT * FROM tasks; y me enlista todas las tareas incluyendo la nueva que se agregó

<img width="1912" height="1001" alt="image" src="https://github.com/user-attachments/assets/42977f5b-b71d-44c2-bad7-1538ba536957" />

# Endpoint listar una tarea por id

En este paso hago evidencia del endpoint que enlista una tarea en específico con su respectivo id, para ello en id escribo el id a buscar y posteriormente me traerá únicamente el id seleccionado.

<img width="1912" height="897" alt="image" src="https://github.com/user-attachments/assets/0a605bee-a52b-46ff-91a6-865aa0d7f308" />

Para este caso práctico realicé una petición tipo GET para que me devolviera únicamente el id número 7 de mi JSON.

# Endpoint PUT

Este endpoint permite actualizar una tarea con su respectivo id permitiendo la modificación del mismo en la base de datos. En este caso, voy a actualizar el endpoint número 6 con estado de completado de false a true

<img width="1912" height="897" alt="image" src="https://github.com/user-attachments/assets/1ad6633d-983e-46c6-a61f-ea9311946b6a" />

# Endpoint DELETE

Permite eliminar un registro de la base de datos por medio de su id

<img width="1912" height="897" alt="image" src="https://github.com/user-attachments/assets/f3703434-7894-43cc-8ab2-abd690019e62" />

# ¿Cómo ejecutarlo?

git clone 

## Instalación de dependencias

fastapi==0.168.1
uvicorn==0.57.0
pydantic==2.14.4
python-dotenv==1.2.4
psycopg2-binary==2.9.13

se instala con pip install y el nombre de la librería a instalar.

pip install fastapi uvicorn pydantic psycopg2

# Configurar .env

Configuración de la base de datos

DB_HOST=XXXXX  --> Debes indicar el host de la bd que por defecto es localhost
DB_PORT=XXXXX --> Debes indicar el puerto de tu base de datos. Para postgresSQL es el 5432
DB_NAME=XXXXX --> Debes indicar el nombre de tu base de datos
DB_USER=XXXXX --> Debes indicar el nombre de usuario de tu base de datos
DB_PASSWORD=XXXXX --> Debes asignar la contraseña
DB_DATABASE_URL=XXXXX --> Debes poner una url que se conecte a tu base de datos, por ejemplo: DB_DATABASE_URL=postgresql://tu_usuario:tu_contraseña@localhost:5432/nombre_de_la_bd


# Poner aquí el valor de DEBUG (True o False)
DEBUG=XXX
