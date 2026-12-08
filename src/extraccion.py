import re
from datetime import datetime, timezone
import requests

class ClienteAPIEconomica:
    """Cliente HTTP para extraer datos del Banco Mundial y tipo de cambio."""

    URL_WB = "https://api.worldbank.org/v2/country/{pais}/indicator/{indicador}"
    URL_FX = "https://open.er-api.com/v6/latest/USD"

    def __init__(self, timeout: int = 20):
        self.timeout = timeout
        
        self.sesion = requests.Session()
        self.sesion.headers.update({
            "User-Agent": "UNALM-LP2-ProyectoIntegrador/1.0 (uso academico)"
        })
        self.bitacora_consultas = []
        
    def _registrar_consulta(self, fuente: str, url: str, params: dict, restricciones: str):
        """Guarda auditoría de fuente, fecha UTC, parámetros y restricciones de uso."""
        self.bitacora_consultas.append({
            "fuente": fuente,
            "url": url,
            "parametros": params,
            "fecha_consulta_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "restricciones": restricciones,
        })
        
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
    
    def obtener_indicador_wb(self, codigo_pais: str, indicador: str, rango_anios: str = "2014:2025") -> list:
        """Consulta un indicador anual del Banco Mundial validando parámetros con Regex."""
        if not re.fullmatch(r"[A-Z]{3}", codigo_pais):
            raise ValueError(
                f"Parámetro inválido: código de país '{codigo_pais}' debe tener 3 letras mayúsculas."
            )
        if not re.fullmatch(r"\d{4}:\d{4}", rango_anios):
            raise ValueError(
                f"Parámetro inválido: rango '{rango_anios}' debe tener formato YYYY:YYYY."
            )

        url = self.URL_WB.format(pais=codigo_pais, indicador=indicador)
        params = {"format": "json", "date": rango_anios, "per_page": 100}
        self._registrar_consulta(
            fuente="World Bank API v2",
            url=url,
            params=params,
            restricciones="Uso abierto CC BY 4.0; datos anuales sujetos a revisión oficial.",
        )

        datos = self._peticion_segura(url, params=params)

        if not isinstance(datos, list) or len(datos) < 2 or not isinstance(datos[1], list):
            raise ValueError(
                f"Estructura inesperada en respuesta del Banco Mundial para {codigo_pais}/{indicador}"
            )

        return datos[1]

    def obtener_tipos_cambio(self) -> dict:
        """Consulta las tasas de cambio vigentes respecto al USD."""
        self._registrar_consulta(
            fuente="ExchangeRate-API (Open Access)",
            url=self.URL_FX,
            params={},
            restricciones="Actualización diaria; uso gratuito sin clave con atribución.",
        )
        datos = self._peticion_segura(self.URL_FX)

        if datos.get("result") != "success" or "rates" not in datos:
            raise ValueError("Estructura inesperada en ExchangeRate-API (falta 'rates').")

        return datos["rates"]
