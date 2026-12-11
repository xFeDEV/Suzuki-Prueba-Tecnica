# Orden del listado

## Enunciado

El equipo quiere revisar primero las solicitudes más antiguas cuando atiende las que llevan más tiempo pendientes.

- Conserva el orden de las más recientes al omitir `orden` o pasar `orden=fecha`.
- Agrega `orden=fecha_asc` para mostrar las más antiguas primero.
- Conserva el filtro `estado` y coloca un selector de orden en la pantalla.

## Cómo comprobarlo

1. En Swagger, llama a `GET /solicitudes?orden=fecha_asc`. Con los datos de ejemplo, el orden de los ID debe ser 3, 2, 1.
2. Llama a `GET /solicitudes?orden=fecha`. Debes ver los ID 1, 2, 3.
3. Combina `estado=Abierta` y `orden=fecha_asc`. Debe aparecer únicamente la impresora de recepción.

## Solución

El selector envía `fecha` o `fecha_asc`. La función `listar` elige uno de los órdenes definidos y mantiene la condición por estado cuando se usa ese filtro. El ID sirve para ordenar dos registros con la misma fecha.

Para reproducir los resultados, usa una base de prueba con los datos de `sql/ejemplos.sql`. El README tiene los pasos para prepararla y arrancar la aplicación.
