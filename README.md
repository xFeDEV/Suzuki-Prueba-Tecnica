# Solicitudes internas

Esta es mi solución para la prueba de Suzuki. La idea es que el equipo pueda registrar lo que le reportan y ver qué sigue pendiente. Elegí FastAPI porque puedo probar las rutas desde Swagger. Usé SQLite para guardar los datos en un archivo local y JavaScript para conectar la pantalla con la API.

## Cómo correr el proyecto

Las pruebas se ejecutaron con Python 3.12. Los requisitos son Python 3.11 o superior, `pip` y SQLite 3.35 o superior. En Linux o macOS, abre una terminal en la carpeta del proyecto y ejecuta lo siguiente.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python base_datos.py
python app.py
```

En Windows, crea el entorno con `py -m venv .venv` y actívalo con `.venv\Scripts\Activate.ps1` desde PowerShell. Los tres comandos con `python` son los mismos.

`base_datos.py` crea `data/solicitudes.db` con `sql/esquema.sql` y agrega tres reportes ficticios desde `sql/ejemplos.sql`. `app.py` levanta la aplicación. Puedes abrir la [pantalla](http://127.0.0.1:3000) o probar las rutas en [Swagger](http://127.0.0.1:3000/docs).

Para cambiar el puerto o la ubicación de la base, copia `.env.example` como `.env` y ajusta `PORT` o `DB_PATH`.

## Rutas de la API

| Ruta | Qué hace | Respuesta |
| --- | --- | --- |
| `POST /solicitudes` | Recibe `asunto`, `descripcion`, `categoria` y `prioridad`. | `201`. La solicitud queda `Abierta`. |
| `GET /solicitudes` | Lista los reportes. Puedes filtrar con `?estado=En%20proceso`. | `200` con la lista. |
| `PATCH /solicitudes/{id}/estado` | Avanza el estado del reporte. Recibe un JSON como `{"estado":"En proceso"}`. | `200` con la solicitud actualizada. |

Si ocurre un error, `detail` explica qué pasó. Uso `400` para JSON mal formado, `422` para campos inválidos, `404` para un ID que no existe y `409` si el cambio de estado no está permitido.

La API valida los datos antes de guardarlos y los pasa como parámetros a SQLite. Los cambios de estado siguen el orden **Abierta → En proceso → Cerrada**. La API comprueba cada paso antes de guardarlo.

## Cómo probar el flujo

Registra «Impresora sin papel» como solicitud de **Soporte**, pásala a **En proceso** y ciérrala. Al filtrar por **Cerrada** debería aparecer en la lista. Si intentas volverla a **Abierta** desde Swagger, la API responde `409`.

También puedes ejecutar las cinco pruebas automatizadas. Usan una base temporal.

```bash
python -m unittest discover -s tests -v
```

## Alcance y apoyo utilizado

La demo es local y guarda el estado actual de cada solicitud. Para una versión de uso diario quedarían pendientes los permisos de usuario, la asignación de solicitudes, el historial de cambios y la paginación.

Me apoyé en ChatGPT para armar la API, la pantalla, el SQL, las pruebas y los documentos. La revisión local cubrió la validación de datos, el filtro y los cambios de estado con pruebas de la API y una prueba del flujo completo en el navegador. Consulté las guías de FastAPI sobre [modelos de entrada](https://fastapi.tiangolo.com/tutorial/body/) y [pruebas con TestClient](https://fastapi.tiangolo.com/tutorial/testing/).
