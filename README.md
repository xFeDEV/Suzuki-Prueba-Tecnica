# Solicitudes internas

Prueba técnica para registrar, consultar y cambiar el estado de solicitudes internas. La aplicación usa Python con FastAPI, SQLite y una página en HTML, CSS y JavaScript.

## Requisitos e instalación

Necesitas Python 3.11 o superior, `pip` y SQLite 3.35 o superior en Python. `sqlite3` viene con Python, así que no hay que instalar un servidor de base de datos. Puedes ver la versión con `python -c "import sqlite3; print(sqlite3.sqlite_version)"`.

Ejecuta estos comandos desde la raíz del proyecto en Linux o macOS.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

En Windows, puedes crear el entorno con `py -m venv .venv` y activar con `.venv\Scripts\Activate.ps1` en PowerShell. A partir de ahí, los comandos con `python` son los mismos.

## Base de datos y ejecución

```bash
python base_datos.py
python app.py
```

El primer comando ejecuta `sql/esquema.sql` y carga tres ejemplos ficticios desde `sql/ejemplos.sql`. Puedes volver a ejecutarlo sin sobrescribir los registros existentes. La base queda en `data/solicitudes.db`. Al iniciar la aplicación sin cargar ejemplos, se crea la tabla vacía si hace falta.

- Interfaz en [http://127.0.0.1:3000](http://127.0.0.1:3000).
- Swagger en [http://127.0.0.1:3000/docs](http://127.0.0.1:3000/docs).

Si necesitas otro puerto o ruta de base de datos, copia `.env.example` como `.env` y ajusta `PORT` o `DB_PATH`. La aplicación funciona con los valores predeterminados sin ese archivo.

## Endpoints

| Método y ruta | Uso | Respuesta correcta |
| --- | --- | --- |
| `POST /solicitudes` | Registra `asunto`, `descripcion`, `categoria` y `prioridad`. | `201` con la solicitud en estado `Abierta`. |
| `GET /solicitudes` | Lista solicitudes. El parámetro `estado` es opcional, por ejemplo `?estado=En%20proceso`. | `200` con la lista. |
| `PATCH /solicitudes/{id}/estado` | Recibe el nuevo estado en formato `{"estado":"En proceso"}`. | `200` con la solicitud actualizada. |

Los errores se devuelven con `detail`. La API usa `400` para JSON mal formado, `422` para datos inválidos, `404` para un ID inexistente y `409` para un cambio de estado que no corresponde.

## Decisiones y limitaciones

- Elegí FastAPI por la validación de entrada y Swagger. Me permite probar los endpoints con el navegador sin configurar otro cliente.
- Usé SQLite porque el ejercicio necesita una tabla y una ejecución local sencilla. Los valores que vienen del usuario se pasan como parámetros SQL.
- La pantalla guía el cambio de estado. El servidor comprueba **Abierta → En proceso → Cerrada** antes de guardar.
- La fecha se genera en SQLite en UTC y la pantalla la muestra en la hora local del navegador.
- Esta versión es local y usa datos ficticios. Quedan fuera autenticación, asignación por persona, historial de estados y paginación.

## Pruebas y demostración

```bash
python -m unittest discover -s tests -v
```

Las cinco pruebas usan una base temporal y cubren registro, filtrado, datos inválidos, cambios de estado, ID inexistente y JSON mal formado. También se comprobó el flujo completo desde la pantalla en el navegador.

Para mostrar el flujo, registra una solicitud como «Impresora sin papel» en la categoría **Soporte**. Muéstrala en **Abierta**, pásala a **En proceso** y ciérrala. En Swagger puedes intentar devolverla a **Abierta** para ver el `409`.

## Uso de IA y documentación

Usé ChatGPT como apoyo para preparar el código de la API, la interfaz, el SQL, las pruebas y la documentación. La elección de FastAPI la hice por la facilidad de probar las rutas en Swagger. En la verificación local se revisaron el registro, el filtro, las transiciones y los errores de la API.

Consulté la documentación de FastAPI sobre [modelos de entrada](https://fastapi.tiangolo.com/tutorial/body/) y [pruebas con TestClient](https://fastapi.tiangolo.com/tutorial/testing/).
