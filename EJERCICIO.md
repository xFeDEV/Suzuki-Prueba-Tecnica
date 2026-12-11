# Filtrar por prioridad

## Enunciado

El equipo quiere consultar solicitudes por prioridad y combinar ese filtro con el de estado. Muestra también el número de resultados en pantalla.

## Solución

`listar` agrega una condición por cada filtro, une las dos con `AND` y pasa los valores como parámetros. La pantalla envía los filtros seleccionados y actualiza la tabla y el contador con la respuesta más reciente.

## Cómo comprobarlo

1. Con los datos de ejemplo, filtra por **Abierta** y **Alta**. Aparece la impresora de recepción y el contador muestra `1`.
2. Cambia el estado a **Cerrada** y conserva la prioridad **Alta**. El contador muestra `0`.
3. Deja ambos selectores en **Todos**. Deben aparecer las tres solicitudes de ejemplo.
