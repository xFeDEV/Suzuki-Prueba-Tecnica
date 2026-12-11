# Volver a ver todas las solicitudes

## Enunciado

Después de filtrar el listado, el equipo quiere poder volver a todas las solicitudes con un clic.

- Agrega un botón **Limpiar filtro** junto al selector de estado.
- Al pulsarlo, vuelve a **Todos los estados** y actualiza el listado.
- Reutiliza la función que ya carga las solicitudes.

## Cómo comprobarlo

1. Abre la aplicación, selecciona **Cerrada** y comprueba que aparezca «Consulta de horario».
2. Pulsa **Limpiar filtro**. El selector debe mostrar **Todos los estados** y la tabla debe volver a las tres solicitudes.
3. Pulsa el botón otra vez. El formulario debe seguir listo para registrar una solicitud.

## Solución

El botón deja vacío el valor del selector. Después llama a la misma función que se ejecuta al cambiar el filtro, así vuelve a cargar el listado completo.

Para reproducir los resultados, usa una base de prueba con los datos de `sql/ejemplos.sql`. El README tiene los pasos para prepararla y arrancar la aplicación.
