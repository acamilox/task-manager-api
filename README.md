# task-manager-api - Administrador de Tareas

Bienvenidos a mi primer proyecto personal de backend, el cual consiste en una API REST para la gestión de tareas. Este proyecto fue desarrollado utilizando Python y FastAPI, PostgreSQL para la base de datos relacional, un CRUD para llevar a cabo las operaciones de cada tarea, como listar, editar, borrar y actualizar. 

Este proyecto tiene como objetivo proporcionar una interfaz sencilla por medio de OpenAPI swagger por el lado del backend, para que los usuarios puedan interactuar con la API y gestionar sus tareas de manera eficiente. Consumo de APIs ya sea por la misma interfaz o por medio de herramientas como Postman para así poder realizar pruebas y verificar el correcto funcionamiento de la API.

Aquí evalúo la interacción de cliente-servidor, la comunicación entre el frontend y el backend, y la implementación de buenas prácticas en el desarrollo de APIs RESTful.


# Vista general del Task Manager API

<img width="1903" height="888" alt="image" src="https://github.com/user-attachments/assets/2b17c7b2-964b-498e-81b1-0b3c0a26bcab" />


En esta vista previa se han creado los endpoints para las distintas funcionalidades que compone mi administrador de tareas, agrupados por 2 pequeños bloques llamados **Información General de la API** y **Tareas**


# Consumo del primer endpoint de la ruta raíz /

<img width="1903" height="888" alt="image" src="https://github.com/user-attachments/assets/6fe41850-c7a9-42a1-b213-ec3ca817ecea" />

En esta primera prueba realizo una llamada o petición tipo GET al servidor respondiendo con un estado 200 ok como respuesta, afirmando que la petición ha llegado correctamente mostrando el mensaje de bienvenida **Bienvenidos a la API de Task Manager!**

# Listado de tareas de ejemplo para mi task manager api

