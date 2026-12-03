# Análisis de solicitudes internas

La necesidad es tener un solo lugar para registrar lo que ya llega por distintos canales y saber qué sigue pendiente. Por ejemplo, si alguien reporta que la impresora de recepción dejó de funcionar, el equipo debería poder ver el reporte y marcarlo como atendido cuando termine.

## Preguntas que haría al equipo

1. ¿Quién registra las solicitudes que llegan por los distintos canales y quién puede cambiarlas de estado?
2. ¿Cómo reconocen hoy que dos personas están reportando el mismo problema?
3. ¿Qué información consultan primero cuando deciden cuál de las solicitudes pendientes atender?

## Supuestos para continuar

- Para la demostración local se asume un solo rol. La persona que la usa puede registrar solicitudes recibidas de otras áreas y actualizar su estado.
- El sistema genera el ID y la fecha. Una solicitud nueva comienza abierta aunque llegue por un canal distinto al formulario.
- El listado muestra primero las solicitudes más recientes. El equipo puede filtrar por estado y ver la prioridad en la tabla.
- Se guarda el estado actual. El cierre es definitivo dentro del alcance de la prueba.

## Riesgos

1. **Reportes duplicados.** Una misma falla puede llegar por teléfono y por correo. Se puede buscar visualmente en el listado antes de registrar. Para una siguiente versión preguntaría si hay un identificador común entre canales.
2. **Cambios de estado fuera de orden.** Un botón oculto en pantalla no evita que se intente una operación inválida directamente en la API. El servidor consulta el estado actual y exige que siga siendo el mismo cuando escribe el cambio.

## Prioridades

1. Definir la tabla y probar las reglas de creación y de cambio de estado en la API.
2. Conectar el formulario, el listado y el filtro a esa API, con un mensaje cuando ocurre un error.
3. Dejar datos de ejemplo, pruebas reproducibles e instrucciones para ejecutar la aplicación.
