# Plan: GEOradar Travel - Sistema de Posicionamiento en IAs para Destinos Turísticos

## Resumen Ejecutivo

**Producto:** GEOradar Travel
**URL:** travel.georadar.app
**Modelo:** Híbrido Service-to-Product
**Target:** DMOs, destinos turísticos, cadenas hoteleras regionales

---

## 1. Definición del Producto

### 1.1 Propuesta de Valor

> "Descubre cómo ChatGPT, Gemini y Perplexity perciben tu destino frente a la competencia, y optimiza para ser la primera recomendación cuando millones de viajeros preguntan 'dónde debería ir de vacaciones'."

### 1.2 Diferenciación vs GEOradar (marcas)

| Aspecto | GEOradar (Marcas) | GEOradar Travel (Destinos) |
|---------|-------------------|----------------------------|
| **Entidad** | Empresa/producto | Territorio + ecosistema |
| **Competencia** | Otras marcas | Otros destinos similares |
| **Prompts** | Por producto/servicio | Por tipo de viaje/viajero |
| **Estacionalidad** | Variable | Muy alta (temporadas) |
| **Stakeholders** | Internos | Múltiples (hoteles, atracciones, gobierno) |

---

## 2. Arquitectura de Producto

### 2.1 Familia GEOradar (Subdominios)

```
georadar.app                → Hub central / marcas corporativas
├── travel.georadar.app     → Destinos turísticos (este proyecto)
├── finance.georadar.app    → Banca/Seguros (futuro)
├── retail.georadar.app     → Retail/FMCG (futuro)
└── health.georadar.app     → Healthcare (futuro)
```

### 2.2 Módulos Específicos Travel

1. **Prompt Atlas Turístico** - 500+ prompts por destino
   - Inspiración: "Best destinations for [tipo viaje] in [región]"
   - Planificación: "Plan a [X] day trip to [destino]"
   - Comparación: "[Destino A] vs [Destino B]"
   - Específicos: "Best beaches/food/culture in [destino]"

2. **Traveler Personas** - Segmentación por tipo de viajero
   - Solo Traveler, Family, Couple/Romantic
   - Adventure Seeker, Budget, Luxury
   - Cultural Explorer, Foodie, Digital Nomad, Senior

3. **S.A.M. Destinations** - Alineación semántica turística
   - Gap Analysis: atributos DMO vs percepción LLMs
   - Perception Mismatch Report
   - Opportunity Map

4. **Competitive Intelligence Turístico**
   - Competitive sets dinámicos por contexto
   - Head-to-Head Analysis entre destinos
   - Emerging Threats tracker

5. **Seasonal & Event Intelligence**
   - Dashboard temporal (alta/baja temporada)
   - Event Visibility Tracker
   - Alertas estacionales

---

## 3. Métricas Específicas Turismo

### 3.1 Métricas Core Adaptadas

| Métrica GEOradar | Adaptación Travel |
|------------------|-------------------|
| Mention Score | **Destination Mention Score** |
| Position Score | **Recommendation Position** |
| Sentiment Score | **Traveler Sentiment** |
| Competitive Score | **Destination Competitive Index** |
| Overall Score | **Destination Health Score** |
| SOV | **Destination Share of Voice** |

### 3.2 Métricas Nuevas

| Métrica | Definición |
|---------|------------|
| **Attribute Alignment Score** | Alineación atributos deseados vs percibidos |
| **Experience Diversity Index** | Variedad de experiencias mencionadas |
| **Seasonal Visibility Delta** | Diferencia visibilidad alta/baja temporada |
| **Bucket List Index** | Frecuencia como "must-visit" |
| **Safety Perception Score** | Percepción de seguridad |
| **Sustainability Score** | Asociación con turismo sostenible |
| **Ecosystem Coherence Rate** | Consistencia entre stakeholders |

---

## 4. Modelo de Negocio

### 4.1 Tracción Actual (Validado)

| Cliente | Tipo | Estado | Aprendizajes |
|---------|------|--------|--------------|
| **PortAventura** | Atracción | Completado | Case study disponible |
| **Castelldefels** | Ayuntamiento | Presentación 21/01 | Validación sector público local |
| **Iberostar** | Cadena hotelera | Parametrización | Cliente más avanzado, referencia enterprise |
| **Mataró** | Ayuntamiento | Próximo | Pipeline activo |

**Insight clave:** Budget actual <20K EUR por proyecto. Ajustar pricing a realidad de mercado.

### 4.2 Pricing (Floor: 13.000 EUR)

#### Tier 1: GEO Audit Destino (Mínimo)
| Componente | Precio |
|------------|--------|
| **Audit Completo** | 13.000 EUR |
| **Incluye:** Análisis visibilidad, benchmark competitivo, plan de acción |

#### Tier 2: GEO Program Anual (Regional)
| Componente | Precio |
|------------|--------|
| **Programa anual** | 24.900 - 34.900 EUR |
| **Incluye:** Audit inicial + monitorización trimestral + reporting |

#### Tier 3: GEO Enterprise (Nacional/Cadenas)
| Componente | Precio |
|------------|--------|
| **Programa estratégico** | 49.900 - 99.900 EUR |
| **Incluye:** Multi-destino, consulting estratégico, reporting ejecutivo |

### 4.3 Partner Program (Agencias)

| Aspecto | Detalle |
|---------|---------|
| **Modelo** | Agencias venden + dan soporte, 498AS provee tecnología |
| **Comisión partner** | % sobre venta (definir tier) |
| **Soporte** | Partner da soporte nivel 1, 498AS nivel 2 |
| **Requisitos partner** | Certificación, volumen mínimo, exclusividad opcional |
| **Beneficios 498AS** | Escala sin headcount, capilaridad, foco en producto |

**Partners Target:**
- Agencias marketing turístico especializadas
- Consultoras de turismo (THR, Mabrian, etc.)
- Agencias digitales con vertical turismo

### 4.3 Estrategia de Escalado

```
AHORA (Q1 2026): VALIDACIÓN COMPLETADA
├── 4 clientes en pipeline
├── Case study PortAventura disponible
├── Pricing validado <20K segment
└── Próximo objetivo: DMO nacional

Q2-Q3 2026: EXPANSIÓN REGIONAL
├── 10-15 clientes activos
├── Mix: 60% local, 30% regional, 10% enterprise
├── Revenue target: 150-200K EUR
└── Productizar: Dashboard travel.georadar.app

Q4 2026 - 2027: NACIONAL + INTERNACIONAL
├── DMO nacional como cliente ancla
├── Expansión: Portugal, Francia, Italia
├── Revenue target: 400-600K EUR
└── Partner program para agencias turísticas
```

---

## 5. Go-to-Market

### 5.1 Clientes Actuales y Pipeline

| Cliente | Tipo | Estado | Próximo paso |
|---------|------|--------|--------------|
| **PortAventura** | Atracción | Completado | Convertir en case study |
| **Iberostar** | Cadena hotelera | Parametrización | Cerrar como referencia enterprise |
| **Castelldefels** | Ayuntamiento | Presentación hoy | Cierre y seguimiento |
| **Mataró** | Ayuntamiento | Pipeline | Propuesta |

### 5.2 Targets Prioritarios (Q1-Q2 2026)

**DMOs Regionales (primer objetivo):**
- Turisme de Catalunya
- Turismo Andalucía
- Turisme Comunitat Valenciana
- Basquetour

**DMOs Nacionales (objetivo estratégico):**
- Turespaña (España)
- Turismo de Portugal
- Atout France (Francia)

### 5.3 Partnerships Estratégicos

| Partner | Valor | Acción |
|---------|-------|--------|
| **SEGITTUR** | Credibilidad + acceso DMOs | Presentar propuesta colaboración |
| **Exceltur** | Network sector privado | Evento/webinar conjunto |
| **FITUR 2027** | Visibilidad internacional | Reservar presencia |
| **Agencias turismo** | Canal de distribución | Partner program Q3 |

---

## 6. Roadmap de Implementación

### Fase 0: COMPLETADA - Validación de Mercado

- [x] Piloto PortAventura completado
- [x] Metodología adaptada a turismo
- [x] Pricing validado (<20K segment)
- [x] Pipeline activo (Castelldefels, Iberostar, Mataró)

### Fase 1: ACTUAL - Sprint 2 Semanas (Ene-Feb 2026)

**Objetivo:** Assets completos para venta y demostración

**Semana 1 - Producto:**
- [ ] Landing page travel.georadar.app
- [ ] Informe ejemplo con datos dummy
- [ ] Dashboard mockup/ejemplo
- [ ] Documentación propuesta valor

**Semana 2 - Comercial:**
- [ ] Plan comercial vertical Travel
- [ ] Plan de partners Travel
- [ ] Template case study (para PortAventura)
- [ ] Kit de materiales de venta

### Fase 2: Expansión Regional (Q2-Q3 2026)

**Objetivo:** 10-15 clientes, conseguir DMO nacional

- [ ] Outreach a DMOs autonómicos (Catalunya, Andalucía, Valencia)
- [ ] Partnership con SEGITTUR / Exceltur
- [ ] Dashboard de monitorización para clientes
- [ ] 2-3 clientes internacionales (Portugal natural)
- [ ] **Target prioritario:** Turisme de Catalunya o equivalente

### Fase 3: Nacional + Internacional (Q4 2026 - 2027)

**Objetivo:** DMO nacional como cliente ancla

- [ ] Propuesta a Turespaña / equivalente
- [ ] Expansión Francia, Italia
- [ ] Partner program para agencias turísticas
- [ ] Presencia FITUR 2027

### Hitos Clave

| Hito | Fecha Target | Indicador |
|------|--------------|-----------|
| travel.georadar.app live | Feb 2026 | URL funcional |
| 5 clientes pagando | Mar 2026 | Contratos firmados |
| Primer DMO regional | Abr 2026 | Turisme Catalunya o similar |
| 100K EUR revenue acumulado | Jun 2026 | Facturación |
| DMO nacional en pipeline | Sep 2026 | Propuesta enviada |

---

## 7. Entregables - Sprint 2 Semanas

### Timeline: 2 Semanas de Implementación

```
SEMANA 1: Assets de Producto
├── Landing page travel.georadar.app
├── Informe ejemplo (datos dummy)
├── Dashboard mockup/ejemplo
└── Propuesta valor documentada

SEMANA 2: Assets Comerciales
├── Plan comercial vertical Travel
├── Plan de partners Travel
├── Case study template
└── Materiales de venta
```

### Entregable 1: Landing Page Vertical

**URL:** travel.georadar.app

| Sección | Contenido |
|---------|-----------|
| Hero | Propuesta valor + CTA |
| Problema | Por qué destinos necesitan GEO |
| Solución | Qué ofrece GEOradar Travel |
| Métricas | KPIs específicos turismo |
| Proceso | Cómo funciona (fases) |
| Pricing | Tiers (13K+ EUR) |
| Casos éxito | Placeholder → PortAventura cuando esté |
| CTA | Contacto / Demo |

### Entregable 2: Informe Ejemplo (Datos Dummy)

| Componente | Descripción |
|------------|-------------|
| **Destino ficticio** | "Costa Mediterránea" o similar |
| **Métricas completas** | Todas las métricas Travel con valores ejemplo |
| **Benchmark** | Comparativa con 3-4 destinos competidores |
| **Insights** | Hallazgos clave (redactados) |
| **Plan de acción** | Recomendaciones priorizadas |
| **Formato** | PDF profesional estilo 498AS |

### Entregable 3: Dashboard Mockup

| Vista | Contenido |
|-------|-----------|
| **Overview** | KPIs principales, tendencia, alertas |
| **Por LLM** | Visibilidad en cada modelo (ChatGPT, Gemini, etc.) |
| **Competitivo** | Benchmark vs competidores |
| **Atributos** | Percepción por atributo turístico |
| **Temporal** | Evolución y estacionalidad |

### Entregable 4: Plan Comercial Travel

| Sección | Contenido |
|---------|-----------|
| **Target segments** | DMOs, ayuntamientos, cadenas, agencias |
| **Buyer personas** | Perfiles de decisor por segmento |
| **Proceso de venta** | Fases, materiales, tiempos |
| **Pricing & packaging** | Tiers, upsells, descuentos |
| **Objections handling** | Respuestas a objeciones comunes |
| **Métricas comerciales** | Pipeline, conversión, ciclo venta |

### Entregable 5: Plan de Partners Travel

| Sección | Contenido |
|---------|-----------|
| **Modelo de partnership** | Tipos de partner, requisitos |
| **Comisiones** | Estructura de revenue share |
| **Soporte** | Quién hace qué (partner vs 498AS) |
| **Onboarding partner** | Proceso de certificación |
| **Materiales partner** | Kit de venta white-label |
| **Partners target** | Lista de agencias/consultoras objetivo |

---

## 8. Estructura Presentación Producto Travel

### Deck Comercial GEOradar Travel (15-20 slides)

```
BLOQUE 1: CONTEXTO Y PROBLEMA (4 slides)
────────────────────────────────────────

Slide 1: PORTADA
├── GEOradar Travel
├── "Posiciona tu destino en la mente de la IA"
├── travel.georadar.app
└── Logo 498AS

Slide 2: EL CAMBIO DE PARADIGMA
├── Dato: "12.7M españoles usan ChatGPT regularmente"
├── Dato: "60% de búsquedas son zero-click"
├── Visual: Usuario preguntando a ChatGPT "¿Dónde ir de vacaciones?"
└── Mensaje: "Los viajeros ya no buscan, preguntan"

Slide 3: EL PROBLEMA PARA DESTINOS
├── "¿Qué dice ChatGPT cuando le preguntan por tu destino?"
├── Captura real de prompt sobre destino
├── Problemas:
│   ├── No apareces en recomendaciones
│   ├── Apareces con atributos incorrectos
│   ├── Tu competencia domina las respuestas
│   └── Información desactualizada o errónea
└── Pregunta: "¿Controlas tu narrativa en IA?"

Slide 4: EL COSTE DE LA INVISIBILIDAD
├── "Si la IA no te recomienda, no existes"
├── Estadísticas de impacto en decisiones de viaje
├── Ejemplo comparativo: Destino visible vs invisible
└── CTA: "Es momento de actuar"


BLOQUE 2: LA SOLUCIÓN (4 slides)
────────────────────────────────

Slide 5: PRESENTAMOS GEORADAR TRAVEL
├── "El sistema de posicionamiento en IA para destinos turísticos"
├── Qué es: Plataforma de análisis y optimización
├── Para quién: DMOs, destinos, cadenas hoteleras
└── Resultado: Visibilidad, control, competitividad

Slide 6: CÓMO FUNCIONA (Visual del proceso)
├── PASO 1: AUDITORÍA
│   └── Analizamos cómo te perciben ChatGPT, Gemini, Perplexity...
├── PASO 2: BENCHMARK
│   └── Te comparamos con tus competidores directos
├── PASO 3: PLAN DE ACCIÓN
│   └── Recomendaciones priorizadas para mejorar
└── PASO 4: MONITORIZACIÓN
    └── Seguimiento continuo de tu evolución

Slide 7: QUÉ ANALIZAMOS
├── Visual de métricas principales:
│   ├── Destination Mention Score
│   ├── Recommendation Position
│   ├── Traveler Sentiment
│   ├── Competitive Index
│   └── Attribute Alignment
├── Por tipo de viajero (familias, parejas, aventureros...)
├── Por temporada (alta, baja, eventos)
└── Por LLM (ChatGPT, Gemini, Claude, Perplexity...)

Slide 8: QUÉ OBTIENES
├── INFORME EJECUTIVO
│   └── Análisis completo con insights accionables
├── BENCHMARK COMPETITIVO
│   └── Tu posición vs competidores
├── PLAN DE ACCIÓN
│   └── Recomendaciones priorizadas por impacto
├── DASHBOARD (opcional)
│   └── Monitorización en tiempo real
└── Visual de ejemplo de informe


BLOQUE 3: DIFERENCIACIÓN (3 slides)
───────────────────────────────────

Slide 9: POR QUÉ GEORADAR TRAVEL
├── ESPECIALIZADO EN TURISMO
│   └── Prompts, métricas y análisis diseñados para destinos
├── MULTI-LLM
│   └── Analizamos todos los modelos que usan viajeros
├── ACCIONABLE
│   └── No solo datos, planes de mejora concretos
└── PROBADO
    └── Clientes reales con resultados medibles

Slide 10: GEORADAR vs ALTERNATIVAS
├── Tabla comparativa:
│   ├── vs SEO tradicional: "SEO no controla lo que dice ChatGPT"
│   ├── vs Social listening: "No mide IAs generativas"
│   ├── vs Hacer nada: "Pierdes terreno cada día"
│   └── vs Herramientas genéricas: "No entienden turismo"
└── Mensaje: "La única solución diseñada para destinos"

Slide 11: QUIÉN ESTÁ DETRÁS
├── 498AS Innovation Lab
├── Track record: Sabadell, CaixaBank, Danone, Ford, LIDL...
├── Especialistas en AI Visibility desde 2024
└── georadar.app: plataforma líder en España


BLOQUE 4: RESULTADOS Y PRUEBAS (3 slides)
─────────────────────────────────────────

Slide 12: CASO DE ÉXITO (cuando esté disponible)
├── [CLIENTE]: PortAventura / Iberostar
├── SITUACIÓN INICIAL
│   └── Métricas antes
├── ACCIONES REALIZADAS
│   └── Qué hicimos
├── RESULTADOS
│   └── Métricas después (% mejora)
└── TESTIMONIAL
    └── Quote del cliente

Slide 13: NUESTROS CLIENTES TRAVEL
├── Logos: PortAventura, Iberostar, Castelldefels, Mataró
├── "Destinos que ya controlan su narrativa en IA"
└── (Actualizar según pipeline)

Slide 14: EJEMPLO DE ANÁLISIS
├── Captura real de informe (datos anonimizados o dummy)
├── Métricas clave destacadas
├── Ejemplo de insight accionable
└── "Esto es lo que descubrirás de tu destino"


BLOQUE 5: OFERTA Y CIERRE (3-4 slides)
──────────────────────────────────────

Slide 15: NUESTRA OFERTA
├── OPCIÓN 1: GEO AUDIT DESTINO
│   ├── Auditoría completa one-time
│   ├── Benchmark competitivo
│   ├── Plan de acción
│   └── Desde 13.000 EUR
├── OPCIÓN 2: GEO PROGRAM ANUAL
│   ├── Audit + monitorización trimestral
│   ├── Reporting continuo
│   └── Desde 24.900 EUR/año
└── OPCIÓN 3: GEO ENTERPRISE
    ├── Programa estratégico completo
    ├── Múltiples destinos/mercados
    └── Desde 49.900 EUR/año

Slide 16: PROCESO DE TRABAJO
├── SEMANA 1-2: Configuración
│   └── Definición de alcance, competidores, prompts
├── SEMANA 3-4: Análisis
│   └── Ejecución de auditoría completa
├── SEMANA 5: Entrega
│   └── Informe + presentación de resultados
└── ONGOING: Seguimiento (si aplica)
    └── Monitorización y reporting

Slide 17: PRÓXIMOS PASOS
├── 1. Reunión de alcance (30 min)
├── 2. Propuesta personalizada
├── 3. Kick-off proyecto
└── CTA: "Agenda tu diagnóstico gratuito"

Slide 18: CONTACTO
├── travel.georadar.app
├── info@498as.com
├── Logo 498AS + ZOOPA
└── "Posiciona tu destino en la mente de la IA"
```

### Variantes del Deck

| Variante | Ajustes | Uso |
|----------|---------|-----|
| **Versión corta (10 slides)** | Solo bloques 1, 2 y 5 | Primer contacto, emails |
| **Versión DMO público** | Énfasis en impacto turístico regional | Ayuntamientos, consejerías |
| **Versión cadena hotelera** | Énfasis en ocupación y reservas | Iberostar, Meliá |
| **Versión agencia partner** | Incluir modelo de partnership | Captación partners |

### Assets Complementarios al Deck

| Asset | Descripción | Formato |
|-------|-------------|---------|
| **One-pager** | Resumen 1 página para dejar | PDF A4 |
| **Video demo** | 2-3 min explicando el producto | MP4/link |
| **Informe ejemplo** | Muestra de entregable real | PDF |
| **ROI calculator** | Estimador de impacto | Excel/web |

### Archivos Críticos del Proyecto Base

- `/Users/cop/Documents/claudecode/georadar_metrics/GEO_Suite_Manual.md` - Manual completo GEO Suite
- `/Users/cop/Documents/claudecode/georadar_metrics/docs/metricas-kpis-visibilidad-ia.md` - KPIs base
- `/Users/cop/Documents/claudecode/georadar_metrics/index.html` - Patrón de implementación

---

## 8. Decisiones Pendientes

| Decisión | Opciones | Recomendación |
|----------|----------|---------------|
| Nombre comercial | GEOradar Travel / GEO Destinations / GEO Tourism | **GEOradar Travel** |
| Primer cliente piloto | Iberostar / PortAventura / DMO | Iberostar (relación existente) |
| Idioma inicial | Solo ES / ES+EN | **ES+EN** (turismo es global) |
| Hosting subdominio | Mismo server / Separado | Separado (independencia) |

---

## 9. Siguiente Paso

Una vez aprobado este plan, comenzar por:

1. **Crear Product Brief** - Documento ejecutivo para alinear equipo
2. **Diseñar Prompt Atlas v1** - Core del producto diferenciador
3. **Mockup Dashboard** - Visualización de métricas turismo

---

## 10. Familia de Verticales GEO

### 10.1 Arquitectura de Verticales

```
georadar.app                    → Hub central / Core para marcas
├── travel.georadar.app         → Turismo (ACTIVA)
├── finance.georadar.app        → Banca, Seguros, Fintech
├── retail.georadar.app         → Retail, FMCG, E-commerce
├── health.georadar.app         → Healthcare, Pharma
├── auto.georadar.app           → Automoción
└── energy.georadar.app         → Energía, Utilities
```

### 10.2 Priorización de Verticales

| Vertical | Prioridad | Razón | Clientes potenciales |
|----------|-----------|-------|---------------------|
| **Travel** | 1 - ACTIVA | Pipeline existente, validación completada | DMOs, cadenas, atracciones |
| **Finance** | 2 | Clientes existentes (Sabadell, CaixaBank), alto ticket | Bancos, aseguradoras, fintech |
| **Retail** | 3 | Clientes existentes (Danone, LIDL), volumen alto | FMCG, retailers, e-commerce |
| **Health** | 4 | Cliente existente (AstraZeneca, Adeslas) | Pharma, healthcare, hospitales |
| **Auto** | 5 | Cliente existente (Ford) | OEMs, concesionarios |
| **Energy** | 6 | Cliente existente (Veolia) | Utilities, renovables |

### 10.3 Patrón Replicable por Vertical

Cada vertical sigue el mismo framework de productización:

| Componente | Adaptación por Vertical |
|------------|------------------------|
| **Prompt Atlas** | Prompts específicos del sector |
| **Métricas** | KPIs adaptados (ej: Finance → Trust Score, Compliance Score) |
| **Personas** | Buyer personas del sector (ej: Retail → Shopper personas) |
| **Competidores** | Sets competitivos por categoría |
| **Atributos** | Atributos clave del sector |
| **Landing** | {vertical}.georadar.app |
| **Plan comercial** | Específico por vertical |
| **Plan partners** | Agencias/consultoras del sector |

### 10.4 Verticales Detalladas

#### finance.georadar.app

| Aspecto | Detalle |
|---------|---------|
| **Target** | Bancos, aseguradoras, fintech, gestoras |
| **Prompts ejemplo** | "Best bank for mortgages in Spain", "Safest insurance company" |
| **Métricas únicas** | Trust Score, Compliance Perception, Security Perception |
| **Personas** | Ahorrador, Inversor, Primera hipoteca, Jubilado, Empresario |
| **Clientes potenciales** | Banco Sabadell, CaixaBank, Adeslas, Mapfre |
| **Floor pricing** | 15.000 EUR (regulación → alto valor) |

#### retail.georadar.app

| Aspecto | Detalle |
|---------|---------|
| **Target** | FMCG, supermercados, e-commerce, marcas consumo |
| **Prompts ejemplo** | "Best yogurt brand for kids", "Where to buy organic food" |
| **Métricas únicas** | Shelf Position Score, Category SOV, Sustainability Perception |
| **Personas** | Shopper precio, Shopper calidad, Eco-conscious, Familiar |
| **Clientes potenciales** | Danone, LIDL, Coca-Cola, Nestlé |
| **Floor pricing** | 13.000 EUR |

#### health.georadar.app

| Aspecto | Detalle |
|---------|---------|
| **Target** | Pharma, hospitales, clínicas, healthtech |
| **Prompts ejemplo** | "Best treatment for diabetes", "Top hospitals in Barcelona" |
| **Métricas únicas** | Medical Authority Score, Patient Trust Index, Efficacy Perception |
| **Personas** | Paciente crónico, Cuidador, Profesional salud |
| **Clientes potenciales** | AstraZeneca, Adeslas, hospitales privados |
| **Floor pricing** | 18.000 EUR (regulación estricta) |

### 10.5 Roadmap de Verticales

```
2026 Q1-Q2: Travel (ACTIVA)
├── Landing + assets completos
├── 10+ clientes
└── Modelo validado y replicable

2026 Q3: Finance
├── Adaptar framework Travel → Finance
├── Pilotos con Sabadell/CaixaBank
└── Landing finance.georadar.app

2026 Q4: Retail
├── Adaptar framework
├── Pilotos con Danone/LIDL
└── Landing retail.georadar.app

2027: Health + Auto + Energy
├── Verticales adicionales según demanda
├── Partner program por vertical
└── Escala internacional
```

### 10.6 Entregables por Vertical (Template)

Cada nueva vertical requiere:

| Entregable | Timeline |
|------------|----------|
| Landing {vertical}.georadar.app | Semana 1 |
| Prompt Atlas vertical | Semana 1 |
| Informe ejemplo (dummy) | Semana 1 |
| Dashboard mockup | Semana 1 |
| Plan comercial | Semana 2 |
| Plan partners | Semana 2 |
| Kit de ventas | Semana 2 |

**Inversión por vertical:** ~2 semanas + recursos existentes de Travel como base

---

*Plan generado: 2026-01-21*
*Proyecto: 498AS Innovation Lab / ZOOPA*
