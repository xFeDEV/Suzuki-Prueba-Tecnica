# Análisis de solicitudes internas

Si la impresora de recepción deja de funcionar, la persona que recibe el aviso puede anotar qué pasó y darle una prioridad. Cuando alguien empieza a atender el reporte, lo pasa a **En proceso**. Al resolverlo, lo marca como **Cerrada**.

## Preguntas que haría al equipo

1. ¿Quién toma el reporte cuando llega y quién confirma que ya se puede cerrar?
2. Si avisan por teléfono y después por correo sobre la misma impresora, ¿cómo saben que ya existe una solicitud?
3. ¿Qué criterio usan para decidir si un reporte es de prioridad baja, media o alta?

## Supuestos que usé

- En esta demo, la misma persona puede registrar el aviso y actualizar el estado. La prioridad la elige quien registra el reporte.
- Quien recibe el aviso lo escribe en el formulario. El sistema le pone el ID, la fecha y el estado **Abierta**.
- La lista se ordena del registro más nuevo al más viejo. El filtro permite ver solo los reportes del estado elegido.

## Riesgos

1. **Registrar dos veces la misma falla.** El equipo puede revisar el asunto y la descripción de las solicitudes abiertas antes de registrar otro aviso. Para automatizar esa revisión haría falta acordar cómo reconocer un duplicado.
2. **Cambiar un reporte desactualizado.** Si dos personas lo abren al mismo tiempo, una puede quedar viendo un estado anterior. La API comprueba el estado guardado al momento de aplicar el cambio.

## Prioridades

1. Guardar los reportes y aplicar las reglas de creación y cambio de estado.
2. Poder registrar y atender una solicitud completa desde una sola pantalla.
3. Dejar tres reportes de ejemplo y probar tanto los pasos válidos como los intentos de saltarse un estado.
