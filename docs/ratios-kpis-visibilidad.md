# Ratios y KPIs de visibilidad y posicionamiento de marcas en LLMs

La medición de visibilidad y posicionamiento de marca en LLMs está todavía poco estandarizada, pero ya existe un conjunto de KPIs emergentes que muchas consultoras y herramientas empiezan a usar de forma recurrente (menciones, share of voice, contexto de mención, relevancia semántica, etc.).[web:1][web:5][web:8][web:10] No hay un “estándar ISO” aún, pero sí familias de ratios que se repiten y pueden considerarse ampliamente aceptadas por la práctica de mercado.[web:1][web:4][web:10]

## 1. Marco general de medición en LLMs

Los LLMs funcionan como “motores de respuesta generativa”, por lo que los KPIs tradicionales de SEO (impresiones, clics, ranking) se quedan cortos y se complementan con nuevas métricas centradas en aparición en respuestas, contexto y relevancia semántica.[web:1][web:4][web:10] Se habla cada vez más de **Generative Engine Optimization (GEO)**, que propone medir visibilidad en interfaces como ChatGPT, Gemini, Perplexity o Claude de forma sistemática.[web:1][web:9][web:10]

Para una marca o institución, estos indicadores impactan principalmente en:
- Descubrimiento: estar o no presente en respuestas de categoría (“mejores universidades de X”, “mejores bancos para PYMEs”).[web:2][web:5][web:8]
- Consideración: cómo se posiciona la marca frente a competidores cuando el usuario pide comparaciones o recomendaciones.[web:2][web:5]
- Confianza y reputación: tono y contexto de las menciones, así como la coherencia de la información generada.[web:5][web:8]

## 2. KPIs de visibilidad básica de marca

Estos KPIs miden cuánto aparece la marca cuando debería aparecer. Se basan normalmente en un “set” de prompts recurrentes (15‑20 o más consultas clave por marca y categoría) sistemáticamente lanzados en varios LLMs.[web:2][web:5][web:8]

### 2.1. Brand Mention Rate / Brand Density

- Definición: porcentaje de prompts relevantes en los que aparece la marca al menos una vez en la respuesta del LLM.[web:2][web:5][web:8]
- Fórmula orientativa:  
  \(\text{Brand Density} = \frac{\text{# de prompts en los que aparece la marca}}{\text{# total de prompts relevantes}} \times 100\)[web:2]
- Grado de aceptación:
  - Es uno de los indicadores más citados en guías de tracking de visibilidad en ChatGPT y otros LLMs, y se suele denominar brand density, visibility rate o share of presence.[web:2][web:5][web:8][web:10]
  - Puede considerarse **ampliamente** aceptado como métrica de primera capa para visibilidad.
- Impacto para la marca:
  - Alta densidad indica que la marca forma parte del “mapa mental” del modelo para esa categoría, lo que aumenta probabilidad de ser recomendada.[web:2][web:5]
  - Una densidad baja o nula en consultas de alta intención (por ejemplo, “mejor software para [problema]”) apunta a pérdida de cuota de voz y de demanda capturada por competidores.[web:2][web:5]

### 2.2. Silence Rate

- Definición: porcentaje de prompts relevantes donde la marca no aparece en absoluto.[web:2]
- Fórmula:  
  \(\text{Silence Rate} = 100 - \text{Brand Density}\)[web:2]
- Grado de aceptación:
  - Es el “reverse KPI” de la densidad de marca y suele mencionarse explícitamente en metodologías prácticas de medición en LLMs.[web:2][web:8]
  - Se puede considerar **aceptado de facto** como indicador de riesgo u oportunidad perdida.
- Impacto para la marca:
  - Un silencio alto en queries de intención transaccional es un red flag: la marca ni siquiera compite en la conversación.[web:2][web:5]
  - En instituciones (universidades, administraciones), un alto silencio en consultas informativas críticas puede dañar autoridad percibida y confianza.[web:5][web:8]

### 2.3. Share of Voice en LLMs

- Definición: porcentaje relativo de menciones de la marca frente a competidores cuando el LLM responde a un set de prompts de categoría.[web:5][web:8]
- Uso: similar al share of voice clásico en buscadores, pero aplicado a respuestas generativas.[web:5][web:10]
- Grado de aceptación:
  - El concepto de share of voice está consolidado en marketing; su traslación a entornos de AI search es frecuente en consultoras y herramientas especializadas.[web:5][web:8][web:10]
  - Puede considerarse **ampliamente** aceptado conceptualmente, aunque con distintas implementaciones técnicas.
- Impacto para la marca:
  - Alta cuota en LLMs indica que la marca captura gran parte de la “conversación algorítmica” de la categoría, lo que puede traducirse en más leads indirectos, incluso con zero‑click.[web:4][web:5][web:10]
  - En el ámbito institucional, incrementa la probabilidad de que la organización sea la referencia recomendada para información o servicios específicos.[web:5]

## 3. KPIs de contexto y posicionamiento de la mención

No basta con aparecer; es clave **cómo** y **en qué rol** aparece la marca. Estas métricas añaden una capa cualitativa que muchas herramientas ya intentan cuantificar.[web:5][web:8]

### 3.1. Mention Context & Positioning Score

- Definición: evaluación de si la marca se menciona como líder, alternativa, opción de nicho o simple “footnote” en las respuestas del LLM.[web:5]
- Implementación habitual:
  - Clasificación manual o asistida por IA del rol de la marca en cada respuesta: líder principal, top‑3, alternativa marginal, advertencia/negativa, etc.[web:5][web:8]
  - Asignación de un score agregado por marca y por tipo de query.
- Grado de aceptación:
  - “Mention context and positioning” aparece repetidamente como dimensión clave en guías de medición de visibilidad en ChatGPT y otros modelos.[web:5][web:8]
  - Todavía no hay una escala única estándar, pero el uso de esta dimensión es **ampliamente** aceptado.
- Impacto:
  - Una marca mencionada recurrentemente como “líder” o “recomendación principal” gana autoridad implícita y puede capturar intención de compra incluso sin clics.[web:5][web:10]
  - Menciones negativas o advertencias disminuyen confianza y pueden anticipar crisis de reputación amplificada por LLMs.[web:5][web:8]

### 3.2. Sentiment / Tone of AI Mentions

- Definición: análisis de tono (positivo, neutro, negativo) asociado a las menciones de la marca en respuestas generadas.[web:5][web:8]
- Conexión con métricas clásicas:
  - Se alinea con user sentiment y feedback score que algunos marcos GEO incluyen para medir confianza y percepción en entornos de IA.[web:1]
- Grado de aceptación:
  - El análisis de sentimiento es estándar en social listening; su uso en AI search está emergiendo pero ya se incluye en varias herramientas de monitorización de LLMs.[web:5][web:8]
  - Puede considerarse **ampliamente** aceptado como dimensión a medir, aunque no haya un KPI único.
- Impacto:
  - Crítico para marcas reguladas o instituciones, donde un tono negativo persistente puede afectar confianza en servicios o información.[web:5]
  - Ayuda a priorizar acciones de corrección de datos y contenidos (por ejemplo, actualizar FAQs, guías oficiales) para cambiar narrativas erróneas en los modelos.[web:1][web:4]

### 3.3. Category Association Strength

- Definición: grado en que el LLM posiciona la marca dentro de la categoría objetivo correcta (por ejemplo, “banco digital para PYMEs”, “universidad online en Europa”) frente a categorías adyacentes o irrelevantes.[web:5]
- Medición:
  - Se revisa si, ante consultas genéricas de categoría, el modelo ubica la marca en el sector/uso correcto.[web:5]
- Grado de aceptación:
  - Usado en análisis de “competitive landscape mapping” y share capture a lo largo del funnel.[web:5]
  - Métrica emergente pero con fuerte lógica estratégica, cada vez más citada.
- Impacto:
  - Una asociación débil o incorrecta implica pérdida de tráfico cualificado y confusión de posicionamiento de marca.[web:5]
  - Para instituciones, una mala categorización puede desviar consultas hacia entidades no oficiales o menos rigurosas.[web:5]

## 4. KPIs de rendimiento GEO y relevancia semántica

Aquí se conectan métricas de visibilidad con la calidad y “compatibilidad” del contenido de la marca con la forma en que los LLMs entienden el mundo.

### 4.1. AI‑Generated Visibility Rate (AIGVR) y métricas GEO

- Definición: indicadores propuestos en marcos de Generative Engine Optimization para medir qué porcentaje de consultas relevantes generan respuestas donde el contenido de la marca es usado o citado de forma efectiva.[web:1][web:9]
- Componentes habituales:
  - AI‑Generated Visibility Rate (presencia en respuestas generativas).[web:1]
  - Conversational Engagement Rate (interacción o continuidad de consulta en interfaces conversacionales).[web:1]
  - Semantic Relevance Score (grado de relevancia semántica del contenido frente a las consultas objetivo).[web:1][web:10]
- Grado de aceptación:
  - Son propuestas formales de actores especializados en GEO, pero todavía no están estandarizadas en toda la industria.[web:1][web:9]
  - Puede decirse que son **emergentes** y ganan tracción, en línea con la evolución de SEO hacia AI search.[web:4][web:10]
- Impacto:
  - Permiten priorizar contenidos que realmente “entran” en las respuestas de IA, no solo los que posicionan en SERPs tradicionales.[web:1][web:9][web:10]
  - Ayudan a justificar inversiones en actualización de contenidos, datos estructurados y documentación técnica.[web:1][web:4]

### 4.2. Embedding Relevance Score y Chunk Retrieval Frequency

- Definiciones:[web:10]
  - **Embedding Relevance Score**: mide cuán cerca están, en el espacio vectorial, los contenidos de la marca del significado de las consultas de usuario.
  - **Chunk Retrieval Frequency**: frecuencia con la que fragmentos (chunks) de tu contenido son recuperados para construir respuestas de IA.
- Grado de aceptación:
  - Estos conceptos se apoyan en prácticas de búsqueda semántica y RAG (retrieval‑augmented generation), ya extendidas en producto y búsqueda.[web:3][web:9][web:10]
  - En AI SEO ya se consideran métricas clave en marcos avanzados, aunque sobre todo entre equipos técnicos.[web:9][web:10]
- Impacto:
  - Un embedding score alto indica que el contenido está alineado con la forma en que los modelos codifican el tema, lo que aumenta probabilidades de ser usado en respuestas.[web:10]
  - Una alta chunk retrieval frequency evidencia que la marca actúa como fuente “canónica” para ciertos temas, reforzando autoridad.[web:9][web:10]

### 4.3. On‑Topic Rate y métricas de relevancia

- Definición: porcentaje de resultados o respuestas que son relevantes (on‑topic) para una consulta dada según evaluación semántica.[web:3]
- Contexto:
  - Surge de la evaluación de buscadores semánticos, pero la metodología (test sets, nDCG, MAP, etc.) se ha extendido a evaluar sistemas generativos.[web:3]
- Grado de aceptación:
  - Métricas de relevancia como MAP y nDCG son **estándares** consolidados en evaluación de motores de búsqueda.[web:3]
  - Su adaptación a LLMs es un área activa de investigación y se considera una buena práctica para medir calidad de respuesta.[web:3][web:9]
- Impacto:
  - Para una marca, un alto on‑topic rate sobre temas donde quiere ser referencia indica fuerte alineación entre contenidos publicados, estructura de datos y generación de respuestas.[web:3][web:9]
  - Permite detectar lagunas temáticas donde el modelo responde con información de terceros o de baja calidad.[web:3][web:9]

## 5. KPIs de negocio y funnel en entornos AI search

Aunque los LLMs reducen clics directos, sigue siendo necesario conectar visibilidad con resultados de negocio.[web:4][web:7][web:10]

### 5.1. Zero‑Click Impact y CTR contextualizado

- Observación: en entornos con respuestas directas, los clics pueden bajar mientras las impresiones o visibilidad aumentan.[web:4][web:10]
- Adaptación:
  - Se recomienda contextualizar CTR con la presencia en módulos generativos y considerar métricas específicas de zero‑click impact (beneficio de aparecer aunque el usuario no haga clic).[web:4][web:10]
- Grado de aceptación:
  - La idea de “nuevas métricas para AI” que incluyan zero‑click y menciones por parte de modelos está ganando consenso entre especialistas SEO.[web:4][web:7][web:10]
- Impacto:
  - Para marcas, esto obliga a valorar beneficio reputacional y de consideración, no solo tráfico referido.[web:4][web:10]
  - Para instituciones públicas, la utilidad puede traducirse en menos consultas de soporte porque el usuario resuelve dudas directamente con el LLM gracias a información oficial bien integrada.[web:4][web:9]

### 5.2. Funnel por etapas en LLMs

Algunas guías proponen analizar visibilidad por etapa de viaje (awareness, consideration, decision) en prompts de AI.[web:2][web:5]

- Awareness: consultas genéricas de categoría (“qué es…”, “mejores opciones para…”).[web:5]
- Consideration: comparativas (“marca A vs marca B”).[web:2][web:5]
- Decision: prompts con intención clara de compra o acción (“cuál contrato”, “qué universidad elegir para…”).[web:2][web:5]
- Impacto:
  - Permite identificar dónde en el funnel la marca es fuerte o débil dentro de las respuestas de IA.[web:5]
  - Ayuda a priorizar creación o mejora de contenidos (por ejemplo, más comparativas oficiales, guías de decisión, calculadoras, FAQs).[web:2][web:4][web:5]

## 6. Valoración global del impacto para marcas e instituciones

En conjunto, los KPIs anteriores permiten construir un cuadro de mando específico de visibilidad y posicionamiento en LLMs:

- Alta **Brand Density / bajo Silence Rate** en queries de alta intención: impacto directo en cuota de mercado potencial en entornos donde muchos usuarios ya preguntan primero a un LLM.[web:2][web:5][web:8]
- Buen **Share of Voice** y **Mention Context positivo**: refuerza la posición competitiva y la percepción de liderazgo de la marca en su categoría.[web:5][web:10]
- **Relevancia semántica** elevada (embedding scores, on‑topic rate, chunk retrieval): indica que la infraestructura de contenido está alineada con cómo “piensan” los modelos, lo que es estratégico a medio plazo.[web:3][web:9][web:10]
- Métricas de **trust y sentimiento**: especialmente críticas para instituciones, donde la calidad percibida de la información y el tono afectan directamente a la confianza ciudadana o académica.[web:1][web:5][web:8]

Aunque el ecosistema aún carece de estándares formales unificados, la convergencia entre marcos GEO, prácticas de AI SEO y herramientas de tracking de menciones en LLMs está generando un núcleo de ratios que pueden considerarse referencia de facto para medir visibilidad y posicionamiento de marca en grandes modelos de lenguaje.[web:1][web:4][web:5][web:8][web:9][web:10]
