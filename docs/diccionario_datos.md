# Diccionario de Datos y Transformaciones

**Archivo descrito:** `datos/datos_limpios.csv`  
**Fuentes de origen:**
* World Bank Indicators API v2 (`NY.GDP.MKTP.KD.ZG`, `FP.CPI.TOTL.ZG`, `NE.EXP.GNFS.ZS`, `NY.GDP.PCAP.CD`)
* ExchangeRate-API Open Access (`rates`)

---

## 1. Descripción de Campos

| Campo | Tipo de dato | Unidad / Formato | Fuente | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `pais_iso` | Texto (`str`) | Código ISO-3 (`PER`, `CHL`, `COL`, `ECU`) | Banco Mundial | Código estandarizado de 3 letras del país. Validado con Regex `^[A-Z]{3}$`. |
| `pais` | Texto (`str`) | Nombre del país | Banco Mundial | Nombre oficial del país con espacios normalizados mediante Regex (`r"\s+"`). |
| `anio` | Entero (`int`) | `YYYY` (2014–2025) | Banco Mundial | Año de la observación macroeconómica. Validado con Regex `^(19\|20)\d{2}$`. |
| `crecimiento_pbi_pct` | Decimal (`float`) | Porcentaje (`%`) | Banco Mundial | Variación porcentual anual del PBI real (`NY.GDP.MKTP.KD.ZG`). |
| `inflacion_pct` | Decimal (`float`) | Porcentaje (`%`) | Banco Mundial | Inflación anual medida por el índice de precios al consumidor (`FP.CPI.TOTL.ZG`). |
| `exportaciones_pct_pbi` | Decimal (`float`) | Porcentaje (`%`) | Banco Mundial | Exportaciones de bienes y servicios como porcentaje del PBI (`NE.EXP.GNFS.ZS`). |
| `pbi_per_capita_usd` | Decimal (`float`) | Dólares (`USD`) | Banco Mundial | PBI per cápita a precios actuales (`NY.GDP.PCAP.CD`). |
| `moneda` | Texto (`str`) | Código ISO-4217 (`PEN`, `CLP`, `COP`, `USD`) | Mapeo interno | Moneda oficial correspondiente al país analizado. |
| `tipo_cambio_usd` | Decimal (`float`) | Unidades por 1 USD | ExchangeRate-API | Tipo de cambio vigente al momento de la consulta respecto al dólar estadounidense. |
| `pbi_per_capita_local` | Decimal (`float`) | Moneda local | Derivado (`merge`) | Equivalente del PBI per cápita multiplicado por `tipo_cambio_usd` y redondeado a 2 decimales. |

---

## 2. Reglas de Limpieza y Transformación Aplicadas

1. **Validación con Expresiones Regulares (`re`):**
   * En extracción: se exige que `codigo_pais` cumpla `^[A-Z]{3}$` y `rango_anios` cumpla `^\d{4}:\d{4}$`.
   * En procesamiento: se filtran únicamente años válidos con `^(19|20)\d{2}$` y se normalizan espacios múltiples en nombres con `r"\s+"`.
2. **Conversión de tipos:** Se convierte `valor` a tipo numérico con `pd.to_numeric(..., errors="coerce")` y `anio` a entero (`int`).
3. **Control de nulos y duplicados:** Se descartan registros sin valor numérico (`NaN`) y se eliminan duplicados por la clave compuesta `(pais_iso, indicador_cod, anio)`.
4. **Reestructuración (`pivot_table`):** Se transforma la tabla de formato largo (un registro por indicador) a formato ancho (una columna por cada indicador y una fila por país-año).
5. **Integración (`merge`):** Se cruza la tabla histórica del Banco Mundial con las tasas de cambio vigentes utilizando `pais_iso` como llave (`how="left"`).
