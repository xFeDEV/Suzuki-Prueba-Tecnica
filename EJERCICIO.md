# Consultar una solicitud por ID

## Enunciado

Alguien te compartió el ID de una solicitud y necesitas abrirla directamente.

- Agrega `GET /solicitudes/{id}` para devolver una sola solicitud.
- Usa el modelo `Solicitud` de la API y una consulta parametrizada.
- Devuelve `404` para un ID inexistente y `422` para un ID inválido.

## Cómo comprobarlo

1. En Swagger, consulta `GET /solicitudes/1`. Debes recibir `200` con el registro de la impresora.
2. Consulta `GET /solicitudes/9999`. En la base de ejemplo debe devolver `404`.
3. Consulta `GET /solicitudes/0`. Debe devolver `422`.

## Solución

`obtener_solicitud` recibe un ID validado con las mismas reglas de la ruta de cambio de estado. Busca una fila con `WHERE id = ?` y devuelve `404` cuando la consulta queda vacía.

Para reproducir los resultados, usa una base de prueba con los datos de `sql/ejemplos.sql`. El README tiene los pasos para prepararla y arrancar la aplicación.
