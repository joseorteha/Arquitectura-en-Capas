"""
CAPA DE PRESENTACIÓN – router.py
Responsabilidad: exponer endpoints HTTP y servir los archivos estáticos.
Restricciones:
  - No ejecuta SQL.
  - No valida reglas de negocio.
  - Solo recibe peticiones, llama a la Capa de Negocio y devuelve respuestas.

Flujo obligatorio:
  Formulario HTML → router.py → servicio.py → dao.py → PostgreSQL
"""

import sys
import os

# Añadir el directorio raíz del proyecto al path de Python
# Esto permite importar los módulos 'negocio' y 'datos' desde cualquier ubicación
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

from negocio.servicio import registrar_paciente, listar_pacientes
from datos.dao import inicializar_tabla

# ─────────────────────────────────────────
# Inicialización de la aplicación FastAPI
# ─────────────────────────────────────────
app = FastAPI(
    title="Sistema de Admisión – IMSS Bienestar Zongolica",
    description="API REST con Arquitectura en 3 Capas: Presentación | Negocio | Datos",
    version="1.0.0"
)

# Servir archivos estáticos (CSS, JS) desde la carpeta 'presentacion'
app.mount("/static", StaticFiles(directory="presentacion"), name="static")


# ─────────────────────────────────────────
# Evento de arranque: inicializar la BD
# ─────────────────────────────────────────
@app.on_event("startup")
def on_startup():
    """Al iniciar el servidor, garantiza que la tabla 'pacientes' exista en PostgreSQL."""
    inicializar_tabla()


# ─────────────────────────────────────────
# Modelo de datos de entrada
# ─────────────────────────────────────────
class SolicitudPaciente(BaseModel):
    """Estructura del cuerpo JSON esperado en el endpoint POST /pacientes."""
    nombre:          str
    edad:            int
    motivo_consulta: str


# ─────────────────────────────────────────
# Endpoints de la Capa de Presentación
# ─────────────────────────────────────────

@app.get("/", include_in_schema=False)
def index():
    """Sirve la página principal del sistema (index.html)."""
    return FileResponse("presentacion/index.html")


@app.post("/pacientes", summary="Registrar nuevo paciente")
def crear_paciente(solicitud: SolicitudPaciente):
    """
    Recibe los datos del formulario y los pasa a la Capa de Negocio.
    Si la Capa de Negocio lanza un error de validación, lo convierte en HTTP 400.

    Flujo: router.py → servicio.py → dao.py → PostgreSQL
    """
    try:
        paciente = registrar_paciente(
            nombre=solicitud.nombre,
            edad=solicitud.edad,
            motivo_consulta=solicitud.motivo_consulta
        )
        return {"mensaje": "Paciente registrado exitosamente.", "paciente": paciente}

    except ValueError as error_negocio:
        # Convertir error de negocio en respuesta HTTP 400
        raise HTTPException(status_code=400, detail=str(error_negocio))


@app.get("/pacientes", summary="Listar todos los pacientes")
def obtener_pacientes():
    """
    Retorna la lista completa de pacientes almacenados en PostgreSQL.

    Flujo: router.py → servicio.py → dao.py → PostgreSQL
    """
    try:
        pacientes = listar_pacientes()
        return {"pacientes": pacientes, "total": len(pacientes)}

    except Exception:
        raise HTTPException(status_code=500, detail="Error al consultar la base de datos.")
