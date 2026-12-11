from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
import unittest

from fastapi.testclient import TestClient

from app import crear_app


class PruebasSolicitudes(unittest.TestCase):
    def setUp(self):
        carpeta = self.enterContext(TemporaryDirectory())
        self.ruta_bd = Path(carpeta) / "pruebas.db"
        app = crear_app(self.ruta_bd)
        self.cliente = self.enterContext(TestClient(app))
        self.datos = {
            "asunto": "Impresora sin papel",
            "descripcion": "La impresora de recepción se quedó sin papel.",
            "categoria": "Soporte",
            "prioridad": "Media",
        }

    def test_registro_y_filtro(self):
        respuesta = self.cliente.post("/solicitudes", json={**self.datos, "asunto": "  Impresora sin papel  "})
        self.assertEqual(respuesta.status_code, 201)
        solicitud = respuesta.json()
        self.assertEqual(solicitud["asunto"], self.datos["asunto"])
        self.assertEqual(solicitud["estado"], "Abierta")
        self.assertTrue(solicitud["fecha_creacion"].endswith("Z"))
        self.assertEqual(self.cliente.get("/solicitudes", params={"estado": "Abierta"}).json(), [solicitud])
        self.assertEqual(self.cliente.get("/solicitudes", params={"estado": "Cerrada"}).json(), [])

    def test_ordenar_por_fecha(self):
        anterior = self.cliente.post("/solicitudes", json=self.datos).json()
        reciente = self.cliente.post("/solicitudes", json={**self.datos, "asunto": "Teclado sin conexión"}).json()
        with sqlite3.connect(self.ruta_bd) as conexion:
            conexion.executemany(
                "UPDATE solicitudes SET fecha_creacion = ? WHERE id = ?",
                (
                    ("2026-01-01T10:00:00Z", anterior["id"]),
                    ("2026-01-02T10:00:00Z", reciente["id"]),
                ),
            )

        descendente = self.cliente.get("/solicitudes", params={"orden": "fecha"}).json()
        ascendente = self.cliente.get("/solicitudes", params={"orden": "fecha_asc"}).json()
        self.assertEqual([fila["id"] for fila in descendente], [reciente["id"], anterior["id"]])
        self.assertEqual([fila["id"] for fila in ascendente], [anterior["id"], reciente["id"]])

    def test_datos_invalidos_no_crean_filas(self):
        casos = {
            "asunto": "  abc  ",
            "descripcion": "x" * 1001,
            "categoria": "Urgente",
            "prioridad": "Normal",
            "estado": "Cerrada",
        }
        for campo, valor in casos.items():
            with self.subTest(campo=campo):
                respuesta = self.cliente.post("/solicitudes", json={**self.datos, campo: valor})
                self.assertEqual(respuesta.status_code, 422)
        self.assertEqual(self.cliente.get("/solicitudes").json(), [])

    def test_la_solicitud_solo_avanza_un_estado_a_la_vez(self):
        solicitud = self.cliente.post("/solicitudes", json=self.datos).json()
        url = f"/solicitudes/{solicitud['id']}/estado"
        for estado, codigo in (
            ("Cerrada", 409),
            ("En proceso", 200),
            ("Abierta", 409),
            ("Cerrada", 200),
            ("En proceso", 409),
        ):
            with self.subTest(estado=estado, codigo=codigo):
                self.assertEqual(self.cliente.patch(url, json={"estado": estado}).status_code, codigo)
        cerradas = self.cliente.get("/solicitudes", params={"estado": "Cerrada"}).json()
        self.assertEqual(cerradas, [{**solicitud, "estado": "Cerrada"}])

    def test_id_inexistente(self):
        respuesta = self.cliente.patch("/solicitudes/777/estado", json={"estado": "En proceso"})
        self.assertEqual(respuesta.status_code, 404)

    def test_json_y_filtro_invalidos(self):
        error = self.cliente.post("/solicitudes", content="{", headers={"Content-Type": "application/json"})
        self.assertEqual(error.status_code, 400)
        self.assertEqual(self.cliente.get("/solicitudes", params={"estado": "Pendiente"}).status_code, 422)


if __name__ == "__main__":
    unittest.main()
