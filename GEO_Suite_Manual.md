# Manual de Referencia GEO Suite 2026

**Versión:** 1.0 | Enero 2026  
**Autores:** Carlos Ortet, Tomás Awate, 498AS  
**Plataformas:** [georadar.app](https://georadar.app) | [sam.georadar.app](https://sam.georadar.app) | [498as.com](https://498as.com)

---

## Índice

1. [Introducción y Contexto](#1-introducción-y-contexto)
2. [GEO Suite - 8 Herramientas](#2-geo-suite---8-herramientas)
3. [Métricas Propietarias GEOradar (8)](#3-métricas-propietarias-georadar)
4. [Métricas en Implementación (11)](#4-métricas-en-implementación)
5. [Otras Métricas del Mercado](#5-otras-métricas-del-mercado)
6. [Métricas Futuras en Roadmap](#6-métricas-futuras-en-roadmap)
7. [Interpretación y Toma de Decisiones](#7-interpretación-y-toma-de-decisiones)
8. [Metodología 498AS (6 Fases)](#8-metodología-498as)
9. [Ecosistema de LLMs Monitorizados](#9-ecosistema-de-llms-monitorizados)
10. [FAQs](#10-faqs)
11. [Glosario](#11-glosario)
12. [Cheatsheet](#12-cheatsheet)

---

## 1. Introducción y Contexto

### 1.1 Qué es GEO

**GEO (Generative Engine Optimization)** es el conjunto de estrategias orientadas a maximizar la visibilidad, precisión y favorabilidad con la que una marca es representada en respuestas de LLMs y sistemas de IA generativa.

### 1.2 Por qué GEO importa ahora

- **12.7 millones** de personas en España usan ChatGPT regularmente
- **41% de la población** ha interactuado con IA generativa
- **60% de búsquedas** son zero-click (usuarios obtienen respuestas sin visitar webs)
- Los LLMs se están convirtiendo en árbitros de credibilidad

### 1.3 Diferencias entre SEO y GEO

| Aspecto | SEO Tradicional | GEO |
|---------|-----------------|-----|
| **Objetivo** | Ranking en SERPs | Presencia en respuestas de LLMs |
| **Métrica principal** | Posición, CTR, tráfico orgánico | Brand Mention Rate, SOV |
| **Superficie** | Tu sitio web | Todo el ecosistema de información sobre tu marca |
| **Control** | Alto (tu web, tus contenidos) | Indirecto (influencia sobre fuentes) |
| **Atribución** | Establecida (Analytics) | Emergente (nuevas metodologías) |

### 1.4 Impacto en el negocio

- **Pérdida de Share of Voice:** Si tu competencia aparece en LLMs y tú no, están capturando mindshare
- **Erosión de autoridad:** Los LLMs definen credibilidad
- **Desconexión del customer journey:** Consultas a IA antes de decisiones de compra
- **Inversión SEO con rendimientos decrecientes:** El tráfico orgánico cae por zero-click

---

## 2. GEO Suite - 8 Herramientas

### 2.1 GEOradar

**Plataforma:** [georadar.app](https://georadar.app)

Sistema avanzado de estimulación de LLMs que analiza cómo los modelos de IA perciben, interpretan y representan tu marca. Agnóstico en cuanto a modelo (GPT, Gemini, Claude, Perplexity, LLaMA, Grok).

**Funcionamiento:**
1. **Configuración personalizada:** Definición de customer personas por fase de funnel y línea de negocio
2. **Estimulación masiva:** Volumen ilimitado de prompts a múltiples LLMs
3. **Sistema multiagente:** Captura de razonamiento, fuentes, respuesta completa y citas
4. **Extracción de inteligencia:** Análisis de menciones, atributos, competidores, sentimiento, intención

**Outputs:**
- Tri-Layer Data Fabric (vectorial + relacional + semántica)
- Informes ejecutivos automatizados
- Planes de acción priorizados
- Zoom-ins especializados
- Alertas de información errónea y sesgos

### 2.2 Prompt Atlas

Sistema propietario de creación y gestión de prompts estratégicos para auditorías GEO.

**Capacidades:**
- Prompts por Customer Persona
- Segmentación por Fase de Funnel (awareness, consideración, conversión)
- Prompts por Línea de Producto
- Base de datos por Industria
- Testing A/B de prompts
- Control de calidad semántica
- Benchmark sectorial

### 2.3 GEODesk AI

Capa de inteligencia y visualización que transforma datos de GEOradar en insights accionables.

**Visualización:**
- Dashboard unificado en tiempo real
- Monitorización multi-LLM simultánea
- Segmentación avanzada (persona, línea de negocio, geografía, modelo)
- Reporting automatizado

**Inteligencia estratégica:**
- Generación automática de planes de acción
- KPIs específicos con seguimiento en dashboard
- Benchmarking competitivo
- Alertas inteligentes
- Playground de consultas en lenguaje natural

### 2.4 GEOdoctor

**AX Best Friend** - Analiza, diagnostica y ofrece insights para que tus páginas web sean visibles en LLMs.

**Modos de uso:**
- **Evaluación genérica:** Diagnóstico independiente de cualquier página web
- **Integración con GEO Suite:** Nutriéndose de planes de acción de GEOradar
- **Modo back-GEO:** Define un prompt objetivo y obtén análisis ad-hoc

**Capacidades:**
- Análisis preventivo para construir páginas óptimas desde cero
- Diagnóstico táctico de problemas existentes
- Evaluación multimodal (texto, interfaz, vídeos, imágenes)
- Estimación de impacto de cada cambio
- Agnóstico de modelo (GPT, Gemini, Claude, Perplexity)

### 2.5 S.A.M. (Semantic Alignment Machine)

**Plataforma:** [sam.georadar.app](https://sam.georadar.app)

Motor de evaluación de alineación semántica que analiza la coherencia entre el contenido de tu marca y cómo los LLMs la interpretan.

**Funciones:**
- Evaluación de alineación semántica
- Análisis de coherencia mensaje-respuestas IA
- Identificación de gaps conceptuales
- Optimización de páginas web
- Tracking de narrativas
- Detección de anomalías

### 2.6 InsightDesk

Plataforma de análisis inteligente de comentarios y fuentes NPS a gran escala.

**Capacidades:**
- Procesamiento masivo de miles de comentarios
- Análisis de sentiment automático
- Extracción de insights y temas recurrentes
- Integración NPS
- Dashboards interactivos con drill-down

### 2.7 BLINK

Herramienta de anonimización de datasets para privacidad de datos sensibles.

**Tipos de datos protegidos:**
- **Explícitos:** Nombres, DNI, emails, teléfonos, direcciones
- **Implícitos:** Información inferible indirectamente
- **Contextuales:** Información identificativa en contexto

**Características:**
- Cumplimiento GDPR
- Preservación del valor analítico

### 2.8 KONG

Agente inteligente para análisis de resultados de campañas y elaboración avanzada de informes.

**Actualmente en uso en instituciones públicas.**

**Capacidades:**
- Análisis automatizado de rendimiento de campañas
- Generación de reportes ejecutivos y técnicos con IA
- Insights accionables basados en datos
- Integración multicanal
- Narrativa automática de conclusiones

---

## 3. Métricas Propietarias GEOradar

Las 8 métricas oficiales implementadas en producción en georadar.app. Todas se calculan a partir de **menciones de marca** en respuestas de IA.

### 3.1 Mention Score

> ¿Cuánto se habla de tu marca?

**Fórmula:** `MS = Base + (menciones × Multiplicador) / Max Score`

| Rango | Interpretación |
|-------|----------------|
| ≤20 | Invisibilidad |
| 65 | Visibilidad sólida |
| ≥85 | Dominancia |

**Base mínima:** 20 puntos para marcas existentes. Más menciones = mayor puntuación.

### 3.2 Position Score

> ¿Dónde aparece tu marca en la respuesta?

**Fórmula:** `PS = Σ(peso posición) / (menciones × peso máximo)`

**Pesos de posición:**
- Inicio = 1.0
- Medio = 0.3
- Final = 0.7

| Rango | Interpretación |
|-------|----------------|
| ≤35 | Relegada |
| 60 | Neutral |
| ≥90 | Dominante |

**Importante:** Las marcas mencionadas primero son percibidas como más relevantes.

### 3.3 Sentiment Score

> ¿Qué opinión transmite la IA sobre tu marca?

**Fórmula:** `SS = (positivas - negativas) / total × multiplicador`

**Multiplicadores:**
- Positivo = 1.2
- Negativo = 0.8

| Rango | Interpretación |
|-------|----------------|
| ≤10 | Muy negativo |
| 50 | Neutral |
| ≥90 | Muy positivo |

**Impacto crítico:** Define tu reputación digital y afecta decisiones de compra.

### 3.4 Competitive Score

> ¿Cómo estás vs la competencia?

**Fórmula:** `CS = 0.5 + (menciones marca - promedio competidores) × 0.5`

| Rango | Interpretación |
|-------|----------------|
| ≤30 | Desventaja severa |
| 55 | Paridad |
| ≥75 | Dominancia |

### 3.5 Overall Score

> Tu calificación general de visibilidad en IA

**Fórmula:** `OS = 0.30×Mention + 0.20×Position + 0.30×Sentiment + 0.20×Competitive`

**Ponderación:**
- Mention Score: 30%
- Position Score: 20%
- Sentiment Score: 30%
- Competitive Score: 20%

| Rango | Interpretación |
|-------|----------------|
| ≤45 | Crisis |
| 60 | Riesgo moderado |
| ≥85 | Salud estratégica |

### 3.6 Brand Impact Score (BIS)

> Tu impacto de marca en escala 0-100

**Fórmula:** `BIS = Overall Score × 100`

| Rango | Interpretación |
|-------|----------------|
| 0-40 | Crisis |
| 41-70 | Moderado |
| 71-100 | Dominancia |

**Uso:** KPI principal para reportes a dirección y stakeholders.

### 3.7 Share of Branded Voice (SBV)

> Tu cuota en respuestas que mencionan marcas

**Fórmula:** `SBV = (Menciones tu marca / Total menciones todas las marcas) × 100`

**Interpretación:**
- Menor que market share real = bajo rendimiento
- Mayor que market share = alto rendimiento

**Excluye:** Respuestas genéricas sin marcas.

### 3.8 Share of Voice (SOV)

> Tu penetración total en el ecosistema IA

**Fórmula:** `SOV = (Menciones tu marca / Total respuestas analizadas) × 100`

| Benchmark | Interpretación |
|-----------|----------------|
| <4% | Insuficiente |
| ≥4% | Suficiente |

**Incluye:** Todas las respuestas (con y sin marcas).

---

## 4. Métricas en Implementación

Nuevas métricas 498AS en desarrollo para GEOradar - Lanzamiento 2026.

### 4.1 Métricas de Coherencia entre LLMs

#### Model Sync Index (MSI)

> ¿Tu visibilidad es consistente entre diferentes LLMs?

**Fórmula:** `MSI = 100 - Desviación estándar de visibilidad entre LLMs`

| Rango | Interpretación |
|-------|----------------|
| >80% | Alta coherencia |
| 50-80% | Moderada |
| <50% | Inconsistente |

#### Narrative Alignment Score (NAS)

> ¿Los LLMs cuentan la misma historia sobre tu marca?

**Fórmula:** `NAS = Similitud semántica promedio de descripciones entre LLMs`

| Rango | Interpretación |
|-------|----------------|
| >85% | Consistente |
| 60-85% | Variaciones |
| <60% | Fragmentada |

### 4.2 Métricas de Benchmark Competitivo

#### Competitive Quality Index (CQI)

> ¿Cómo es tu calidad de visibilidad vs el líder?

**Fórmula:** `CQI = (BIS_marca / BIS_líder) × (PS_marca / PS_líder) × (Vol_marca / Vol_líder) × 100`

| Rango | Interpretación |
|-------|----------------|
| >100 | Superando líder |
| 70-100 | Challenger |
| 40-70 | Medio |
| <40 | Rezagado |

#### Competitor Gap Analysis (CGA)

> ¿En qué temas aparece la competencia y tú no?

**Output:** Lista priorizada de queries donde competidores aparecen y tu marca NO.

#### Territorial SOV Alignment Index (TSAI)

> ¿Tu visibilidad es uniforme en todos los territorios?

**Fórmula:** `TSAI = 100 - Desviación estándar de SOV entre territorios/idiomas`

| Rango | Interpretación |
|-------|----------------|
| >85% | Cobertura uniforme |
| 60-85% | Variaciones |
| <60% | Cobertura desigual |

### 4.3 Métricas de Alineación de Marca

#### Brand Attribute Alignment Score (BAAS)

> ¿Los LLMs asocian a tu marca los atributos que tú quieres?

**Fórmula:** `BAAS = (Atributos target presentes / Total atributos target) × Peso_relevancia × 100`

| Rango | Interpretación |
|-------|----------------|
| >80% | Alta alineación |
| 50-80% | Parcial |
| <50% | Desalineación crítica |

#### Parameter Sensitivity Index (PASI)

> ¿Cómo afecta el idioma o la geografía a las respuestas?

**Output:** Mapa de sensibilidad de qué parámetros alteran más las respuestas.

### 4.4 Métricas de Cobertura y Evolución

#### Visibility Trend Score (VTS)

**Fórmula:** `VTS = ((Visibilidad actual - Visibilidad anterior) / Visibilidad anterior) × 100`

- Positivo = mejora
- Negativo = declive
- 0 = estable

#### Prompt Coverage Rate (PCR)

**Fórmula:** `PCR = (Prompts con presencia / Total prompts monitorizados) × 100`

| Rango | Interpretación |
|-------|----------------|
| >50% | Buena |
| 25-50% | Moderada |
| <25% | Limitada |

#### Source Authority Index (SAI)

**Fórmula:** `SAI = (Citación × 0.4) + (Atribución × 0.35) + (Contexto × 0.25)`

| Rango | Interpretación |
|-------|----------------|
| >80 | Autoridad alta |
| 50-80 | Media |
| <50 | Baja |

#### Response Consistency Rate (RCR)

**Fórmula:** `RCR = (Respuestas consistentes / Total respuestas) × 100`

| Rango | Interpretación |
|-------|----------------|
| >85% | Buena |
| 60-85% | Moderada |
| <60% | Baja |

---

## 5. Otras Métricas del Mercado

Métricas estándar de la industria GEO/AIO utilizadas por otras plataformas.

### Citation Frequency
**Fuente:** OmniClarity  
**Fórmula:** `(Respuestas IA que mencionan tu marca / Consultas probadas) × 100`  
**Benchmark:** Líderes ≥15-25%

### Share of Voice (SOV)
**Fuente:** BrandRadar, ALLMO  
**Fórmula:** `(Tus menciones / Total menciones todas las marcas) × 100`

### AI-Generated Visibility Rate (AIGVR)
**Fuente:** Marcos GEO académicos  
**Definición:** % de consultas donde tu contenido aparece en respuestas IA

### Attribution Rate
**Fuente:** OmniClarity  
**Fórmula:** `(Citas con enlace a tu site / Total citas de tu marca) × 100`

### Response Accuracy Rate
**Fuente:** OmniClarity  
**Fórmula:** `(Respuestas correctas sobre tu marca / Total menciones) × 100`

---

## 6. Métricas Futuras en Roadmap

Métricas conceptuales para desarrollo a largo plazo.

| Métrica | Descripción | Prioridad |
|---------|-------------|-----------|
| **Cross-LLM Consistency** | Coherencia entre diferentes LLMs | ALTA |
| **Citation Context Quality** | Calidad del contexto donde te citan | ALTA |
| **Semantic Relevance Score** | Alineación semántica contenido-queries | ALTA |
| **Competitor Gap Index** | Queries donde competencia aparece y tú no | ALTA |
| **Conversational Engagement Rate** | Interacción en interfaces conversacionales | ALTA |
| **Query Intent Alignment** | Match intención-aparición | MEDIA |
| **Real-Time Adaptability** | Velocidad de actualización en LLMs | MEDIA |
| **Multi-modal Visibility** | Presencia en respuestas imagen/audio | BAJA |

### Ratios Dinámicos

Métricas que miden la evolución temporal de la visibilidad.

#### Sentiment Velocity
**Fórmula:** `SV = ΔSentiment / Δt`  
Detecta crisis reputacionales o éxito de campañas en tiempo real.

#### Visibility Momentum
**Fórmula:** `VM = (V₂ - V₁) / V₁ × Δt`  
Predice tendencias futuras de visibilidad.

#### SOV Trend Rate
**Fórmula:** `STR = Pendiente de regresión lineal de SOV (últimos n períodos)`  
Evalúa efectividad de estrategias GEO a medio plazo.

#### Churn Risk Indicator
**Fórmula:** `CRI = f(ΔVisibilidad, ΔSentiment, ΔSOV)`  
- 0-30%: Bajo riesgo
- 30-70%: Moderado
- >70%: Alto riesgo

---

## 7. Interpretación y Toma de Decisiones

### 7.1 Matriz de Decisiones

| Escenario | Métricas Afectadas | Diagnóstico | Acción |
|-----------|-------------------|-------------|--------|
| **Baja visibilidad general** | Brand Mention Rate <10% | Marca no reconocida | Auditoría de contenido, E-E-A-T |
| **Visibilidad sin autoridad** | Mention Rate alto, Source Authority bajo | Mencionado pero no citado | Mejorar datos estructurados |
| **Sentiment negativo** | Sentiment Score <0 | Narrativa problemática | Gestión de reputación |
| **Inconsistencia entre LLMs** | Response Consistency <70% | Información fragmentada | Unificar fuentes |
| **Pérdida vs competencia** | Competitor Share bajando | Competidores ganando | Análisis competitivo urgente |

### 7.2 Umbrales y Alertas

| Nivel | Condición |
|-------|-----------|
| **CRÍTICO** | Brand Mention Rate <5%, Sentiment <-0.3 |
| **ALERTA** | Cualquier métrica con caída >20% en 30 días |
| **OPORTUNIDAD** | Competitor Share >80% |

---

## 8. Metodología 498AS

Proceso de trabajo estructurado en 6 fases con 4 componentes propios: **Prompt Atlas**, **GEOradar**, **S.A.M.** y **GEOdoctor.app**.

### Fase 1: Modelado Inicial del Estudio

**Objetivo:** Diseñar el marco del estudio y construir el dataset de prompts.

**Actividades:**
- Auditoría inicial de visibilidad en LLMs (1-2 semanas)
- Definición del alcance (LLMs, mercados, idiomas, categorías, competidores)
- Configuración de Prompt Atlas con dataset personalizado
- Benchmark competitivo inicial
- Establecimiento de baseline de métricas

### Fase 2: Lanzamiento Masivo y Generación de Insights (GEOradar)

**Objetivo:** Ejecutar el estudio a gran escala y transformar respuestas en datos.

**Actividades:**
- Ejecución masiva de miles de prompts a varios modelos
- Sistema multiagente de análisis
- Dashboard online en tiempo real
- Playground de exploración en lenguaje natural
- Estudios generales y zoom-in específicos

### Fase 3: Elaboración de Planes de Acción GEO

**Objetivo:** Definir planes de acción priorizados por impacto y esfuerzo.

**Actividades:**
- Definición y refinamiento de KPIs y objetivos SMART
- Plan de acción GEO priorizado
- Roadmap de optimización con responsables y hitos
- Identificación de quick wins
- Planes de acción detallados orientados a objetivos concretos

### Fase 4: Evaluación de Alineación Semántica (S.A.M.)

**Objetivo:** Validar que los contenidos "encajan" con la interpretación de LLMs.

**Actividades:**
- Análisis con S.A.M. de alineación entre prompts y contenidos
- Cálculo de indicadores de alineación
- Identificación de gaps semánticos
- Recomendaciones de mejora de contenidos

### Fase 5: Optimización de Páginas Web (GEOdoctor.app)

**Objetivo:** Optimizar presencia digital para maximizar impacto en LLMs.

**Actividades:**
- Auditoría técnica GEO con GEOdoctor.app
- Optimización de contenido (claridad, autoridad, citabilidad)
- Refuerzo de E-E-A-T
- Documentación de métricas antes/después

### Fase 6: Ejecución, Reporting y Optimización Continua

**Objetivo:** Adaptación continua a cambios de modelos.

**Actividades:**
- Implementación progresiva con ciclos prueba-medición-ajuste
- Monitorización continua con dashboard GEOradar
- Gestión de incidencias ante cambios en LLMs
- Reporting ejecutivo periódico
- Optimización iterativa del sistema completo

---

## 9. Ecosistema de LLMs Monitorizados

### 9.1 LLMs Generalistas Públicos

| LLM | Empresa | País | Acceso | Características |
|-----|---------|------|--------|-----------------|
| **ChatGPT** (GPT-4o, GPT-4.5) | OpenAI | EE.UU. | Freemium | Líder de mercado, multimodal, 400M usuarios semanales |
| **Claude** (3.5 Sonnet, Opus) | Anthropic | EE.UU. | Freemium | Contexto largo 200K tokens, enfoque en seguridad |
| **Gemini** (Ultra, Pro, Flash) | Google DeepMind | EE.UU. | Freemium | Integración Google, multimodal nativo |
| **Copilot** | Microsoft | EE.UU. | Freemium | Integración Office 365, Windows, Edge |
| **Grok** | xAI (Elon Musk) | EE.UU. | Premium (X) | Integración X/Twitter, datos en tiempo real |

### 9.2 LLMs con Búsqueda Integrada

| LLM | Empresa | País | Tipo | Notas |
|-----|---------|------|------|-------|
| **Perplexity AI** | Perplexity | EE.UU. | Answer Engine | Cita fuentes, muy usado en research |
| **ChatGPT Search** | OpenAI | EE.UU. | Búsqueda web | Integrado en ChatGPT Plus |
| **Google AI Overviews** | Google | EE.UU. | SERP generativa | Aparece en 50% búsquedas globales |
| **Google AI Mode** | Google | EE.UU. | Búsqueda conversacional | Nuevo en 2025 |
| **Bing Chat/Copilot** | Microsoft | EE.UU. | Búsqueda + chat | Integrado en Bing |
| **You.com** | You.com | EE.UU. | Answer Engine | Múltiples modos |
| **Brave Search AI** | Brave | EE.UU. | Búsqueda privada | Sin tracking |

### 9.3 LLMs Especializados

| LLM | Empresa | País | Especialización |
|-----|---------|------|-----------------|
| **GitHub Copilot** | Microsoft/GitHub | EE.UU. | Código y desarrollo |
| **Amazon CodeWhisperer** | Amazon | EE.UU. | Código AWS |
| **Jasper** | Jasper AI | EE.UU. | Marketing y copywriting |
| **Writer** | Writer | EE.UU. | Enterprise content |
| **Harvey** | Harvey AI | EE.UU. | Legal |
| **Hippocratic AI** | Hippocratic | EE.UU. | Healthcare |

### 9.4 LLMs Open Source

| LLM | Empresa | País | Licencia | Notas |
|-----|---------|------|----------|-------|
| **LLaMA 3** | Meta | EE.UU. | Open weights | Muy popular para fine-tuning |
| **Mistral Large/Medium** | Mistral AI | Francia | Open/Commercial | Líder europeo |
| **DeepSeek** | DeepSeek | China | Open | Crecimiento rápido 2024-25 |
| **Qwen 2.5** | Alibaba | China | Open | Multilingüe |
| **Yi** | 01.AI | China | Open | Alto rendimiento |
| **Falcon** | TII | Emiratos Árabes | Open | Financiado por gobierno UAE |
| **Gemma** | Google | EE.UU. | Open | Versión ligera de Gemini |
| **Phi-3** | Microsoft | EE.UU. | Open | Pequeño pero potente |
| **Command R+** | Cohere | Canadá | Commercial | Especializado en RAG |
| **BLOOM** | BigScience | Francia/Collab | Open | Proyecto colaborativo internacional |

---

## 10. FAQs

### ¿Qué es GEO y en qué se diferencia del SEO?
GEO optimiza visibilidad en motores de IA generativa. SEO se enfoca en rankings de búsqueda tradicional. GEO busca aparecer y ser citado en respuestas de IA.

### ¿Las métricas GEO sustituyen a las de SEO?
No, las complementan. SEO sigue siendo relevante, pero GEO añade visibilidad en interfaces conversacionales.

### ¿Qué diferencia hay entre mención y citación?
Mención es cuando el LLM nombra tu marca. Citación es cuando además enlaza o atribuye información a tu web.

### ¿Puedo medir el tráfico de ChatGPT?
Sí, ChatGPT añade parámetros UTM. Puedes trackear en analytics filtrando por fuente/referrer.

### ¿Qué es un "zero-click"?
Búsquedas que terminan sin clic porque el usuario obtiene la respuesta directamente. El 60% son zero-click.

### ¿Con qué frecuencia debo medir visibilidad?
Mínimo semanal. Diario si hay campañas activas o crisis.

### ¿Los LLMs respetan robots.txt?
Varía. OpenAI y Anthropic publican sus bots y respetan robots.txt. Otros pueden usar user-agents diferentes.

### ¿Cómo afecta el idioma a las respuestas?
Significativamente. Un usuario en España ve resultados diferentes que uno en México o EE.UU.

### ¿Qué hago si hay info incorrecta sobre mi empresa?
Auditar fuentes, actualizar info en webs autoritativas, gestionar Wikipedia y monitorizar.

### ¿GEOradar monitoriza todos los LLMs?
Los principales: ChatGPT, Gemini, Claude, Perplexity, Copilot, Google AI Overviews.

### ¿Existen estándares oficiales para métricas GEO?
No aún. Estamos en fase "pre-Semrush/Moz". Este manual propone un framework de referencia.

### ¿Cómo empiezo con 498AS?
Contacta via info@498as.com o 498as.com para auditoría inicial.

---

## 11. Glosario

### 11.1 Términos de Métricas

| Término | Definición |
|---------|------------|
| **Brand Mention Rate** | Porcentaje de consultas donde tu marca es mencionada |
| **Citation Frequency** | Número de veces que tu web es citada como fuente |
| **SOV (Share of Voice)** | Cuota de menciones respecto al total de competidores |
| **Sentiment Score** | Puntuación del tono (positivo/neutro/negativo) de menciones |
| **Accuracy Rate** | Porcentaje de información correcta sobre tu marca |

### 11.2 Términos de LLMs

| Término | Definición |
|---------|------------|
| **LLM (Large Language Model)** | Modelo de lenguaje de gran escala para generar texto coherente |
| **Token** | Unidad básica de texto procesada por LLMs |
| **Prompt** | Instrucción o consulta enviada al LLM |
| **RAG (Retrieval-Augmented Generation)** | Técnica que combina búsqueda con generación |
| **Embedding** | Representación vectorial de texto que captura significado semántico |

### 11.3 Términos Técnicos

| Término | Definición |
|---------|------------|
| **GEO** | Generative Engine Optimization - Optimización para motores de IA generativa |
| **AEO** | Answer Engine Optimization - Optimización para respuestas directas |
| **AIO** | Artificial Intelligence Optimization - Optimización para sistemas de IA |
| **SXO** | Search Experience Optimization - Optimización centrada en experiencia de búsqueda |
| **Zero-Click** | Búsqueda donde el usuario obtiene respuesta sin hacer clic |
| **E-E-A-T** | Experience, Expertise, Authoritativeness, Trustworthiness |
| **Schema Markup** | Vocabulario de datos estructurados para motores de búsqueda |
| **BIS** | Brand Impact Score - Métrica de impacto total de marca en IA |
| **SOBV** | Branded Share of Voice - Porcentaje de menciones de marca en categoría |

### 11.4 Términos de Negocio

| Término | Definición |
|---------|------------|
| **Awareness** | Conocimiento o reconocimiento de marca |
| **Funnel** | Embudo de etapas del proceso de conversión |
| **ROI** | Return on Investment - Retorno de la inversión |
| **Brand Safety** | Protección contra asociaciones negativas |
| **KPI** | Key Performance Indicator - Indicador clave de rendimiento |

### 11.5 Acrónimos

| Acrónimo | Significado |
|----------|-------------|
| AEO | Answer Engine Optimization |
| AIO | Artificial Intelligence Optimization |
| BIS | Brand Impact Score |
| BMR | Brand Mention Rate |
| CRI | Churn Risk Indicator |
| E-E-A-T | Experience, Expertise, Authoritativeness, Trustworthiness |
| GEO | Generative Engine Optimization |
| LLM | Large Language Model |
| MSI | Model Sync Index |
| NAS | Narrative Alignment Score |
| NPS | Net Promoter Score |
| PCR | Prompt Coverage Rate |
| RAG | Retrieval-Augmented Generation |
| RCR | Recommendation Conversion Rate |
| SAI | Sentiment Analysis Index |
| S.A.M. | Semantic Alignment Machine |
| SEO | Search Engine Optimization |
| SOBV | Branded Share of Voice |
| SOV | Share of Voice |
| STR | SOV Trend Rate |
| SV | Sentiment Velocity |
| SXO | Search Experience Optimization |
| VM | Visibility Momentum |
| VTS | Visibility Trend Score |

---

## 12. Cheatsheet

### Productos 498AS
| Producto | Función |
|----------|---------|
| GEOradar | Monitorización de visibilidad en LLMs |
| S.A.M. | Semantic Alignment Machine |
| Prompt Atlas | Prompts por persona, funnel y producto |
| GEODesk AI | Dashboard multi-LLM en tiempo real |
| InsightDesk | Análisis NPS y comentarios a escala |
| BLINK | Anonimización de datasets GDPR |
| KONG | Informes avanzados de campañas con IA |
| GEOdoctor.app | Auditoría técnica GEO de páginas web |

### Métricas Clave
| Métrica | Fórmula/Uso |
|---------|-------------|
| Mention Score | Volumen de menciones (≤20 invisible, ≥85 dominancia) |
| Position Score | Posición en respuesta (inicio 1.0, medio 0.3, final 0.7) |
| Sentiment Score | Balance positivo/negativo (≤10 muy neg, ≥90 muy pos) |
| Competitive Score | Tu marca vs promedio competidores |
| Overall Score | 30% Mention + 20% Position + 30% Sentiment + 20% Competitive |
| BIS | Overall Score × 100 |
| SBV | % menciones tu marca / total menciones marcas |
| SOV | % menciones tu marca / total respuestas |

### Metodología 498AS
1. **Modelado** - Diseño del estudio y baseline
2. **Plan** - Ejecución masiva con GEOradar
3. **Ejecución** - Planes de acción GEO
4. **S.A.M.** - Evaluación alineación semántica
5. **Optimización** - GEOdoctor.app páginas web
6. **Reporting** - Optimización continua

### LLMs Principales Monitorizados
- GPT-4 / ChatGPT (OpenAI)
- Gemini (Google)
- Claude (Anthropic)
- LLaMA (Meta)
- Grok (xAI)
- Perplexity AI
- Copilot (Microsoft)

---

## Referencias

### Fuentes Académicas
- **GEO: Generative Engine Optimization** — arXiv:2311.09735 (2023)

### Documentación Oficial
- Google Search Central — AI features, AI Overviews
- OpenAI — Overview of crawlers (GPTBot, OAI-SearchBot)
- Anthropic — Claude crawlers documentation
- Perplexity — Bots documentation

### Datos de Mercado
- CIS España — Barómetro IA 2025
- ONTSI — Indicadores uso IA España
- Gartner, Statista — Proyecciones de mercado IA

### Herramientas de Industria
- BrandRadar, ALLMO, OmniClarity, DataSlayer
- Semrush, Ahrefs, Authoritas
- Search Engine Land, Search Engine Roundtable

### Plataformas 498AS
- **GEOradar** — [georadar.app](https://georadar.app)
- **S.A.M.** — [sam.georadar.app](https://sam.georadar.app)
- **498AS** — [498as.com](https://498as.com)

---

**Manual de Referencia GEO Suite 2026**  
*498AS The AI powerhouse*  
Versión 1.0 | Enero 2026
