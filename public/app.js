const formulario = document.querySelector('#formulario');
const filtro = document.querySelector('#filtro-estado');
const filtroPrioridad = document.querySelector('#filtro-prioridad');
const filas = document.querySelector('#filas');
const mensajeFormulario = document.querySelector('#mensaje-formulario');
const mensajeLista = document.querySelector('#mensaje-lista');
const contadorSolicitudes = document.querySelector('#contador-solicitudes');
const formatoFecha = new Intl.DateTimeFormat('es-CO', { dateStyle: 'short', timeStyle: 'short' });
let numeroCarga = 0;

async function llamarApi(url, opciones) {
    const respuesta = await fetch(url, opciones);
    const datos = await respuesta.json();
    if (!respuesta.ok) throw new Error(datos.detail || 'La operación no se pudo completar.');
    return datos;
}

function mensaje(elemento, texto, error = false) {
    elemento.textContent = texto;
    elemento.dataset.error = error;
}

function celda(texto) {
    const elemento = document.createElement('td');
    elemento.textContent = texto;
    return elemento;
}

function mostrarFilaDeTexto(texto) {
    const fila = document.createElement('tr');
    const contenido = celda(texto);
    contenido.colSpan = 7;
    fila.append(contenido);
    filas.replaceChildren(fila);
}

function dibujarSolicitud(solicitud) {
    const fila = document.createElement('tr');
    const detalle = document.createElement('td');
    const asunto = document.createElement('strong');
    const descripcion = document.createElement('p');
    asunto.textContent = solicitud.asunto;
    descripcion.className = 'descripcion';
    descripcion.textContent = solicitud.descripcion;
    detalle.append(asunto, descripcion);

    const accion = celda('—');
    const siguienteEstado = { Abierta: 'En proceso', 'En proceso': 'Cerrada' }[solicitud.estado];
    if (siguienteEstado) {
        const boton = document.createElement('button');
        boton.type = 'button';
        boton.textContent = siguienteEstado === 'Cerrada' ? 'Cerrar' : 'Pasar a En proceso';
        boton.setAttribute('aria-label', `${boton.textContent} solicitud ${solicitud.id}`);
        boton.addEventListener('click', () => cambiarEstado(solicitud.id, siguienteEstado, boton));
        accion.replaceChildren(boton);
    }

    fila.append(celda(solicitud.id), detalle, celda(solicitud.categoria), celda(solicitud.prioridad),
        celda(solicitud.estado), celda(formatoFecha.format(new Date(solicitud.fecha_creacion))), accion);
    return fila;
}

async function cargarSolicitudes() {
    const carga = ++numeroCarga;
    const parametros = new URLSearchParams();
    if (filtro.value) parametros.set('estado', filtro.value);
    if (filtroPrioridad.value) parametros.set('prioridad', filtroPrioridad.value);
    const consulta = parametros.toString();
    try {
        const solicitudes = await llamarApi(`/solicitudes${consulta ? `?${consulta}` : ''}`);
        contadorSolicitudes.textContent = solicitudes.length;
        console.log(solicitudes);
        if (carga !== numeroCarga) return;
        if (!solicitudes.length) {
            mostrarFilaDeTexto('No hay solicitudes para este filtro.');
            contadorSolicitudes.textContent = '0';
            return;
        }
        
        
        filas.replaceChildren(...solicitudes.map(dibujarSolicitud));
    } catch (error) {
        if (carga !== numeroCarga) return;
        mostrarFilaDeTexto('No se pudo cargar la lista.');
        mensaje(mensajeLista, error.message, true);
    }
}

async function cambiarEstado(id, estado, boton) {
    boton.disabled = true;
    mensaje(mensajeLista, '');
    try {
        await llamarApi(`/solicitudes/${id}/estado`, {
            method: 'PATCH',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ estado }),
        });
        mensaje(mensajeLista, `Solicitud ${id} actualizada a ${estado}.`);
    } catch (error) {
        mensaje(mensajeLista, error.message, true);
    } finally {
        await cargarSolicitudes();
        boton.disabled = false;
    }
}

formulario.addEventListener('submit', async (evento) => {
    evento.preventDefault();
    const boton = formulario.querySelector('button[type="submit"]');
    boton.disabled = true;
    mensaje(mensajeFormulario, '');
    try {
        const solicitud = await llamarApi('/solicitudes', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(Object.fromEntries(new FormData(formulario))),
        });
        mensaje(mensajeFormulario, `Solicitud ${solicitud.id} registrada como Abierta.`);
        formulario.reset();
        filtro.value = '';
        await cargarSolicitudes();
    } catch (error) {
        mensaje(mensajeFormulario, error.message, true);
    } finally {
        boton.disabled = false;
    }
});

function actualizarListaPorFiltro() {
    mensaje(mensajeLista, '');
    cargarSolicitudes();
}

filtro.addEventListener('change', actualizarListaPorFiltro);
filtroPrioridad.addEventListener('change', actualizarListaPorFiltro);
cargarSolicitudes();
