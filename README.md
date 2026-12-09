# Monitor Macroeconómico y Cambiario para Agroexportación (Perú vs. Región)

**Universidad Nacional Agraria La Molina**   
**Curso:** Lenguaje de Programación II  
**Docente:** Denise Rosalyn Chalan Llajaruna  
**GRUPO 5**

---

## 1. Objetivo del Proyecto
Desarrollar un prototipo funcional en Python que consuma, valide e integre datos reales desde APIs públicas (Banco Mundial y ExchangeRate-API) para analizar la evolución macroeconómica y el contexto cambiario del Perú frente a países vecinos de la región (Chile, Colombia y Ecuador) durante el periodo 2014–2025.

## 2. Problemática y Usuario
* **Usuario / Organización:** Área de Inteligencia Comercial de una cooperativa agroexportadora peruana.
* **Problemática:** Las empresas agroexportadoras enfrentan volatilidad en los costos internos (inflación) y variaciones en el tipo de cambio que afectan su rentabilidad y competitividad frente a exportadores de países vecinos. Consultar estas variables manualmente en portales dispersos retrasa el análisis comparativo.
* **Decisión que apoya:** Evaluar la estabilidad macroeconómica relativa de Perú frente a Chile, Colombia y Ecuador (crecimiento del PBI, inflación, peso de las exportaciones en el PBI y paridad cambiaria vigente) para priorizar estrategias comerciales y de cobertura financiera.

## 3. Fuentes de Datos y Condiciones de Uso
1. **World Bank Indicators API v2**
   * **Endpoint base:** `https://api.worldbank.org/v2/country/{pais}/indicator/{indicador}`
   * **Indicadores consultados:** `NY.GDP.MKTP.KD.ZG` (Crecimiento PBI %), `FP.CPI.TOTL.ZG` (Inflación anual %), `NE.EXP.GNFS.ZS` (Exportaciones % PBI), `NY.GDP.PCAP.CD` (PBI per cápita USD).
   * **Autenticación:** No requiere API Key.
   * **Licencia y restricciones:** Uso abierto bajo licencia CC BY 4.0. Datos anuales sujetos a revisión oficial por el Banco Mundial.
2. **ExchangeRate-API (Open Access)**
   * **Endpoint:** `https://open.er-api.com/v6/latest/USD`
   * **Datos consultados:** Tipo de cambio vigente frente al dólar estadounidense (`PEN`, `CLP`, `COP`, `USD`).
   * **Autenticación:** No requiere API Key.
   * **Restricciones:** Actualización diaria; uso gratuito para fines académicos con atribución de fuente.

## 4. Estructura del Repositorio

```text
Proyecto_Integrador/
├── README.md                      # Documentación principal del proyecto
├── INTEGRANTES.md                 # Equipo, roles asignados y contribuciones
├── requirements.txt               # Librerías requeridas para reproducción
├── .gitignore                     # Archivos temporales ignorados por Git
├── src/
│   ├── __init__.py                # Inicializador del paquete
│   ├── extraccion.py              # Cliente HTTP con requests, manejo de errores y registro
│   ├── procesamiento.py           # Limpieza, validación Regex (re), merge y resumen
│   └── visualizacion.py           # Generación de gráficos comparativos y de tendencia
├── analisis/
│   └── analisis.ipynb             # Notebook principal ejecutable de inicio a fin
├── datos/
│   ├── datos_crudos_meta.json     # Metadatos de auditoría (fuente, fecha UTC, parámetros) y muestra
│   └── datos_limpios.csv          # Dataset integrado y validado (48 registros, 10 columnas)
├── resultados/                    # Gráficos exportados en formato PNG
└── docs/
    ├── diccionario_datos.md       # Definición de variables y transformaciones aplicadas
    ├── uso_IA.md                  # Bitácora transparente de uso de IAGen
    ├── conclusiones.md            # Hallazgos, recomendaciones y análisis crítico
    └── reporte_tecnico.md         # Arquitectura y decisiones técnicas
    └── storyboard.pdf             # Material visual para la sustentación
```

## 5. Instrucciones de Instalación y Ejecución

### Requisitos previos
* Python 3.10 o superior
* Conexión a internet para consultar las APIs públicas

### Pasos para ejecutar el proyecto
1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/alagon-naomi/Proyecto_Integrador.git
   cd Proyecto_Integrador
   ```
2. **Crear y activar un entorno virtual (recomendado):**
   ```bash
   python -m venv .venv
   # En Windows PowerShell:
   .venv\Scripts\Activate.ps1
   # En Linux / macOS:
   source .venv/bin/activate
   ```
3. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Ejecutar el análisis:**  
    Abrir `analisis/analisis.ipynb` en Jupyter Notebook, JupyterLab o VS Code y ejecutar todas las celdas en orden (**Run All**).


## 6. Resultados Principales - Consulta 07/12/2026
* **Dataset integrado:** Se consolidaron **48 registros anuales válidos** (12 años por país, 2014–2025) con 10 columnas y 0 valores faltantes en las variables principales, integrados con los tipos de cambio vigentes (`PEN`: 3.48, `CLP`: 1030.86, `COP`: 3528.28, `USD`: 1.00).
* **Indicadores promedio (2014–2025):**
  * **Perú:** Crecimiento PBI `2.52%`, inflación `3.48%`, exportaciones `25.63%` del PBI, PBI per cápita 2025 de `$9,684.41 USD`.
  * **Chile:** Mayor apertura exportadora (`31.07%` del PBI) y mayor PBI per cápita 2025 (`$17,994.59 USD`), con inflación promedio de `4.61%`.
  * **Colombia:** Mayor crecimiento promedio (`2.71%`), pero también mayor inflación promedio (`5.51%`) y menor peso exportador (`16.07%` del PBI).
  * **Ecuador:** Menor inflación promedio (`1.46%`) al ser economía dolarizada, con crecimiento promedio de `1.71%`.

## 7. Limitaciones
* **Periodicidad heterogénea:** Los indicadores del Banco Mundial son anuales, mientras que ExchangeRate-API entrega una fotografía cambiaria puntual del día de la consulta.
* **Nivel de agregación:** Los indicadores macroeconómicos reflejan el comportamiento agregado nacional y no desagregan el desempeño específico de un subsector agrícola o cultivo particular.
* **Dependencia de red:** La extracción en vivo requiere disponibilidad de los servidores externos; ante fallos de conexión, el sistema detiene la carga y reporta el error HTTP correspondiente.

## 8. Equipo de Trabajo - Grupo 5

| Integrante | Código | Usuario | Rol |
| :--- | :--- | :--- | :--- |
| Alagon Vicente, Naomi Aracely | 20250379 |`alagon-naomi`| Líder e integrador |
| García Rosell Lara, Flavio César | 20250403 | `fcgrl`| Responsable de datos |
| Meneses Miguel, Melany Margot | 20250412 | `Mel21-m` | Analista Python |
| Perez Arteaga, Rodrigo Sebastian | 20250417 | `Ch1ckenlittle` | Documentación e IA |

Detalle de ramas y responsabilidades en [INTEGRANTES.md](INTEGRANTES.md).
