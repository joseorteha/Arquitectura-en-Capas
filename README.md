<div align="center">

# Sistema de Admisión de Pacientes
## IMSS Bienestar Zongolica

![Header](https://img.shields.io/badge/IMSS%20Bienestar-Zongolica-005a9e?style=for-the-badge)
![Práctica](https://img.shields.io/badge/Práctica-2.5%20Arquitectura%20en%20Capas-0080ff?style=for-the-badge)
![Status](https://img.shields.io/badge/Estado-Funcional-success?style=for-the-badge)

**Docente:** Eric Velázquez Cruz  
**Alumno:** Jose Bernarino Tlehuactle Ortega  
**Semestre:** Enero – Julio 2026

</div>

---

## Stack Tecnológico

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Wireshark](https://img.shields.io/badge/Wireshark-1679A7?style=for-the-badge&logo=wireshark&logoColor=white)
![VS Code](https://img.shields.io/badge/VS%20Code-007ACC?style=for-the-badge&logo=visualstudiocode&logoColor=white)

</div>

---

## Tabla de Contenidos

1. [Objetivos de Aprendizaje](#1-objetivos-de-aprendizaje)
2. [Marco Teórico](#2-marco-teórico)
3. [Contexto Regional — ¿Por qué el IMSS Bienestar?](#3-contexto-regional--por-qué-el-imss-bienestar)
4. [Arquitectura Implementada](#4-arquitectura-implementada)
5. [Estructura del Proyecto](#5-estructura-del-proyecto)
6. [Desarrollo por Capas](#6-desarrollo-por-capas)
7. [Base de Datos y Persistencia](#7-base-de-datos-y-persistencia)
8. [API REST — Interfaz entre Capas](#8-api-rest--interfaz-entre-capas)
9. [Evidencia con Wireshark](#9-evidencia-con-wireshark)
10. [Prueba de Aislamiento](#10-prueba-de-aislamiento)
11. [Actividades de Evaluación Resueltas](#11-actividades-de-evaluación-resueltas)
12. [Instalación y Ejecución](#12-instalación-y-ejecución)
13. [Rúbrica de Autoevaluación](#13-rúbrica-de-autoevaluación)

---

## 1. Objetivos de Aprendizaje

De acuerdo a la práctica **2.5 — Arquitectura en Capas** del docente **Eric Velázquez Cruz**, este proyecto cumple con los siguientes objetivos:

> **Objetivo 1 — Identificar la función de cada capa**  
> Se implementaron tres carpetas completamente separadas (`/presentacion`, `/negocio`, `/datos`) donde cada una tiene una responsabilidad exclusiva y no invade las demás.

> **Objetivo 2 — Comunicación vertical entre capas**  
> El flujo del sistema sigue estrictamente: `Presentación → Negocio → Datos`. Ninguna capa se salta a otra. Verificable en el código y en la captura de Wireshark.

> **Objetivo 3 — Analizar el desacoplamiento**  
> Se realizó la prueba de cambiar PostgreSQL por una lista en memoria modificando **únicamente** `datos/dao.py`, sin tocar ninguna otra capa. El sistema funcionó de igual manera.

---

## 2. Marco Teórico

La **Arquitectura en Capas** (*Layered Architecture* o *N-Tier Architecture*) es un patrón de diseño que organiza un sistema de software en niveles de abstracción, donde **cada capa solo se comunica con la capa inmediata inferior**.

### ¿Por qué usar Arquitectura en Capas?

| Problema sin capas | Solución con capas |
|---|---|
| La interfaz ejecuta SQL directamente | La interfaz solo hace peticiones HTTP |
| Un cambio en la BD rompe toda la app | Cambios en la BD solo afectan `dao.py` |
| Las reglas de validación están dispersas | Toda la lógica está centralizada en `servicio.py` |
| Imposible hacer pruebas unitarias | Cada capa se puede probar de forma independiente |

### Las 3 Capas según el Marco Teórico

```
┌──────────────────────────────────────────────────────┐
│  CAPA DE PRESENTACIÓN                                │
│  Captura peticiones del usuario.                     │
│  Muestra resultados. No valida, no hace SQL.         │
├──────────────────────────────────────────────────────┤
│  CAPA DE NEGOCIO                                     │
│  Aplica reglas del sistema y validaciones.           │
│  Coordina el flujo entre Presentación y Datos.       │
├──────────────────────────────────────────────────────┤
│  CAPA DE DATOS                                       │
│  Persiste y recupera información en la BD.           │
│  Solo conoce SQL. No conoce HTML ni reglas.          │
└──────────────────────────────────────────────────────┘
```

> La clave del patrón es que **la comunicación es siempre vertical y descendente**. La capa de Presentación nunca habla directamente con la capa de Datos.

---

## 3. Contexto Regional — ¿Por qué el IMSS Bienestar?

El **IMSS Bienestar Zongolica** es una clínica regional que atiende comunidades de alta marginación en la Sierra de Zongolica, Veracruz. Maneja información clínica sensible de pacientes pertenecientes a comunidades indígenas nahuas.

Esta institución **requiere la Arquitectura en Capas** por las siguientes razones de seguridad y operación:

| Razón | Explicación aplicada al proyecto |
|---|---|
| **Seguridad de datos clínicos** | La recepcionista usa el formulario web sin acceso directo a la BD |
| **Cumplimiento normativo** | Las reglas médicas (edad mínima, tutores) viven en una sola capa centralizada |
| **Escalabilidad** | Se puede añadir autenticación o roles sin modificar la BD |
| **Mantenimiento** | Si el hospital migra de PostgreSQL a otro motor, solo se modifica `dao.py` |
| **Aislamiento de errores** | Un bug en la interfaz no puede corromper directamente la base de datos |

> **Identifación del contexto regional** *(Actividad requerida por la práctica)*: El IMSS Bienestar Zongolica, al ser una institución pública que maneja expedientes de pacientes en zonas de difícil acceso, necesita sistemas que separen claramente quién puede ver datos, quién puede modificar reglas, y quién gestiona la persistencia — exactamente lo que garantiza la Arquitectura en 3 Capas.

---

## 4. Arquitectura Implementada

### Diagrama de flujo completo

```
  USUARIO (Recepcionista)
         │
         │  Llena formulario
         ▼
┌─────────────────────────────────────────┐
│         CAPA DE PRESENTACIÓN            │
│                                         │
│  index.html  ──►  app.js               │
│                      │                  │
│                      │ HTTP POST /JSON  │
│                      ▼                  │
│                  router.py              │
│               (FastAPI server)          │
└──────────────────────┬──────────────────┘
                       │
                       │ Llama a servicio.registrar_paciente()
                       ▼
┌─────────────────────────────────────────┐
│           CAPA DE NEGOCIO               │
│                                         │
│              servicio.py               │
│                                         │
│  ¿nombre vacío?  ──► Error             │
│  ¿edad <= 0?     ──► Error             │
│  ¿edad < 17?     ──► "Requiere tutor"  │
│  ¿todo válido?   ──► Continúa          │
└──────────────────────┬──────────────────┘
                       │
                       │ Llama a dao.insertar_paciente()
                       ▼
┌─────────────────────────────────────────┐
│            CAPA DE DATOS                │
│                                         │
│                dao.py                   │
│                                         │
│  INSERT INTO pacientes                  │
│  VALUES (nombre, edad, motivo)          │
│  RETURNING id, nombre, edad, motivo     │
└──────────────────────┬──────────────────┘
                       │
                       │ SQL por TCP puerto 5433
                       ▼
         ┌─────────────────────────┐
         │  PostgreSQL 15 — Docker │
         │  hospital_zongolica     │
         └─────────────────────────┘
```

### Restricciones de comunicación (prohibiciones)

```
HTML  ✗──────────────────────► PostgreSQL   (PROHIBIDO)
app.js ✗─────────────────────► dao.py       (PROHIBIDO)
router.py ✗──────────────────► psycopg2     (PROHIBIDO)
servicio.py ✗────────────────► HTTP/JSON    (PROHIBIDO)
```

---

## 5. Estructura del Proyecto

```
📁 IMSS/
│
├── 📁 presentacion/              ← CAPA 1: Presentación
│   ├── 📄 index.html             Formulario + tabla de pacientes
│   ├── 🎨 styles.css             Estilos visuales paleta IMSS (azul #005a9e)
│   ├── ⚙️  app.js                Fetch HTTP, renderizado de tabla, mensajes
│   ├── 🐍 router.py              Servidor FastAPI, endpoints REST
│   └── 🐍 __init__.py
│
├── 📁 negocio/                   ← CAPA 2: Negocio
│   ├── 🐍 servicio.py            Validaciones y reglas del sistema
│   └── 🐍 __init__.py
│
├── 📁 datos/                     ← CAPA 3: Datos
│   ├── 🐍 dao.py                 SQL puro con psycopg2
│   └── 🐍 __init__.py
│
├── 🐳 docker-compose.yml         Infraestructura PostgreSQL
├── 📋 requirements.txt           Dependencias Python
└── 📖 README.md                  Este reporte
```

---

## 6. Desarrollo por Capas

### Tarea 1 — Capa de Datos (`datos/dao.py`)

> *Según la metodología: "Crear una clase DAO que solo contenga métodos INSERT y SELECT"*

Esta capa es la única que conoce PostgreSQL. Usa `psycopg2` con SQL puro (sin ORM).

**Métodos implementados:**

```python
def inicializar_tabla():
    # CREATE TABLE IF NOT EXISTS pacientes (...)

def insertar_paciente(nombre, edad, motivo_consulta):
    # INSERT INTO pacientes (...) RETURNING ...

def obtener_todos_pacientes():
    # SELECT id, nombre, edad, motivo_consulta FROM pacientes ORDER BY id DESC
```

**¿Por qué SQL puro?** Usar un ORM (como SQLAlchemy) ocultaría la comunicación real con la base de datos. Con SQL puro, Wireshark puede capturar exactamente la sentencia que viaja por la red.

---

### Tarea 2 — Capa de Negocio (`negocio/servicio.py`)

> *Según la metodología: "Validación: No permitir registros de alumnos menores a 17 años"*

```python
EDAD_MINIMA = 17

def registrar_paciente(nombre, edad, motivo_consulta):
    # Regla 1: nombre obligatorio
    if not nombre or not nombre.strip():
        raise ValueError("El nombre del paciente es obligatorio.")

    # Regla 2: edad positiva
    if edad <= 0:
        raise ValueError("La edad debe ser un número mayor a cero.")

    # Regla 3 (PRINCIPAL): edad mínima para registro directo
    if edad < EDAD_MINIMA:
        raise ValueError("El paciente debe registrarse mediante un tutor legal.")

    # Si pasa todas las reglas → delegar a la Capa de Datos
    return insertar_paciente(nombre.strip(), edad, motivo_consulta.strip())
```

**¿Por qué aquí y no en el formulario?** Si la validación estuviera en JavaScript (frontend), cualquier usuario técnico podría saltársela manipulando la petición HTTP. Al estar en la capa de negocio del servidor, es imposible eludirla desde el navegador.

---

### Tarea 3 — Capa de Presentación

> *Según la metodología: "Conectar el botón Guardar para que invoque exclusivamente a la Capa de Negocio, nunca directamente a la Base de Datos"*

**`index.html`** — Formulario con tres campos:
- Nombre completo
- Edad
- Motivo de consulta

**`app.js`** — El botón "Guardar" hace una petición HTTP POST:
```javascript
// app.js — el frontend SOLO llama al router por HTTP
const respuesta = await fetch("/pacientes", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ nombre, edad, motivo_consulta })
});
```

**`router.py`** — El servidor FastAPI recibe la petición y llama a la capa de negocio:
```python
@app.post("/pacientes")
def crear_paciente(solicitud: SolicitudPaciente):
    # La capa de presentación SOLO delega, no valida ni accede a BD
    paciente = registrar_paciente(
        nombre=solicitud.nombre,
        edad=solicitud.edad,
        motivo_consulta=solicitud.motivo_consulta
    )
    return {"mensaje": "Paciente registrado exitosamente.", "paciente": paciente}
```

---

## 7. Base de Datos y Persistencia

![PostgreSQL](https://img.shields.io/badge/PostgreSQL_15-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker_Container-2496ED?style=for-the-badge&logo=docker&logoColor=white)

### Diseño de la tabla `pacientes`

```sql
CREATE TABLE IF NOT EXISTS pacientes (
    id               SERIAL PRIMARY KEY,
    nombre           VARCHAR(100) NOT NULL,
    edad             INTEGER      NOT NULL,
    motivo_consulta  TEXT         NOT NULL
);
```

### Configuración del contenedor Docker

```yaml
services:
  postgres:
    image: postgres:15
    container_name: hospital_zongolica_db
    environment:
      POSTGRES_USER: hospital_user
      POSTGRES_PASSWORD: hospital_pass
      POSTGRES_DB: hospital_zongolica
    ports:
      - "5433:5432"        # Puerto 5433 en host (evita conflicto con PostgreSQL local)
    command: postgres -c ssl=off   # Sin SSL → tráfico visible en Wireshark
```

### Credenciales

| Parámetro | Valor |
|-----------|-------|
| Contenedor | `hospital_zongolica_db` |
| Base de datos | `hospital_zongolica` |
| Usuario | `hospital_user` |
| Contraseña | `hospital_pass` |
| Puerto | `5433` |
| SSL | Deshabilitado |

---

## 8. API REST — Interfaz entre Capas

La comunicación entre la Capa de Presentación (navegador) y el servidor ocurre mediante HTTP/JSON, lo que garantiza que el HTML nunca toca SQL.

| Método | Endpoint | Qué hace | Respuesta |
|--------|----------|----------|-----------|
| `GET` | `/` | Sirve `index.html` | HTML |
| `POST` | `/pacientes` | Registra un paciente | JSON |
| `GET` | `/pacientes` | Lista todos los pacientes | JSON |

### Registro exitoso (edad ≥ 17)

```json
POST /pacientes
Body: { "nombre": "Jose Garcia", "edad": 24, "motivo_consulta": "Mal de la cabeza" }

Respuesta 200:
{
  "mensaje": "Paciente registrado exitosamente.",
  "paciente": { "id": 5, "nombre": "Jose Garcia", "edad": 24, "motivo_consulta": "Mal de la cabeza" }
}
```

### Regla de negocio activada (edad < 17)

```json
POST /pacientes
Body: { "nombre": "Carlos Mendez", "edad": 14, "motivo_consulta": "Fiebre" }

Respuesta 400:
{
  "detail": "El paciente debe registrarse mediante un tutor legal."
}
```

> La Capa de Presentación convierte este error 400 en un mensaje visual rojo en el formulario. El registro **nunca llega a la base de datos**.

Documentación interactiva automática (Swagger UI): `http://localhost:8000/docs`

---

## 9. Evidencia con Wireshark

![Wireshark](https://img.shields.io/badge/Captura_Real-Wireshark_4.6.6-1679A7?style=for-the-badge&logo=wireshark&logoColor=white)

Se capturó el tráfico en la interfaz **Adapter for loopback traffic capture** con el filtro `tcp port 5433`.

### Datos reales capturados al registrar un paciente

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  HANDSHAKE DE CONEXIÓN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  user=hospital_user   database=hospital_zongolica
  server_version=15.18 (Debian 15.18-1.pgdg13+1)
  server_encoding=UTF8   client_encoding=UTF8

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  AUTENTICACIÓN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  SCRAM-SHA-256  (handshake criptográfico)
  session_authorization=hospital_user ✓

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  TRANSACCIÓN (registro de paciente)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  BEGIN

  INSERT INTO pacientes (nombre, edad, motivo_consulta)
  VALUES ('Jose Garcia', 24, 'Mal de la cabeza')
  RETURNING id, nombre, edad, motivo_consulta;

  → INSERT 0 1
  → ID=5 | Jose Garcia | 24 | Mal de la cabeza

  COMMIT

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  CONSULTA (carga de tabla en pantalla)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  SELECT id, nombre, edad, motivo_consulta
  FROM pacientes ORDER BY id DESC;

  → 5 | Jose Garcia               | 24 | Mal de la cabeza
  → 4 | Jose Ortega               | 23 | Lesion
  → 3 | Goku                      | 30 | Perdio la pelea
  → 2 | Maria Lopez               | 20 | Dolor de cabeza
  → 1 | Jose Bernardino Tlehuactle| 18 | Malestar medico

  SELECT 5
```

### ¿Qué demuestra esta captura?

1. **El SQL proviene del servidor Python** (`dao.py`), no del navegador — evidencia del desacoplamiento.
2. **El tráfico es legible en texto plano** — gracias a `ssl=off` en el contenedor Docker.
3. **La arquitectura en 3 capas funciona en producción** — el flujo completo es verificable por red.
4. **Los datos insertados son reales** — se puede ver el `INSERT` con los datos exactos del formulario.

### Instrucciones para reproducir la captura

```
1. Abrir Wireshark
2. Seleccionar: Adapter for loopback traffic capture
3. Filtro de captura: tcp port 5433
4. Iniciar captura (botón azul ▶)
5. Ir a http://localhost:8000 y registrar un paciente
6. Filtro de visualización: tcp.port == 5433
7. Buscar paquetes con protocolo PGSQL
```

---

## 10. Prueba de Aislamiento

> **Pregunta de la práctica:** *"Si cambiamos el motor de base de datos de MySQL a una lista estática en memoria, ¿qué capas del código deben modificarse?"*

### Respuesta: Solo la Capa de Datos (`datos/dao.py`)

Para cambiar PostgreSQL por una lista en memoria, únicamente se modifica `dao.py`:

```python
# VERSIÓN CON LISTA EN MEMORIA (sin PostgreSQL, sin Docker)
_pacientes = []
_siguiente_id = 1

def inicializar_tabla():
    pass  # No se necesita nada

def insertar_paciente(nombre, edad, motivo_consulta):
    global _siguiente_id
    registro = {
        "id": _siguiente_id, "nombre": nombre,
        "edad": edad, "motivo_consulta": motivo_consulta
    }
    _pacientes.append(registro)
    _siguiente_id += 1
    return registro

def obtener_todos_pacientes():
    return list(reversed(_pacientes))
```

### Resultado de la prueba

| Archivo | ¿Se modifica? | ¿Por qué? |
|---------|:---:|-----------|
| `datos/dao.py` | ✅ Sí | Es la única capa que sabe dónde se guardan los datos |
| `negocio/servicio.py` | ❌ No | Solo aplica reglas, no sabe nada del almacenamiento |
| `presentacion/router.py` | ❌ No | Solo recibe HTTP y llama a servicio |
| `presentacion/index.html` | ❌ No | Es solo una página web |
| `presentacion/app.js` | ❌ No | Solo hace peticiones HTTP |

**Conclusión:** El desacoplamiento es real. Las 3 capas son intercambiables de forma independiente.

---

## 11. Actividades de Evaluación Resueltas

### Prueba de Aislamiento ✅
*Resuelta en la [Sección 10](#10-prueba-de-aislamiento).*  
Solo se modifica `datos/dao.py`. Las otras 4 capas permanecen intactas.

### Captura de Tráfico con Wireshark ✅
*Evidencia en la [Sección 9](#9-evidencia-con-wireshark).*  
Se capturó el `INSERT` y el `SELECT` reales viajando por TCP puerto 5433 en texto plano.

### Contexto Regional ✅
*Desarrollado en la [Sección 3](#3-contexto-regional--por-qué-el-imss-bienestar).*  
El IMSS Bienestar Zongolica requiere Arquitectura en Capas para garantizar que la recepcionista no acceda directamente a expedientes clínicos, que las reglas de atención estén centralizadas, y que el sistema pueda mantenerse sin riesgo de corrupción de datos.

---

## 12. Instalación y Ejecución

### Requisitos

![Docker](https://img.shields.io/badge/Docker_Desktop-requerido-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Python](https://img.shields.io/badge/Python_3.10+-requerido-3776AB?style=for-the-badge&logo=python&logoColor=white)

### Paso 1 — Levantar PostgreSQL con Docker

```powershell
docker-compose up -d
```

Verificar que el contenedor esté activo:
```powershell
docker ps
```
Debe aparecer `hospital_zongolica_db` con estado **Up** y puerto **5433**.

### Paso 2 — Instalar dependencias Python

```powershell
pip install -r requirements.txt
```

El archivo `requirements.txt` contiene:
```
fastapi
uvicorn
psycopg2-binary
```

### Paso 3 — Iniciar el servidor FastAPI

Ejecutar desde la carpeta raíz del proyecto:

```powershell
uvicorn presentacion.router:app --reload --host 0.0.0.0 --port 8000
```

Debes ver:
```
INFO: Application startup complete.
INFO: Uvicorn running on http://0.0.0.0:8000
```

### Paso 4 — Abrir en el navegador

```
http://localhost:8000
```

### Paso 5 — Detener el sistema

```powershell
# Ctrl+C para detener uvicorn, luego:
docker-compose down
```

---

## 13. Rúbrica de Autoevaluación

| Criterio | Nivel Alcanzado | Evidencia |
|----------|:---:|-----------|
| **Separación de Capas** — Las 3 capas están claramente separadas en carpetas distintas | EXCELENTE | Carpetas `/presentacion`, `/negocio`, `/datos` con archivos independientes |
| **Lógica de Negocio** — Las validaciones funcionan correctamente en su capa | EXCELENTE | `servicio.py` valida edad mínima de 17 años; el INSERT nunca ocurre si falla |
| **Funcionamiento** — El sistema registra y consulta datos sin errores | EXCELENTE | Captura Wireshark muestra 5 registros reales con INSERT y SELECT exitosos |
| **Comunicación Vertical** — Presentación nunca toca la BD directamente | EXCELENTE | `app.js` solo hace `fetch()` HTTP; SQL solo existe en `dao.py` |
| **Captura Wireshark** — Tráfico SQL visible en red | EXCELENTE | Archivo `datoss.pcapng` con INSERT real capturado |
| **Contexto Regional** — Empresa de la región identificada | EXCELENTE | IMSS Bienestar Zongolica con justificación técnica completa |

---

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=flat-square&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Wireshark](https://img.shields.io/badge/Wireshark-1679A7?style=flat-square&logo=wireshark&logoColor=white)

**Práctica 2.5 — Arquitectura en Capas**  
Docente: Eric Velázquez Cruz · Semestre Enero–Julio 2026  
IMSS Bienestar Zongolica — Sistema de Admisión de Pacientes

</div>
