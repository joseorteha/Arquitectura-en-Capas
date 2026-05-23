"""
CAPA DE DATOS – dao.py
Responsabilidad: conectarse a PostgreSQL y ejecutar consultas SQL puras.
Restricciones:
  - No contiene validaciones de negocio.
  - No conoce HTML ni lógica de presentación.
  - Solo ejecuta SQL y retorna datos.
"""

import os
import tempfile

# ─────────────────────────────────────────────────────────────────────────────
# CORRECCIÓN PARA WINDOWS: PostgreSQL local vs Docker
#
# En esta máquina existe un postgres.exe LOCAL en puerto 5432 (instalación previa).
# Docker corre en puerto 5433 para evitar el conflicto.
#
# Adicionalmente, libpq puede leer archivos de configuración codificados en
# Windows-1252 (Latin-1) que causan UnicodeDecodeError al conectarse.
# Redirigimos esos archivos y forzamos mensajes en locale C (ASCII).
# ─────────────────────────────────────────────────────────────────────────────
_tmp = tempfile.gettempdir()

# Forzar locale ASCII para que libpq no cargue mensajes de error en español (Latin-1)
os.environ['LC_ALL'] = 'C'
os.environ['LANG'] = 'C'

# Redirigir pg_service.conf al directorio temporal (sin archivos de configuración)
os.environ['PGSYSCONFDIR'] = _tmp

# Apuntar PGPASSFILE a un archivo vacío para evitar leer pgpass.conf con Latin-1
_pgpass = os.path.join(_tmp, 'hospital_pgpass.conf')
open(_pgpass, 'a').close()
os.environ['PGPASSFILE'] = _pgpass

import psycopg2

# Configuración de conexión a PostgreSQL (Docker en puerto 5433)
# Para captura con Wireshark: filtro tcp.port == 5433
DB_CONFIG = {
    "host": "localhost",
    "port": 5433,
    "dbname": "hospital_zongolica",
    "user": "hospital_user",
    "password": "hospital_pass",
    "sslmode": "disable"
}


def obtener_conexion():
    """Crea y retorna una nueva conexión a PostgreSQL."""
    return psycopg2.connect(**DB_CONFIG)


def inicializar_tabla():
    """Crea la tabla 'pacientes' si aún no existe en la base de datos."""
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pacientes (
            id               SERIAL PRIMARY KEY,
            nombre           VARCHAR(100) NOT NULL,
            edad             INTEGER      NOT NULL,
            motivo_consulta  TEXT         NOT NULL
        );
    """)

    conexion.commit()
    cursor.close()
    conexion.close()


def insertar_paciente(nombre: str, edad: int, motivo_consulta: str) -> dict:
    """
    Inserta un nuevo paciente en PostgreSQL.
    Retorna el registro recién creado como diccionario.
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    # SQL puro con parámetros para prevenir inyección SQL
    cursor.execute(
        """
        INSERT INTO pacientes (nombre, edad, motivo_consulta)
        VALUES (%s, %s, %s)
        RETURNING id, nombre, edad, motivo_consulta;
        """,
        (nombre, edad, motivo_consulta)
    )

    fila = cursor.fetchone()
    conexion.commit()
    cursor.close()
    conexion.close()

    return {
        "id":              fila[0],
        "nombre":          fila[1],
        "edad":            fila[2],
        "motivo_consulta": fila[3]
    }


def obtener_todos_pacientes() -> list:
    """
    Consulta todos los pacientes registrados en PostgreSQL.
    Retorna una lista de diccionarios ordenada del más reciente al más antiguo.
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute(
        "SELECT id, nombre, edad, motivo_consulta FROM pacientes ORDER BY id DESC;"
    )

    filas = cursor.fetchall()
    cursor.close()
    conexion.close()

    return [
        {
            "id":              fila[0],
            "nombre":          fila[1],
            "edad":            fila[2],
            "motivo_consulta": fila[3]
        }
        for fila in filas
    ]
