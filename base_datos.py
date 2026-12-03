import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path

from dotenv import load_dotenv

RAIZ = Path(__file__).resolve().parent
load_dotenv(RAIZ / ".env")


def ruta_base() -> Path:
    return RAIZ / os.getenv("DB_PATH", "data/solicitudes.db")


@contextmanager
def conectar(ruta: Path):
    conexion = sqlite3.connect(ruta)
    conexion.row_factory = sqlite3.Row
    try:
        with conexion:
            yield conexion
    finally:
        conexion.close()


def preparar_base(ruta: Path, incluir_ejemplos: bool = False) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    archivos_sql = RAIZ / "sql"
    with conectar(ruta) as conexion:
        conexion.executescript((archivos_sql / "esquema.sql").read_text(encoding="utf-8"))
        if incluir_ejemplos:
            conexion.executescript((archivos_sql / "ejemplos.sql").read_text(encoding="utf-8"))


if __name__ == "__main__":
    ruta = ruta_base()
    preparar_base(ruta, incluir_ejemplos=True)
    print(f"Base de datos preparada en {ruta}")
