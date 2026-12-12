# Documentación de uso de inteligencia artificial

**Proyecto:** Monitor Macroeconómico y Cambiario para Agroexportación (Perú vs. Región)  
**Curso:** Lenguaje de Programación II — Grupo 5  
**Responsable:** Perez Arteaga, Rodrigo Sebastian (20250417)  
**Herramienta utilizada:** ChatGPT (OpenAI) y Antigravity / Gemini (Google).

## Registro de consultas y aportes

Las consultas se presentan de manera resumida y se organizan según los componentes del proyecto en los que se utilizó la inteligencia artificial.

### Planteamiento del proyecto

**Consulta:** Analizar las indicaciones del proyecto integrador y desarrollar una propuesta a partir del tema y la estructura planteados por el grupo, con un nivel de complejidad adecuado al curso.

**Aporte:** La IA ayudó a elaborar un borrador inicial del proyecto, organizar sus objetivos, delimitar el análisis económico regional y estructurar el código en módulos de extracción, procesamiento y visualización. Se mantuvo la comparación entre Perú, Chile, Colombia y Ecuador y la utilización de dos fuentes de información.

### Extracción y almacenamiento de datos

**Consulta:** Revisar la obtención y el almacenamiento de los indicadores económicos provenientes del Banco Mundial y de la información cambiaria.

**Aporte:** Se consideró utilizar `requests` para consultar las APIs, trabajar con respuestas JSON y almacenar los resultados en archivos que pudieran consultarse posteriormente. También se evaluó SQLite como alternativa, aunque la implementación final utiliza archivos CSV y JSON.

En `src/extraccion.py` se observa el uso de una sesión HTTP, un tiempo de espera de 20 segundos y controles de errores de conexión, códigos HTTP distintos de 200, respuestas vacías, JSON inválido y estructuras inesperadas. Asimismo, se registran las fuentes, parámetros, fechas de consulta y condiciones de uso.

### Procesamiento e integración

Como parte de la revisión de la implementación, se analizó cómo transformar las respuestas de las APIs en una tabla útil para comparar los países.

El módulo `src/procesamiento.py` utiliza pandas para convertir los valores a formato numérico, eliminar registros nulos y duplicados, y transformar los indicadores en columnas mediante `pivot_table`. Las expresiones regulares permiten validar los años y normalizar los nombres de los países. La integración de la información histórica con el tipo de cambio se realiza mediante `merge`, utilizando el código ISO del país.

La IA ayudó a identificar una consideración metodológica: las tasas de cambio corresponden a la fecha de consulta y no a cada año del periodo histórico. Por tanto, el PBI per cápita expresado en moneda local representa una equivalencia a la tasa consultada y no una conversión histórica.

### Análisis y visualización

Se revisó la correspondencia entre los gráficos del repositorio y la problemática del proyecto. El gráfico de líneas permite observar la evolución anual de la inflación; el gráfico de barras compara el peso promedio de las exportaciones en el PBI; y el gráfico de dispersión permite explorar la relación entre inflación y crecimiento económico.

La revisión con IA permitió precisar que el indicador de exportaciones representa bienes y servicios en general, no exclusivamente productos agrícolas. Por ello, los resultados sirven como contexto macroeconómico para la agroexportación, pero no permiten medir directamente su desempeño.
### Uso complementario de Antigravity y Gemini

Según la bitácora compartida por el equipo, también se utilizaron Antigravity y Gemini como herramientas de asistencia en la programación y documentación del proyecto.

**Consulta:** Evaluar alternativas para la organización modular del código, el manejo de errores en las solicitudes HTTP y la validación de datos mediante expresiones regulares.

**Aporte:** Se propuso organizar el código en clases y funciones independientes, facilitando la extracción, el procesamiento y la visualización de los indicadores económicos. También se plantearon mecanismos de validación de parámetros y respuestas de las APIs.

Estas herramientas también contribuyeron a la elaboración del diccionario de datos, permitiendo organizar la descripción de las variables, sus tipos de datos, unidades de medida y reglas de transformación.

Las propuestas fueron contrastadas con la implementación final del proyecto y complementaron el trabajo realizado con ChatGPT.
## Decisiones y modificaciones

| Propuesta o aspecto evaluado | Decisión final |
| --- | --- |
| Utilizar el Banco Mundial y ExchangeRate-API. | Se mantuvieron ambas fuentes. |
| Comparar cuatro países de la región. | Se mantuvieron Perú, Chile, Colombia y Ecuador. |
| Analizar el periodo 2010–2025. | Se modificó el alcance a 2014–2025. |
| Emplear un indicador de exportaciones de alimentos. | Se utilizó el indicador de exportaciones de bienes y servicios como porcentaje del PBI. |
| Incorporar una base de datos SQLite. | Se optó por conservar los resultados en CSV y JSON. |
| Separar las responsabilidades del código. | Se mantuvo la organización en módulos y un notebook de análisis. |

## Verificación de la información

La documentación fue contrastada mediante una revisión asistida por IA del código fuente, el notebook y los archivos incluidos en el repositorio. Se recalcularon los indicadores descriptivos a partir de `datos/datos_limpios.csv` y se revisó el registro de consultas de `datos/datos_crudos_meta.json`.

| Comprobación | Resultado |
| --- | --- |
| Dimensiones de la tabla final | 48 filas y 10 columnas |
| Observaciones por país | 12 |
| Valores nulos en la tabla final | 0 |
| Registros duplicados por país y año | 0 |
| Consultas registradas | 17 |
| Correlación entre inflación y crecimiento del PBI | 0,136 |

La correlación obtenida es positiva débil y no demuestra una relación causal. También se identificó que el notebook conserva tasas de cambio diferentes de las almacenadas en el CSV, por lo que conviene sincronizar las salidas al ejecutar nuevamente el análisis. La revisión se efectuó sobre los archivos disponibles, sin realizar nuevas consultas a las APIs.
## Reflexión sobre el uso de IA

La inteligencia artificial facilitó la elaboración de la propuesta, la generación de un borrador amplio, la evaluación de alternativas de implementación y la revisión de los resultados. Su aporte permitió organizar y documentar el trabajo, aunque fue necesario contrastar la propuesta inicial con las características del prototipo final.

El uso de IA no garantiza por sí mismo que el código sea correcto ni que las interpretaciones sean válidas. La comprensión de los módulos, la revisión de los datos, las decisiones finales y la sustentación del proyecto son responsabilidad de los integrantes del grupo.
