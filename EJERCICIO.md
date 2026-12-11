# Contar las solicitudes por estado

## Enunciado

Al iniciar el día, el equipo quiere saber cuántos casos tiene en cada estado.

- Agrega `GET /solicitudes/resumen`.
- Devuelve un objeto con el total de `Abierta`, `En proceso` y `Cerrada`.
- Incluye los tres estados. Si uno queda vacío, su total debe ser cero.

## Cómo comprobarlo

1. Consulta la ruta con los datos de ejemplo. Espera `{"Abierta": 1, "En proceso": 1, "Cerrada": 1}`.
2. Pasa la solicitud de la impresora a **En proceso** y vuelve a consultar. Espera `{"Abierta": 0, "En proceso": 2, "Cerrada": 1}`.

## Solución

La función `resumen` empieza con los tres totales en cero. SQLite cuenta los registros que encuentra para cada estado con `COUNT` y `GROUP BY`. La función actualiza esos totales y devuelve el resultado.

Para reproducir los resultados, usa una base de prueba con los datos de `sql/ejemplos.sql`. El README tiene los pasos para prepararla y arrancar la aplicación.
