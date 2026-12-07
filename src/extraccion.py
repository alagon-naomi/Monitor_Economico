import re
from datetime import datetime, timezone
import requests

class ClienteAPIEconomica:
    """Cliente HTTP para extraer datos del Banco Mundial y tipo de cambio."""

    URL_WB = "https://api.worldbank.org/v2/country/{pais}/indicator/{indicador}"
    URL_FX = "https://open.er-api.com/v6/latest/USD"

    def __init__(self, timeout: int = 20):
        self.timeout = timeout
        # Se usa Session para reutilizar conexiones TCP y mantener headers uniformes
        self.sesion = requests.Session()
        self.sesion.headers.update({
            "User-Agent": "UNALM-LP2-ProyectoIntegrador/1.0 (uso academico)"
        })
        self.bitacora_consultas = []

    def _peticion_segura(self, url: str, params: dict = None):
        """Maneja errores de conexión, HTTP != 200, JSON inválido y respuestas vacías."""
        try:
            resp = self.sesion.get(url, params=params, timeout=self.timeout)
        except requests.RequestException as exc:
            raise RuntimeError(f"Error de conexión al consultar {url}: {exc}") from exc

        if resp.status_code != 200:
            raise RuntimeError(f"Código HTTP inesperado {resp.status_code} en {url}")

        try:
            datos = resp.json()
        except ValueError as exc:
            raise ValueError(f"La respuesta no es un JSON válido: {exc}") from exc

        if not datos:
            raise ValueError(f"Respuesta vacía desde {url}")
        return datos