import os
from contextlib import asynccontextmanager
from datetime import datetime
from pathlib import Path
from typing import Annotated, Literal

import uvicorn
from fastapi import FastAPI, HTTPException, Path as ParametroRuta, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field

from base_datos import RAIZ, conectar, preparar_base, ruta_base

Categoria = Literal["Soporte", "Acceso", "Otro"]
Prioridad = Literal["Baja", "Media", "Alta"]
Estado = Literal["Abierta", "En proceso", "Cerrada"]
IdSolicitud = Annotated[int, ParametroRuta(gt=0, le=2**63 - 1)]
SIGUIENTE_ESTADO = {"Abierta": "En proceso", "En proceso": "Cerrada"}


class NuevaSolicitud(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    asunto: str = Field(min_length=5, max_length=100)
    descripcion: str = Field(min_length=10, max_length=1000)
    categoria: Categoria
    prioridad: Prioridad


class Solicitud(NuevaSolicitud):
    id: int
    estado: Estado
    fecha_creacion: datetime


class CambioEstado(BaseModel):
    model_config = ConfigDict(extra="forbid")

    estado: Estado


class ErrorAPI(BaseModel):
    detail: str


def crear_app(ruta: Path | None = None) -> FastAPI:
    archivo_bd = ruta if ruta is not None else ruta_base()

    @asynccontextmanager
    async def inicio(_app: FastAPI):
        preparar_base(archivo_bd)
        yield

    api = FastAPI(
        title="Solicitudes internas",
        lifespan=inicio,
        responses={422: {"model": ErrorAPI, "description": "Datos inválidos"}},
    )
    error_json = {"model": ErrorAPI, "description": "JSON mal formado"}

    @api.exception_handler(RequestValidationError)
    async def entrada_invalida(_peticion: Request, error: RequestValidationError):
        primero = error.errors()[0]
        if primero["type"] == "json_invalid":
            return JSONResponse(status_code=400, content={"detail": "Envía un JSON válido."})
        mensajes = {
            "asunto": "El asunto debe tener entre 5 y 100 caracteres.",
            "descripcion": "La descripción debe tener entre 10 y 1000 caracteres.",
            "categoria": "Selecciona una categoría válida.",
            "prioridad": "Selecciona una prioridad válida.",
            "estado": "Indica un estado válido para esta operación.",
            "id": "El ID debe ser un número entero positivo válido.",
        }
        campo = primero["loc"][-1]
        return JSONResponse(status_code=422, content={"detail": mensajes.get(campo, "Revisa los datos enviados.")})

    @api.post("/solicitudes", response_model=Solicitud, status_code=201, responses={400: error_json})
    def registrar(datos: NuevaSolicitud):
        with conectar(archivo_bd) as conexion:
            fila = conexion.execute(
                """INSERT INTO solicitudes (asunto, descripcion, categoria, prioridad)
                   VALUES (?, ?, ?, ?) RETURNING *""",
                (datos.asunto, datos.descripcion, datos.categoria, datos.prioridad),
            ).fetchone()
        return dict(fila)

    @api.get("/solicitudes", response_model=list[Solicitud])
    def listar(estado: Estado | None = None):
        consulta = "SELECT * FROM solicitudes"
        parametros = ()
        if estado is not None:
            consulta += " WHERE estado = ?"
            parametros = (estado,)
        consulta += " ORDER BY fecha_creacion DESC, id DESC"
        with conectar(archivo_bd) as conexion:
            return [dict(fila) for fila in conexion.execute(consulta, parametros)]

    @api.get(
        "/solicitudes/{id}",
        response_model=Solicitud,
        responses={404: {"model": ErrorAPI, "description": "Solicitud inexistente"}},
    )
    def obtener_solicitud(id: IdSolicitud):
        with conectar(archivo_bd) as conexion:
            fila = conexion.execute("SELECT * FROM solicitudes WHERE id = ?", (id,)).fetchone()
        if fila is None:
            raise HTTPException(status_code=404, detail="La solicitud no existe.")
        return dict(fila)

    @api.patch(
        "/solicitudes/{id}/estado",
        response_model=Solicitud,
        responses={
            400: error_json,
            404: {"model": ErrorAPI, "description": "Solicitud inexistente"},
            409: {"model": ErrorAPI, "description": "Cambio de estado no permitido"},
        },
    )
    def cambiar_estado(id: IdSolicitud, cambio: CambioEstado):
        with conectar(archivo_bd) as conexion:
            fila = conexion.execute("SELECT estado FROM solicitudes WHERE id = ?", (id,)).fetchone()
            if fila is None:
                raise HTTPException(status_code=404, detail="La solicitud no existe.")

            estado_actual = fila["estado"]
            if SIGUIENTE_ESTADO.get(estado_actual) != cambio.estado:
                raise HTTPException(status_code=409, detail=f"No se permite cambiar de {estado_actual} a {cambio.estado}.")

            # Verifica el estado otra vez en la escritura, por si cambió desde la consulta.
            actualizada = conexion.execute(
                "UPDATE solicitudes SET estado = ? WHERE id = ? AND estado = ? RETURNING *",
                (cambio.estado, id, estado_actual),
            ).fetchone()
            if actualizada is None:
                raise HTTPException(status_code=409, detail="La solicitud cambió. Actualiza la lista e intenta de nuevo.")
        return dict(actualizada)

    api.mount("/", StaticFiles(directory=RAIZ / "public", html=True), name="web")
    return api


app = crear_app()

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=int(os.getenv("PORT", "3000")))
