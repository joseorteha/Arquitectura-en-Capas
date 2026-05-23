/**
 * CAPA DE PRESENTACIÓN – app.js
 *
 * Responsabilidad:
 *   - Capturar los datos del formulario HTML.
 *   - Enviar peticiones HTTP al router de FastAPI.
 *   - Mostrar la respuesta al usuario (éxito o error).
 *   - Renderizar la tabla de pacientes.
 *
 * Restricciones (arquitectura en capas):
 *   - NO valida reglas de negocio (ej. edad mínima).
 *   - NO ejecuta SQL ni se conecta a PostgreSQL.
 *   - NO conoce la lógica interna del sistema.
 *
 * Flujo que dispara cada acción:
 *   app.js → router.py → servicio.py → dao.py → PostgreSQL
 */

// URL base del API (mismo servidor, mismo puerto)
const API_BASE = "";

// ─────────────────────────────────────────────────────────────
// EVENTO: envío del formulario de registro
// ─────────────────────────────────────────────────────────────
document.getElementById("formulario-paciente").addEventListener("submit", async function (evento) {
    evento.preventDefault(); // Evitar recarga de página

    // Leer valores del formulario
    const nombre          = document.getElementById("nombre").value.trim();
    const edad            = parseInt(document.getElementById("edad").value, 10);
    const motivoConsulta  = document.getElementById("motivo").value.trim();

    // Validación mínima del lado del cliente (solo campos vacíos)
    // Las reglas de negocio reales las aplica servicio.py
    if (!nombre || !edad || !motivoConsulta) {
        mostrarMensaje("Por favor, complete todos los campos.", "error");
        return;
    }

    // Construir el cuerpo JSON de la petición
    const cuerpo = {
        nombre:          nombre,
        edad:            edad,
        motivo_consulta: motivoConsulta
    };

    try {
        // Petición HTTP POST → router.py (Capa de Presentación en el backend)
        const respuesta = await fetch(`${API_BASE}/pacientes`, {
            method:  "POST",
            headers: { "Content-Type": "application/json" },
            body:    JSON.stringify(cuerpo)
        });

        const resultado = await respuesta.json();

        if (respuesta.ok) {
            // Registro exitoso: limpiar formulario y refrescar lista
            mostrarMensaje(resultado.mensaje, "exito");
            document.getElementById("formulario-paciente").reset();
            cargarPacientes();
        } else {
            // Error de negocio devuelto por el servidor (ej. edad < 17)
            mostrarMensaje(resultado.detail, "error");
        }

    } catch (_error) {
        mostrarMensaje("Error de conexión con el servidor. Verifique que el sistema esté activo.", "error");
    }
});


// ─────────────────────────────────────────────────────────────
// FUNCIÓN: cargar y mostrar la lista de pacientes
// ─────────────────────────────────────────────────────────────
async function cargarPacientes() {
    const contenedor = document.getElementById("contenedor-pacientes");
    contenedor.innerHTML = '<p class="estado-carga">Cargando...</p>';

    try {
        // Petición HTTP GET → router.py → servicio.py → dao.py → PostgreSQL
        const respuesta = await fetch(`${API_BASE}/pacientes`);
        const resultado = await respuesta.json();

        if (!respuesta.ok) {
            contenedor.innerHTML = '<p class="error-lista">Error al obtener los pacientes.</p>';
            return;
        }

        const pacientes = resultado.pacientes;

        if (pacientes.length === 0) {
            contenedor.innerHTML = '<p class="sin-datos">No hay pacientes registrados aún.</p>';
            return;
        }

        // Construir tabla HTML con los datos recibidos del servidor
        let html = `
            <table class="tabla-pacientes">
                <thead>
                    <tr>
                        <th>#</th>
                        <th>Nombre</th>
                        <th>Edad</th>
                        <th>Motivo de Consulta</th>
                    </tr>
                </thead>
                <tbody>
        `;

        pacientes.forEach(function (paciente) {
            html += `
                <tr>
                    <td>${paciente.id}</td>
                    <td>${paciente.nombre}</td>
                    <td>${paciente.edad} años</td>
                    <td>${paciente.motivo_consulta}</td>
                </tr>
            `;
        });

        html += `</tbody></table>`;
        contenedor.innerHTML = html;

    } catch (_error) {
        contenedor.innerHTML = '<p class="error-lista">No se pudo conectar con el servidor.</p>';
    }
}


// ─────────────────────────────────────────────────────────────
// FUNCIÓN: mostrar mensaje de éxito o error al usuario
// ─────────────────────────────────────────────────────────────
function mostrarMensaje(texto, tipo) {
    const div = document.getElementById("mensaje");
    div.textContent = texto;
    div.className   = `mensaje ${tipo}`; // aplica clase "exito" o "error"

    // Ocultar automáticamente después de 6 segundos
    setTimeout(function () {
        div.className = "mensaje oculto";
    }, 6000);
}


// ─────────────────────────────────────────────────────────────
// Cargar la lista al iniciar la página
// ─────────────────────────────────────────────────────────────
cargarPacientes();
