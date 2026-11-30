import requests

from utils.config import TIMEOUT_API, URL_API
from utils.logger import obtener_logger


class ClienteAPI:
    def __init__(self, url_base=URL_API):
        self.url_base = url_base.rstrip("/")
        self.sesion = requests.Session()
        self.sesion.headers.update({"Accept": "application/json"})
        self.logger = obtener_logger("ClienteAPI")

    def _enviar(self, metodo, ruta, **kwargs):
        url = f"{self.url_base}{ruta}"
        self.logger.info("%s %s", metodo, url)
        if kwargs.get("json") is not None:
            self.logger.info("Body enviado: %s", kwargs["json"])
        respuesta = self.sesion.request(metodo, url, timeout=TIMEOUT_API, **kwargs)
        self.logger.info(
            "Respuesta %s en %.0f ms",
            respuesta.status_code,
            respuesta.elapsed.total_seconds() * 1000,
        )
        return respuesta

    def get(self, ruta, params=None):
        return self._enviar("GET", ruta, params=params)

    def post(self, ruta, datos):
        return self._enviar("POST", ruta, json=datos)

    def put(self, ruta, datos):
        return self._enviar("PUT", ruta, json=datos)

    def delete(self, ruta):
        return self._enviar("DELETE", ruta)

    def cerrar(self):
        self.sesion.close()
