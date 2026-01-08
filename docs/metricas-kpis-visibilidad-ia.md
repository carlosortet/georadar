# Métricas y KPIs de posicionamiento y visibilidad en sistemas de IA (LLMs y buscadores con respuestas generadas)

**Fecha de compilación:** 2025-12-19  
**Nota metodológica (importante):** En “IA” no existe un “ranking” único y estable comparable a la SERP clásica. Muchos KPIs que se están usando hoy son *operacionales* (útiles para gestión) pero todavía **no están estandarizados** ni tienen definiciones universalmente aceptadas. Cuando una métrica proviene de un proveedor (tool/vendor), lo indico explícitamente.

---

## 1) Qué significa “posicionamiento” y “visibilidad” en IA

En interfaces generativas (ChatGPT con búsqueda, Perplexity, Claude con búsqueda, Google AI Overviews / AI Mode, Bing Chat/Copilot, etc.) el usuario no recibe 10 enlaces ordenados, sino una **respuesta compuesta** que puede:
- mencionar marcas o entidades,
- citar fuentes con enlaces,
- mezclar varias fuentes en un único texto,
- variar según el prompt, el momento, la localización, el historial, el “modelo” y la aleatoriedad.

Por eso, las métricas de SEO clásico (posición media, CTR por posición) **no capturan** bien la visibilidad real en respuestas generadas.

**Fuente base (académica):** el trabajo *GEO: Generative Engine Optimization* formaliza que, en “generative engines”, la visibilidad depende de *cómo* aparece una fuente en la respuesta (longitud, posición dentro del texto, unicidad, presentación…), no solo de si aparece.  
Referencia: https://arxiv.org/html/2311.09735v3

---

## 2) Superficies principales donde se “mide” visibilidad en IA

### 2.1 Google Search con IA
- **AI Overviews** y **AI Mode**: Google describe cómo se contabilizan clics/impresiones/posición en Search Console y cómo medir el rendimiento de estas “AI features”.
  - Doc “AI features and your website” (Search Central): https://developers.google.com/search/docs/appearance/ai-features  
  - Metodología de Search Console (incluye apartados específicos para AI Overviews y AI Mode): https://support.google.com/webmasters/answer/7042828?hl=en

### 2.2 Bing (web + chat)
- Microsoft indica que el *Bing Webmaster Tools Performance Report* combina **clics e impresiones de web + chat** y añade verticales.
  - Blog oficial (21 Sep 2023): https://blogs.bing.com/webmaster/september-2023/Unlocking-insights-with-the-new-Bing-Webmaster-Tools-Performance-Report  
  - Cobertura independiente (Search Engine Land): https://searchengineland.com/bing-webmaster-tools-performance-report-gains-new-data-but-you-cant-filter-by-just-bing-chat-data-432148

### 2.3 ChatGPT / OpenAI (búsqueda y navegación)
- OpenAI diferencia robots/user-agents para:
  - **OAI-SearchBot** (para “search features” y surfacing en respuestas de búsqueda),
  - **GPTBot** (crawling potencialmente para entrenamiento),
  - **ChatGPT-User** (fetch iniciado por usuario; robots.txt puede no aplicar igual).
  - Doc oficial: https://platform.openai.com/docs/bots

### 2.4 Perplexity (búsqueda/citas)
- Perplexity publica:
  - **PerplexityBot** (crawler),
  - **Perplexity-User** (fetch iniciado por usuario; el doc indica que suele ignorar robots.txt).
  - Doc oficial: https://docs.perplexity.ai/guides/bots

### 2.5 Anthropic / Claude (búsqueda y user fetch)
- Anthropic documenta:
  - **ClaudeBot** (posible entrenamiento),
  - **Claude-User** (fetch por usuario),
  - **Claude-SearchBot** (indexación/mejora de resultados).
  - Help oficial: https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler

---

## 3) KPIs nucleares de visibilidad en IA (prompt/answer level)

> Regla práctica: **definir un conjunto de prompts** (por intención, mercado, idioma) y medir con repetición en el tiempo (semanal/mensual) porque las respuestas pueden variar.

### 3.1 Tasa de aparición / inclusión (Inclusion Rate)
**Qué mide:** probabilidad de que tu marca o dominio aparezca cuando se consulta un set de prompts “relevantes”.

**Forma típica (genérica):**  
`Inclusion Rate = (# prompts donde apareces) / (total prompts)`

- BrandRadar lo formula como **Answer Share of Voice (ASoV)** por motor.  
  https://www.brandradar.ai/resources/measure-generative-engine-optimization-visibility

### 3.2 Share of Voice en respuestas (Answer Share of Voice / SOV)
**Qué mide:** presencia relativa frente a competidores en el conjunto de respuestas.

**Definición (tool/vendor, ALLMO):**  
`SOV = (respuestas que mencionan tu empresa / total respuestas) × 100`  
https://www.allmo.ai/articles/the-visibility-report-in-allmo-analyse-mentions-citations-and-share-of-voice-in-ai-answers

**Nota crítica:** la definición puede cambiar si se pondera por “intención”, por “volumen”, por “modelo”, o si se cuenta “mención” vs “cita con enlace”.

### 3.3 Menciones vs citas (mentions vs citations)
- **Mención:** el nombre aparece en el texto (sin enlace).
- **Cita:** tu web es referenciada/enlazada como fuente.

ALLMO explicita esta distinción y la usa para medir visibilidad en LLMs.  
https://www.allmo.ai/articles/the-visibility-report-in-allmo-analyse-mentions-citations-and-share-of-voice-in-ai-answers

### 3.4 Frecuencia de citación (Citation Frequency)
**Definición (vendor, OmniClarity):**  
`Citation Frequency = (respuestas IA mencionando tu marca) / (queries relevantes testeadas) × 100`  
https://omniclarity.io/blog/llm-visibility-metrics/

**Nota crítica:** esta “citation frequency” en OmniClarity incluye “menciones” (según su propio texto), por lo que conviene separar en:
- *mention frequency*
- *linked citation frequency* (si hay URL atribuida)

### 3.5 Tasa de atribución a tu sitio (Source Attribution Rate)
**Definición (vendor, OmniClarity):**  
`Attribution Rate = (citas con enlace a tu site) / (total citas de tu marca) × 100`  
https://omniclarity.io/blog/llm-visibility-metrics/

**Interpretación:** es un KPI clave porque convierte “visibilidad” en “tráfico atribuible”.

### 3.6 Cobertura de queries / tópicos (Query Coverage)
**Definición (vendor, OmniClarity):** porcentaje de categorías de tema donde apareces (no solo en un nicho).  
https://omniclarity.io/blog/llm-visibility-metrics/

---

## 4) KPIs de prominencia e “impacto” dentro de la respuesta

Estas métricas intentan capturar que no es igual:
- aparecer al inicio vs al final,
- que te citen como fuente principal vs colateral,
- que te copien un fragmento extenso vs una mención breve.

### 4.1 Position-Adjusted Word Count (métrica académica)
En *GEO: Generative Engine Optimization* se propone:
- **Word Count**: recuento de palabras (normalizado) en oraciones asociadas a una cita.
- **Position-adjusted**: reponderación por la **posición** de la cita/oración en la respuesta usando un decaimiento (la idea es que lo primero se lee más).

Se reporta como métrica objetiva de “impresión/visibilidad” en motores generativos.  
Referencia: https://arxiv.org/html/2311.09735v3

### 4.2 Subjective Impression (métrica académica, compuesta)
El mismo trabajo define una métrica subjetiva con subcomponentes como:
- relevancia,
- “influence” (dependencia de la respuesta respecto a la cita),
- unicidad,
- “subjective position”,
- “subjective count”,
- probabilidad de clic,
- diversidad.

Referencia: https://arxiv.org/html/2311.09735v3

**Nota crítica:** aunque es útil conceptualmente, es una métrica estimada por LLM evaluador (en el paper usan un esquema tipo G-Eval), por lo que conviene tratarla como **aproximación** y vigilar sesgos.

### 4.3 Mezcla de fuentes y “source influence”
- BrandRadar recomienda “Citation Mix & Source Influence” como paso de medición (qué tipos de dominios dominan: medios, foros, comparadores, webs oficiales…).  
  https://www.brandradar.ai/resources/measure-generative-engine-optimization-visibility

---

## 5) KPIs de rendimiento en buscadores con IA (Search Console / Webmaster Tools)

### 5.1 Google Search Console: cómo se cuentan AI Overviews y AI Mode
Google define reglas específicas:

- **AI Overviews**:
  - Un clic en un enlace externo dentro del AI Overview cuenta como clic.
  - Una impresión cuenta con reglas estándar, pero el enlace debe estar visible (scroll/expand).
  - El AI Overview ocupa una sola “posición”; todos los enlaces dentro heredan esa misma posición.

- **AI Mode**:
  - Clic en enlace externo = clic.
  - Impresiones estándar.
  - La posición sigue metodología estándar de resultados (con reglas típicas para carruseles/bloques).
  - Preguntas de seguimiento dentro de AI Mode se contabilizan como *nueva query*.

Referencia (Search Console Help): https://support.google.com/webmasters/answer/7042828?hl=en

**Limitación importante:** Search Console indica que no incluye datos de experimentos de Search Labs.

### 5.2 Google: medición “macro” recomendada para AI features
Google (Search Central) recomienda:
- medir rendimiento como parte del tráfico total (Search Console),
- y usar tracking propio de conversiones (p. ej. analytics) para evaluar calidad/valor del tráfico desde AI features.

Doc: https://developers.google.com/search/docs/appearance/ai-features

### 5.3 Bing: clicks/impressions/CTR (web + chat)
Microsoft indica:
- en el Performance Report, los datos de “web” se mejoran combinando **web + chat clicks e impressions**,
- y se exponen métricas como clicks, impressions y CTRs para “web + chat” (combinado),
- además de datos por vertical (Images, Videos, News, Knowledge Panel…).

Blog oficial: https://blogs.bing.com/webmaster/september-2023/Unlocking-insights-with-the-new-Bing-Webmaster-Tools-Performance-Report

API (documentación general): https://learn.microsoft.com/en-us/bingwebmaster/  
Ejemplo de objeto de métricas (RankAndTrafficStats: Clicks/Impressions/Date):  
https://learn.microsoft.com/en-us/dotnet/api/microsoft.bing.webmaster.api.interfaces.rankandtrafficstats?view=bing-webmaster-dotnet

---

## 6) KPIs de tráfico y atribución desde LLMs (analytics)

### 6.1 Sesiones referidas por IA (AI referral sessions)
**Qué mide:** volumen de sesiones originadas en plataformas IA (ChatGPT, Perplexity, etc.), cuando existe referrer/UTM.

Una lista de métricas operativas para dashboard (vendor, DataSlayer):
- sesiones totales desde IA,
- sesiones por plataforma,
- crecimiento MoM,
- conversion rate de tráfico IA vs orgánico,
- engagement time, bounce rate,
- prompts donde apareces, share of voice, citation frequency,
- páginas destino que reciben tráfico IA.

Fuente: https://www.dataslayer.ai/blog/how-to-measure-your-visibility-on-chatgpt-and-perplexity

### 6.2 UTM tracking específico en ChatGPT
Evidencia reportada por medios del sector:
- ChatGPT añade parámetros UTM (p. ej. `utm_source=chatgpt`) para mejorar atribución; en 2025 se observó expansión de UTMs también a enlaces de la sección “More”.

Fuentes:
- PPC Land (Jun 2025): https://ppc.land/chatgpt-adds-utm-parameters-to-more-links-for-better-analytics-tracking/  
- Search Engine Roundtable (Jun 2025): https://www.seroundtable.com/openai-chatgpt-analytics-update-39590.html

**Nota crítica:** no es documentación oficial de OpenAI; es observación de terceros. Útil como señal práctica, pero conviene validar en tus propios logs/analytics.

---

## 7) KPIs de calidad, percepción y riesgo (brand accuracy)

> A diferencia del SEO clásico, aquí no basta con “aparecer”: también importa *cómo* te describen.

### 7.1 Context Quality Score (calidad de contexto)
**Definición (vendor, OmniClarity):** score cualitativo (p. ej. 1–10) evaluando exactitud, tono y completitud de cómo la IA representa tu marca.  
https://omniclarity.io/blog/llm-visibility-metrics/

### 7.2 Sentiment (positivo/neutral/negativo)
**Definición (vendor, OmniClarity):** análisis de tono en respuestas cuando te mencionan.  
https://omniclarity.io/blog/llm-visibility-metrics/

### 7.3 Response Accuracy Rate (exactitud de respuestas sobre tu marca)
**Definición (vendor, OmniClarity):**  
`Accuracy Rate = (respuestas correctas sobre tu marca) / (total respuestas que te mencionan) × 100`  
https://omniclarity.io/blog/llm-visibility-metrics/

**Nota crítica:** requiere un “ground truth” (qué se considera correcto) y un protocolo de auditoría; si no, se convierte en una métrica arbitraria.

---

## 8) Métricas “leading indicator” de ingestión: bots/crawlers en logs (con cautelas)

### 8.1 OpenAI: OAI-SearchBot / GPTBot / ChatGPT-User
OpenAI publica user-agents, propósitos e IP ranges (JSON) para bots principales.  
Doc: https://platform.openai.com/docs/bots

**Uso como KPI técnico (leading indicator):**
- requests por user-agent,
- URLs más visitadas,
- frecuencia de crawling.

**Limitación:** “crawled” ≠ “citado” en respuestas. Es condición necesaria en algunos escenarios, pero no suficiente.

### 8.2 Perplexity: PerplexityBot / Perplexity-User
Perplexity publica user-agents e IPs. El doc indica que `Perplexity-User` (fetch por petición del usuario) suele ignorar robots.txt.  
Doc: https://docs.perplexity.ai/guides/bots

### 8.3 Anthropic: ClaudeBot / Claude-User / Claude-SearchBot
Anthropic documenta los bots, su uso y que honran robots.txt (incluyendo Crawl-delay). Indican que deshabilitar bots puede reducir visibilidad en búsqueda o en respuestas a petición del usuario.  
Doc: https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler

### 8.4 Cautela: el user-agent puede no ser fiable (caso Perplexity)
Cloudflare reportó observaciones de “stealth crawling” atribuido a Perplexity (cambio de user-agent, ASNs, e incluso ignorar robots.txt).  
Fuente: https://blog.cloudflare.com/perplexity-is-using-stealth-undeclared-crawlers-to-evade-website-no-crawl-directives/

**Implicación para KPIs:** si tu métrica de “ingesta” se basa solo en user-agent, puede subestimar/errar. Mejor combinar user-agent + verificación de IP (cuando el proveedor publica rangos) y/o señales adicionales.

---

## 9) Métricas específicas para AI Overviews: aparición (“trigger rate”) y desplazamiento visual

Authoritas publicó un estudio sobre:
- % de keywords donde aparece AI Overview,
- diferencias por intención de usuario,
- variación por industria,
- efecto de expansión (“Show more”) en el desplazamiento de resultados orgánicos (pixel drop).

Referencia: https://www.authoritas.com/blog/ai-overview-user-intent-research

**Nota crítica:** es investigación de un proveedor (no un paper académico). Aun así, sirve como ejemplo de KPI operacional:
- `AIO Trigger Rate = (# keywords con AIO) / (total keywords en el set)`

---

## 10) Tabla compacta de KPIs (resumen)

| KPI | Qué mide | Fórmula típica | Dónde se usa | Fuente/ejemplo |
|---|---|---|---|---|
| Inclusion Rate | Si apareces en respuestas | #prompts con aparición / total prompts | LLMs / answer engines | BrandRadar, ALLMO |
| Answer Share of Voice (ASoV/SOV) | Presencia relativa vs competidores | (respuestas con marca / total) × 100 | Tracking competitivo | BrandRadar / ALLMO |
| Mention Rate | Apariciones sin link | (menciones / total respuestas) | Awareness | ALLMO |
| Linked Citation Rate | Apariciones con enlace a tu dominio | (citas con link / total respuestas) | Tráfico atribuible | OmniClarity |
| Source Attribution Rate | % de “citas” que enlazan a tu sitio | (citas con link a tu site / total citas) ×100 | Atribución | OmniClarity |
| Query Coverage | Anchura temática | #categorías donde apareces / total categorías | Estrategia de contenido | OmniClarity |
| Position-Adjusted Word Count | Exposición ponderada en la respuesta | reponderación de word count por posición | Métrica formal de “impresión” | GEO (paper) |
| Subjective Impression | Impacto percibido (multi-factor) | score compuesto | Investigación/evaluación | GEO (paper) |
| GSC Clicks/Impressions/Position (AI Overviews) | Rendimiento en Google AI Overviews | reglas GSC | Google Search | Google Search Console Help |
| Bing clicks/impressions/CTR (web+chat) | Rendimiento combinado web+chat | reportado por Bing | Bing | Bing blog |
| AI referral sessions | Tráfico desde IA en analytics | sesiones por fuente | Impacto negocio | DataSlayer |
| Response Accuracy Rate | Exactitud sobre tu marca | correctas/total | Brand safety | OmniClarity |

---

## 11) Referencias (lista de fuentes)

- GEO (paper): https://arxiv.org/html/2311.09735v3  
- Google Search Central – AI features and your website: https://developers.google.com/search/docs/appearance/ai-features  
- Google Search Console Help – impresiones/clics/posición (incluye AI Overviews & AI Mode): https://support.google.com/webmasters/answer/7042828?hl=en  
- Bing blog (Performance Report: web+chat): https://blogs.bing.com/webmaster/september-2023/Unlocking-insights-with-the-new-Bing-Webmaster-Tools-Performance-Report  
- Microsoft Learn – Bing Webmaster API: https://learn.microsoft.com/en-us/bingwebmaster/  
- Microsoft Learn – RankAndTrafficStats: https://learn.microsoft.com/en-us/dotnet/api/microsoft.bing.webmaster.api.interfaces.rankandtrafficstats?view=bing-webmaster-dotnet  
- OpenAI – Overview of OpenAI crawlers: https://platform.openai.com/docs/bots  
- Perplexity – Crawlers/bots: https://docs.perplexity.ai/guides/bots  
- Anthropic/Claude Help – crawlers y cómo bloquear: https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler  
- Cloudflare – informe sobre “stealth crawling” (Perplexity): https://blog.cloudflare.com/perplexity-is-using-stealth-undeclared-crawlers-to-evade-website-no-crawl-directives/  
- BrandRadar – playbook de medición GEO (6 pasos): https://www.brandradar.ai/resources/measure-generative-engine-optimization-visibility  
- ALLMO – métricas (mentions/citations/SOV): https://www.allmo.ai/articles/the-visibility-report-in-allmo-analyse-mentions-citations-and-share-of-voice-in-ai-answers  
- OmniClarity – “LLM Visibility: 7 Metrics”: https://omniclarity.io/blog/llm-visibility-metrics/  
- DataSlayer – medición ChatGPT/Perplexity (dashboard/GA4): https://www.dataslayer.ai/blog/how-to-measure-your-visibility-on-chatgpt-and-perplexity  
- PPC Land – UTMs en ChatGPT (observación): https://ppc.land/chatgpt-adds-utm-parameters-to-more-links-for-better-analytics-tracking/  
- Search Engine Roundtable – UTMs en ChatGPT (observación): https://www.seroundtable.com/openai-chatgpt-analytics-update-39590.html  
- Authoritas – estudio AI Overviews (aparición por intención/industria): https://www.authoritas.com/blog/ai-overview-user-intent-research  
- Search Engine Land – cobertura Bing web+chat en Webmaster Tools: https://searchengineland.com/bing-webmaster-tools-performance-report-gains-new-data-but-you-cant-filter-by-just-bing-chat-data-432148

