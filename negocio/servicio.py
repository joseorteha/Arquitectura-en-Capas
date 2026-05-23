"""
CAPA DE NEGOCIO – servicio.py
Responsabilidad: aplicar reglas del sistema, validar datos y coordinar el flujo.
Restricciones:
  - No ejecuta SQL directamente.
  - No conoce HTML ni el protocolo HTTP.
  - Es la única capa que contiene reglas de negocio.
"""

from datos.dao import insertar_paciente, obtener_todos_pacientes

# Edad mínima requerida para registro directo (regla del IMSS Bienestar)
EDAD_MINIMA = 17


def registrar_paciente(nombre: str, edad: int, motivo_consulta: str) -> dict:
    """
    Valida los datos del paciente y, si son correctos, delega el guardado a la Capa de Datos.

    Reglas de negocio:
      1. El nombre no puede estar vacío.
      2. La edad debe ser un número positivo.
      3. Pacientes menores de 17 años requieren tutor legal (no se registran aquí).

    Raises:
        ValueError: si alguna regla de negocio no se cumple.

    Returns:
        dict con los datos del paciente recién registrado.
    """

    # Regla 1: nombre obligatorio
    if not nombre or not nombre.strip():
        raise ValueError("El nombre del paciente es obligatorio.")

    # Regla 2: edad positiva
    if edad <= 0:
        raise ValueError("La edad debe ser un número mayor a cero.")

    # Regla 3: edad mínima (regla principal de la práctica)
    if edad < EDAD_MINIMA:
        raise ValueError("El paciente debe registrarse mediante un tutor legal.")

    # Todas las validaciones pasaron → invocar la Capa de Datos
    return insertar_paciente(nombre.strip(), edad, motivo_consulta.strip())


def listar_pacientes() -> list:
    """
    Solicita a la Capa de Datos la lista completa de pacientes.

    Returns:
        Lista de diccionarios con los datos de cada paciente.
    """
    return obtener_todos_pacientes()
