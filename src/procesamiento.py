"""Módulo de procesamiento, limpieza, validación con Regex e integración de datos."""

import re
import pandas as pd


class ProcesadorEconomico:
    """Limpia, valida con Regex, integra y resume los datos económicos."""

    MONEDAS_PAIS = {
        "PER": "PEN",
        "CHL": "CLP",
        "COL": "COP",
        "ECU": "USD",
    }

    NOMBRES_INDICADORES = {
        "NY.GDP.MKTP.KD.ZG": "crecimiento_pbi_pct",
        "FP.CPI.TOTL.ZG": "inflacion_pct",
        "NE.EXP.GNFS.ZS": "exportaciones_pct_pbi",
        "NY.GDP.PCAP.CD": "pbi_per_capita_usd",
    }

    def construir_tabla_wb(self, registros_crudos: list) -> pd.DataFrame:
        """Transforma registros JSON crudos del Banco Mundial a formato tabular ancho."""
        filas = []
        for r in registros_crudos:
            filas.append({
                "pais_iso": r.get("countryiso3code", ""),
                "pais": r.get("country", {}).get("value", ""),
                "indicador_cod": r.get("indicator", {}).get("id", ""),
                "anio_texto": str(r.get("date", "")),
                "valor": r.get("value"),
            })
        df = pd.DataFrame(filas)

        # Validación de año (4 dígitos 19xx o 20xx) y normalización de espacios con Regex
        df["anio_valido"] = df["anio_texto"].str.match(r"^(19|20)\d{2}$", na=False)
        df = df[df["anio_valido"]].copy()
        df["anio"] = df["anio_texto"].astype(int)
        df["pais"] = df["pais"].apply(lambda x: re.sub(r"\s+", " ", str(x)).strip())

        # Conversión numérica y eliminación de nulos y duplicados
        df["valor"] = pd.to_numeric(df["valor"], errors="coerce")
        df = df.dropna(subset=["valor"]).drop_duplicates(
            subset=["pais_iso", "indicador_cod", "anio"]
        )

        # Pivot para que cada indicador pase a ser una columna analizable
        df["columna"] = df["indicador_cod"].map(self.NOMBRES_INDICADORES)
        df = df.dropna(subset=["columna"])
        df_ancho = df.pivot_table(
            index=["pais_iso", "pais", "anio"],
            columns="columna",
            values="valor",
        ).reset_index()
        df_ancho.columns.name = None
        return df_ancho

    def integrar_tipo_cambio(self, df_wb: pd.DataFrame, tasas_fx: dict) -> pd.DataFrame:
        """Integra la tabla histórica del Banco Mundial con los tipos de cambio vigentes."""
        tabla_fx = pd.DataFrame([
            {"pais_iso": iso, "moneda": mon, "tipo_cambio_usd": tasas_fx.get(mon)}
            for iso, mon in self.MONEDAS_PAIS.items()
        ])

        df_integrado = df_wb.merge(tabla_fx, on="pais_iso", how="left")

        # Se calcula el PBI per cápita equivalente en moneda local usando la tasa vigente
        if "pbi_per_capita_usd" in df_integrado.columns:
            df_integrado["pbi_per_capita_local"] = (
                df_integrado["pbi_per_capita_usd"] * df_integrado["tipo_cambio_usd"]
            ).round(2)

        return df_integrado.sort_values(["pais_iso", "anio"]).reset_index(drop=True)

    def generar_resumen(self, df: pd.DataFrame) -> pd.DataFrame:
        """Genera tabla de indicadores resumen promedio por país."""
        df_ordenado = df.sort_values(["pais_iso", "anio"])
        return (
            df_ordenado.groupby(["pais_iso", "pais"])
            .agg(
                anios_con_datos=("anio", "count"),
                crecimiento_pbi_prom=("crecimiento_pbi_pct", "mean"),
                inflacion_prom=("inflacion_pct", "mean"),
                exportaciones_prom=("exportaciones_pct_pbi", "mean"),
                ultimo_pbi_per_capita_usd=("pbi_per_capita_usd", "last"),
            )
            .round(2)
            .reset_index()
        )
