# Documentación de uso de inteligencia artificial

**Proyecto:** Monitor Macroeconómico y Cambiario para Agroexportación (Perú vs. Región)  
**Curso:** Lenguaje de Programación II — Grupo 5  
**Responsable:** Perez Arteaga, Rodrigo Sebastian (20250417)  
**Herramienta utilizada:** ChatGPT (OpenAI)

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
