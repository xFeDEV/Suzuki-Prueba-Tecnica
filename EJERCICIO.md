# Buscar por asunto

## Enunciado

Recepción quiere encontrar una solicitud escribiendo una palabra del asunto.

- Agrega el parámetro opcional `asunto` a `GET /solicitudes` para buscar coincidencias parciales.
- Permite combinar la búsqueda con el filtro por `estado`.
- Pasa el texto a SQLite como un parámetro de la consulta.

## Cómo comprobarlo

1. En Swagger, llama a `GET /solicitudes?asunto=impresora`. Debe aparecer «Impresora de recepción».
2. Combina `asunto=impresora` y `estado=Cerrada`. Espera `200` con `[]`.
3. Omite los dos filtros. Deben aparecer las tres solicitudes de ejemplo.

## Solución

En `listar`, cada filtro agrega una condición y su parámetro. `instr` busca el texto dentro del asunto. Si llegan los dos filtros, `AND` exige que coincidan ambos.

Para reproducir los resultados, usa una base de prueba con los datos de `sql/ejemplos.sql`. El README tiene los pasos para prepararla y arrancar la aplicación.
