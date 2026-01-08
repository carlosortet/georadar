#!/usr/bin/env python3
"""
GEO Suite 2026 Cheatsheet PDF Generator
498 Answer Specialist | georadar.app
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.lib.colors import HexColor, white, black
from reportlab.pdfgen import canvas
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os

# Colors - 498AS Palette
DARK_BG = HexColor('#212529')
DARK_SECONDARY = HexColor('#343A40')
GRAY_TEXT = HexColor('#6C757D')
GRAY_LIGHT = HexColor('#ADB5BD')
LIGHT_BG = HexColor('#F8F9FA')
BORDER_LIGHT = HexColor('#E9ECEF')
ACCENT_GREEN = HexColor('#00FF88')
ACCENT_GREEN_DARK = HexColor('#00CC6A')
ACCENT_BLUE = HexColor('#00D4FF')
ACCENT_BLUE_DARK = HexColor('#00A8CC')

def draw_gradient_line(c, x1, y1, x2, y2, height=3):
    """Draw a gradient line from green to blue"""
    width = x2 - x1
    steps = 50
    step_width = width / steps
    for i in range(steps):
        # Interpolate between green and blue
        ratio = i / steps
        r = int(0 + (0 - 0) * ratio)
        g = int(255 + (212 - 255) * ratio)
        b = int(136 + (255 - 136) * ratio)
        c.setFillColorRGB(r/255, g/255, b/255)
        c.rect(x1 + i * step_width, y1, step_width + 1, height, fill=1, stroke=0)

def create_cheatsheet_pdf(output_path):
    """Create the GEO Suite 2026 Cheatsheet PDF"""
    
    # A4 dimensions
    width, height = A4  # 595.27 x 841.89 points
    
    c = canvas.Canvas(output_path, pagesize=A4)
    c.setTitle("GEO Suite 2026 Cheatsheet | 498 Answer Specialist")
    c.setAuthor("498 Answer Specialist")
    c.setSubject("Generative Engine Optimization Quick Reference")
    
    margin = 15 * mm
    content_width = width - 2 * margin
    col_width = content_width / 3
    
    # ==========================================
    # HEADER
    # ==========================================
    header_height = 55 * mm
    header_y = height - header_height
    
    # Dark header background
    c.setFillColor(DARK_BG)
    c.rect(0, header_y, width, header_height, fill=1, stroke=0)
    
    # Gradient line at top
    draw_gradient_line(c, 0, height - 3, width, height - 3, 3)
    
    # Logo text "498AS_" in top left corner with typewriter style
    c.setFillColor(ACCENT_GREEN)
    c.setFont("Courier-Bold", 18)
    c.drawString(margin, height - 18*mm, "498AS_")
    c.setFillColor(GRAY_LIGHT)
    c.setFont("Helvetica", 7)
    c.drawString(margin, height - 24*mm, "THE AI POWERHOUSE")
    
    # Title
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 28)
    c.drawCentredString(width/2, height - 25*mm, "GEO Suite 2026")
    
    # Subtitle
    c.setFillColor(ACCENT_GREEN)
    c.setFont("Helvetica", 14)
    c.drawCentredString(width/2, height - 33*mm, "Cheatsheet — Quick Reference")
    
    # Tagline
    c.setFillColor(GRAY_LIGHT)
    c.setFont("Helvetica", 10)
    c.drawCentredString(width/2, height - 42*mm, "Generative Engine Optimization | Manual de Referencia Completo")
    
    # Version
    c.setFont("Helvetica", 9)
    c.drawCentredString(width/2, height - 50*mm, "498 Answer Specialist | 2026")
    
    # ==========================================
    # CONTENT AREA
    # ==========================================
    content_top = header_y - 8*mm
    footer_height = 18 * mm
    content_bottom = footer_height + 5*mm
    
    # Column positions
    col1_x = margin
    col2_x = margin + col_width + 3*mm
    col3_x = margin + 2*col_width + 6*mm
    
    # ==========================================
    # COLUMN 1: PRODUCTOS 498AS
    # ==========================================
    y = content_top
    
    # Section header
    c.setFillColor(GRAY_TEXT)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(col1_x, y, "PRODUCTOS 498AS")
    
    # Green underline
    c.setStrokeColor(ACCENT_GREEN)
    c.setLineWidth(2)
    c.line(col1_x, y - 2, col1_x + 45*mm, y - 2)
    
    y -= 12*mm
    
    # Products list
    products = [
        ("GEOradar", "Monitorización visibilidad LLMs"),
        ("S.A.M.", "Semantic Alignment Machine"),
        ("Prompt Atlas", "Prompts por persona/funnel/producto"),
        ("GEOdoctor.app", "Auditoría técnica GEO páginas web"),
        ("GEODesk AI", "Dashboard multi-LLM tiempo real"),
        ("InsightDesk", "Análisis NPS y comentarios"),
        ("BLINK", "Anonimización datasets GDPR"),
        ("KONG", "Informes avanzados campañas IA"),
    ]
    
    for name, desc in products:
        c.setFillColor(black)
        c.setFont("Helvetica-Bold", 9)
        c.drawString(col1_x, y, name)
        c.setFillColor(GRAY_TEXT)
        c.setFont("Helvetica", 8)
        c.drawString(col1_x, y - 10, desc)
        y -= 18
    
    y -= 8
    
    # LLMs Monitorizados
    c.setFillColor(ACCENT_BLUE)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(col1_x, y, "LLMs MONITORIZADOS")
    y -= 10
    
    llms = ["GPT-4 / ChatGPT (OpenAI)", "Gemini (Google)", "Claude (Anthropic)", 
            "LLaMA (Meta)", "Grok (xAI)", "Perplexity AI", "Copilot (Microsoft)"]
    
    c.setFillColor(GRAY_TEXT)
    c.setFont("Helvetica", 8)
    for llm in llms:
        c.setFillColor(ACCENT_GREEN)
        c.drawString(col1_x, y, "→")
        c.setFillColor(DARK_BG)
        c.drawString(col1_x + 8, y, llm)
        y -= 10
    
    y -= 10
    
    # Methodology box
    box_height = 35 * mm
    box_y = content_bottom + 5*mm
    
    c.setFillColor(DARK_BG)
    c.roundRect(col1_x, box_y, col_width - 3*mm, box_height, 5, fill=1, stroke=0)
    
    c.setFillColor(ACCENT_GREEN)
    c.setFont("Helvetica-Bold", 7)
    c.drawString(col1_x + 5, box_y + box_height - 10, "METODOLOGÍA 498AS")
    
    steps = ["1 Modelado", "2 GEOradar", "3 Plan GEO", "4 S.A.M.", "5 GEOdoctor", "6 Reporting"]
    step_y = box_y + box_height - 22
    step_x = col1_x + 5
    
    for i, step in enumerate(steps):
        # Step badge
        c.setFillColor(HexColor('#3D4349'))
        c.roundRect(step_x, step_y, 42, 12, 3, fill=1, stroke=0)
        
        # Number circle
        c.setFillColor(ACCENT_GREEN)
        c.circle(step_x + 7, step_y + 6, 5, fill=1, stroke=0)
        c.setFillColor(black)
        c.setFont("Helvetica-Bold", 7)
        c.drawCentredString(step_x + 7, step_y + 4, step[0])
        
        # Step name
        c.setFillColor(white)
        c.setFont("Helvetica", 7)
        c.drawString(step_x + 14, step_y + 4, step[2:])
        
        if i == 2:
            step_y -= 14
            step_x = col1_x + 5
        else:
            step_x += 45
    
    # ==========================================
    # COLUMN 2: MÉTRICAS PROPIETARIAS
    # ==========================================
    y = content_top
    
    # Section header with badge
    c.setFillColor(GRAY_TEXT)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(col2_x, y, "MÉTRICAS PROPIETARIAS")
    
    # Badge
    c.setFillColor(ACCENT_GREEN)
    c.roundRect(col2_x + 58*mm, y - 2, 18, 10, 3, fill=1, stroke=0)
    c.setFillColor(black)
    c.setFont("Helvetica-Bold", 6)
    c.drawCentredString(col2_x + 67*mm, y, "498AS")
    
    # Green underline
    c.setStrokeColor(ACCENT_GREEN)
    c.setLineWidth(2)
    c.line(col2_x, y - 4, col2_x + 55*mm, y - 4)
    
    y -= 12*mm
    
    # Metrics
    metrics_prop = [
        ("Brand Mention Rate (BMR)", "% menciones / consultas"),
        ("Mention Sentiment", "-1 (neg) → +1 (pos)"),
        ("Position Score", "5 (1º) → 1 (5º+)"),
        ("Source Authority Index", "Calidad fuentes citadas"),
        ("Response Consistency", "% coherencia respuestas"),
        ("Competitor Share", "Tu SOV vs competencia"),
        ("Visibility Trend (VTS)", "Δ% visibilidad temporal"),
        ("Prompt Coverage (PCR)", "% prompts con presencia"),
        ("Model Sync Index (MSI)", "Coherencia entre LLMs"),
        ("Narrative Alignment (NAS)", "Alineación narrativa"),
    ]
    
    for name, formula in metrics_prop:
        # Metric box
        c.setFillColor(LIGHT_BG)
        c.roundRect(col2_x, y - 5, col_width - 3*mm, 18, 4, fill=1, stroke=0)
        
        c.setFillColor(black)
        c.setFont("Helvetica-Bold", 8)
        c.drawString(col2_x + 3, y + 3, name)
        
        c.setFillColor(GRAY_TEXT)
        c.setFont("Helvetica", 7)
        c.drawRightString(col2_x + col_width - 6*mm, y + 3, formula)
        
        y -= 20
    
    # ==========================================
    # COLUMN 3: RATIOS DINÁMICOS + MERCADO
    # ==========================================
    y = content_top
    
    # Section header - Dinámicos
    c.setFillColor(GRAY_TEXT)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(col3_x, y, "RATIOS DINÁMICOS")
    
    # Badge
    c.setFillColor(ACCENT_BLUE)
    c.roundRect(col3_x + 45*mm, y - 2, 22, 10, 3, fill=1, stroke=0)
    c.setFillColor(black)
    c.setFont("Helvetica-Bold", 6)
    c.drawCentredString(col3_x + 56*mm, y, "TEMPORAL")
    
    # Blue underline
    c.setStrokeColor(ACCENT_BLUE)
    c.setLineWidth(2)
    c.line(col3_x, y - 4, col3_x + 43*mm, y - 4)
    
    y -= 12*mm
    
    # Dynamic metrics
    metrics_dyn = [
        ("Sentiment Velocity", "ΔSentiment / Δt"),
        ("Visibility Momentum", "Aceleración visibilidad"),
        ("SOV Trend Rate", "Pendiente SOV"),
        ("Churn Risk Indicator", "0-100% riesgo"),
    ]
    
    for name, formula in metrics_dyn:
        c.setFillColor(LIGHT_BG)
        c.roundRect(col3_x, y - 5, col_width - 3*mm, 18, 4, fill=1, stroke=0)
        
        c.setFillColor(black)
        c.setFont("Helvetica-Bold", 8)
        c.drawString(col3_x + 3, y + 3, name)
        
        c.setFillColor(GRAY_TEXT)
        c.setFont("Helvetica", 7)
        c.drawRightString(col3_x + col_width - 6*mm, y + 3, formula)
        
        y -= 20
    
    y -= 8
    
    # Market metrics header
    c.setFillColor(ACCENT_BLUE)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(col3_x, y, "MÉTRICAS DEL MERCADO")
    
    # Badge
    c.setFillColor(BORDER_LIGHT)
    c.roundRect(col3_x + 52*mm, y - 2, 22, 10, 3, fill=1, stroke=0)
    c.setFillColor(GRAY_TEXT)
    c.setFont("Helvetica-Bold", 6)
    c.drawCentredString(col3_x + 63*mm, y, "ESTÁNDAR")
    
    y -= 12
    
    metrics_mkt = [
        ("Citation Frequency", "Nº citas como fuente"),
        ("Share of Voice (SOV)", "% menciones totales"),
        ("AI Visibility Rate", "Aparición AI Overviews"),
        ("Attribution Rate", "% con enlace/atribución"),
        ("Response Accuracy", "% info correcta"),
    ]
    
    for name, formula in metrics_mkt:
        c.setFillColor(LIGHT_BG)
        c.roundRect(col3_x, y - 5, col_width - 3*mm, 18, 4, fill=1, stroke=0)
        
        c.setFillColor(black)
        c.setFont("Helvetica-Bold", 8)
        c.drawString(col3_x + 3, y + 3, name)
        
        c.setFillColor(GRAY_TEXT)
        c.setFont("Helvetica", 7)
        c.drawRightString(col3_x + col_width - 6*mm, y + 3, formula)
        
        y -= 20
    
    y -= 8
    
    # Acronyms
    c.setFillColor(ACCENT_BLUE)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(col3_x, y, "ACRÓNIMOS CLAVE")
    y -= 12
    
    acronyms = [
        ("GEO", "Generative Engine Optimization"),
        ("AIO", "AI Optimization"),
        ("AEO", "Answer Engine Optimization"),
        ("SXO", "Search Experience Optimization"),
        ("E-E-A-T", "Experience, Expertise, Auth, Trust"),
        ("RAG", "Retrieval-Augmented Generation"),
    ]
    
    c.setFont("Helvetica", 7)
    for acr, meaning in acronyms:
        c.setFillColor(ACCENT_GREEN)
        c.drawString(col3_x, y, "→")
        c.setFillColor(black)
        c.setFont("Helvetica-Bold", 7)
        c.drawString(col3_x + 8, y, acr)
        c.setFillColor(GRAY_TEXT)
        c.setFont("Helvetica", 7)
        c.drawString(col3_x + 30, y, "— " + meaning)
        y -= 10
    
    # ==========================================
    # CLIENT LOGOS SECTION
    # ==========================================
    clients_y = footer_height + 12*mm
    
    # Background
    c.setFillColor(LIGHT_BG)
    c.rect(0, footer_height, width, 14*mm, fill=1, stroke=0)
    
    # Top border
    c.setStrokeColor(BORDER_LIGHT)
    c.setLineWidth(0.5)
    c.line(0, clients_y, width, clients_y)
    
    # Title
    c.setFillColor(GRAY_TEXT)
    c.setFont("Helvetica", 6)
    c.drawCentredString(width/2, clients_y - 4*mm, "CONFÍAN EN NOSOTROS")
    
    # Client logos (as text since we can't easily load multiple PNGs)
    client_names = ["Ford", "Coca-Cola", "Danone", "Sabadell", "Adeslas", "Iberostar", "Veolia", "3Cat", "PortAventura"]
    clients_text = "  •  ".join(client_names)
    c.setFillColor(GRAY_TEXT)
    c.setFont("Helvetica", 7)
    c.drawCentredString(width/2, clients_y - 9*mm, clients_text)
    
    # ==========================================
    # FOOTER
    # ==========================================
    footer_y = footer_height
    
    # Footer background
    c.setFillColor(white)
    c.rect(0, 0, width, footer_y, fill=1, stroke=0)
    
    # Top border
    c.setStrokeColor(BORDER_LIGHT)
    c.setLineWidth(1)
    c.line(0, footer_y, width, footer_y)
    
    # Brand
    c.setFillColor(black)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(margin, footer_y - 10*mm, "498 Answer Specialist")
    
    # Links
    c.setFillColor(ACCENT_BLUE)
    c.setFont("Helvetica", 8)
    links_x = margin + 50*mm
    c.drawString(links_x, footer_y - 10*mm, "georadar.app")
    c.drawString(links_x + 30*mm, footer_y - 10*mm, "sam.georadar.app")
    c.drawString(links_x + 70*mm, footer_y - 10*mm, "498as.com")
    
    # Year
    c.setFillColor(GRAY_TEXT)
    c.setFont("Helvetica", 8)
    c.drawRightString(width - margin, footer_y - 10*mm, "2026 | Manual de Referencia GEO Suite")
    
    # Save
    c.save()
    print(f"PDF created: {output_path}")

if __name__ == "__main__":
    output_path = "/Users/cop/Documents/claudecode/georadar/geo_suite_2026_cheatsheet.pdf"
    create_cheatsheet_pdf(output_path)
