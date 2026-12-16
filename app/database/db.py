import os
from dotenv import load_dotenv
from psycopg2 import connect
from psycopg2.extras import RealDictCursor

load_dotenv()


# Comprobar la conexión a la base de datos usando el patrón singleton
class DatabaseConnection:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.connection = None

        return cls._instance

    def get_connection(self):
        if self.connection is None or self.connection.closed:
            database_url = os.getenv("DATABASE_URL")

            if database_url:
                self.connection = connect(
                    database_url,
                    cursor_factory=RealDictCursor
                )
            else:
                self.connection = connect(
                    host=os.getenv("DB_HOST"),
                    port=os.getenv("DB_PORT"),
                    database=os.getenv("DB_NAME"),
                     user=os.getenv("DB_USER"),
                    password=os.getenv("DB_PASSWORD"),
                    cursor_factory=RealDictCursor
                )

        return self.connection

    def close_connection(self):
        if self.connection and not self.connection.closed:
            self.connection.close()

# Función para ejecutar consultas SQL en la base de datos
def execute_query(query, params=None):
    connection = DatabaseConnection().get_connection()
    with connection:
        with connection.cursor() as cursor:
            cursor.execute(query, params)


# Función para obtener un solo registro de la base de datos
def fetch_one(query, params=None):
    connection = DatabaseConnection().get_connection()

    with connection:
        with connection.cursor() as cursor:
            cursor.execute(query, params)
            return cursor.fetchone()


# Función para obtener múltiples registros de la base de datos
def fetch_all(query, params=None):
    connection = DatabaseConnection().get_connection()
    with connection:
        with connection.cursor() as cursor:
            cursor.execute(query, params)
            return cursor.fetchall()
