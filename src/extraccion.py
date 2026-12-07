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
