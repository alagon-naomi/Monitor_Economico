# Reporte Técnico Breve

**Proyecto:** Monitor Macroeconómico y Cambiario para Agroexportación (Perú vs. Región)  
**Fecha de extracción verificada:** 2026-12-07T22:14:33+00:00  

---

## 1. Arquitectura de la Solución
El prototipo se diseñó bajo separación de responsabilidades en el paquete `src/`:
* **`src/extraccion.py` (`ClienteAPIEconomica`):** Centraliza las solicitudes HTTP con `requests.Session()`, asigna un `User-Agent` académico, valida entradas con expresiones regulares (`^[A-Z]{3}$` y `^\d{4}:\d{4}$`) y captura cinco tipos de fallos: error de conexión, código HTTP distinto de `200`, JSON inválido, respuesta vacía y estructura inesperada. Registra cada consulta en `bitacora_consultas`.
* **`src/procesamiento.py` (`ProcesadorEconomico`):** Convierte las respuestas JSON en un `DataFrame` de `pandas`, filtra años válidos mediante Regex (`^(19|20)\d{2}$`), normaliza nombres con `r"\s+"`, convierte valores numéricos con coerción, elimina duplicados y reestructura los indicadores mediante `pivot_table`. Posteriormente realiza un `merge` izquierdo (`how="left"`) con las tasas de cambio vigentes.
* **`src/visualizacion.py`:** Genera tres visualizaciones con `matplotlib` (líneas, barras y dispersión) exportadas en alta resolución a `resultados/`.
* **`analisis/analisis.ipynb`:** Orquesta la ejecución de punta a punta, audita valores nulos y duplicados, muestra la tabla resumen y presenta las interpretaciones vinculadas al negocio.

## 2. Decisiones Técnicas Relevantes
1. **Uso de `requests.Session()`:** Permite reutilizar conexiones TCP entre las 16 consultas consecutivas al Banco Mundial y mantener encabezados uniformes.
2. **Formato ancho (`pivot_table`):** Facilita comparar directamente las cuatro variables por país y año, y habilita el cálculo derivado `pbi_per_capita_local`.
3. **Exportación CSV con `utf-8-sig`:** Garantiza compatibilidad directa con Microsoft Excel en Windows para conservar tildes y caracteres especiales.
4. **Respaldo de metadatos (`datos_crudos_meta.json`):** Asegura trazabilidad completa al guardar URL, parámetros, restricciones y fecha UTC exacta de cada llamada.

## 3. Conclusiones Basadas en Datos
1. **Inflación:** Entre 2014 y 2025, Perú registró una inflación promedio anual de 3.48%, inferior a Chile (4.61%) y Colombia (5.51%), aunque superior a Ecuador (1.46%). Esto representa un contexto de precios relativamente favorable para las empresas peruanas.

2. **Crecimiento económico:** Perú alcanzó un crecimiento promedio del PBI de 2.52%, por debajo de Colombia (2.71%), pero superior a Chile (2.07%) y Ecuador (1.71%).

3. **Participación de las exportaciones:** Las exportaciones peruanas representaron en promedio el 25.63% del PBI, superando a Colombia (16.07%), aunque por debajo de Chile (31.07%).

4. **PBI per cápita:** En 2025, Perú registró un PBI per cápita de 9,684.41 USD, superando a Colombia y Ecuador, pero manteniéndose por debajo de Chile.

5. **Utilidad del prototipo:** La integración de ambas APIs permite disponer de información económica organizada y comparable, facilitando el análisis del entorno regional para las empresas agroexportadoras.

## 4. Limitaciones del Estudio
- Los indicadores del Banco Mundial tienen frecuencia anual, mientras que ExchangeRate-API proporciona el tipo de cambio vigente al momento de la consulta.
- La conversión del PBI per cápita a moneda local utiliza una tasa de cambio actual, no histórica.
- Los indicadores macroeconómicos no representan exclusivamente al sector agroexportador.
- La relación entre inflación y crecimiento económico no implica necesariamente causalidad.

## 5. Recomendaciones para la Organización
- Utilizar el monitor como herramienta de apoyo para evaluar las condiciones económicas de los mercados regionales.
- Actualizar periódicamente los indicadores y registrar las tasas de cambio para construir una serie histórica.
- Incorporar en futuras versiones indicadores específicos del sector agrícola, precios FOB y variables agroclimáticas.
- Complementar el análisis con información sobre costos logísticos y comerciales antes de tomar decisiones empresariales.