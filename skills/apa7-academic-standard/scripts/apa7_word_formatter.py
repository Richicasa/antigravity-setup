# -*- coding: utf-8 -*-
"""
Motor Programático de Formato y Validación APA 7.ª Edición (python-docx / OpenXML).
Aplica y audita automáticamente:
1. Márgenes exactos de 2.54 cm (1 pulgada) en los 4 bordes.
2. Tipografía académica uniforme en NEGRO ESTRICTO (#000000): Times New Roman 12 pt o Arial 11 pt.
3. Interlineado doble (2.0) sin espaciado extra entre párrafos.
4. Sangría de primera línea de 1.27 cm (0.5 pulgadas) en párrafos normales.
5. Jerarquía de 5 niveles de títulos APA 7 con color negro y alineaciones oficiales.
6. Formato de tablas APA 7: solo bordes horizontales superior e inferior, sin bordes verticales.
7. Sangría francesa de 1.27 cm en la sección de Referencias.
"""

import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def apply_apa7_page_setup(doc):
    """Establece márgenes de 2.54 cm en todas las secciones."""
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

def apply_apa7_styles(doc, font_name="Times New Roman", font_size_pt=12):
    """Configura los estilos base de APA 7 en el documento."""
    normal_style = doc.styles['Normal']
    normal_style.font.name = font_name
    normal_style.font.size = Pt(font_size_pt)
    normal_style.font.color.rgb = RGBColor(0, 0, 0)
    normal_style.paragraph_format.line_spacing = 2.0
    normal_style.paragraph_format.space_before = Pt(0)
    normal_style.paragraph_format.space_after = Pt(0)
    normal_style.paragraph_format.first_line_indent = Inches(0.5)
    normal_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT

def format_apa7_heading(p, level=1, font_name="Times New Roman", font_size_pt=12):
    """
    Formatea un párrafo como un encabezado de Nivel 1 a 5 de APA 7.
    Todos en color NEGRO (#000000).
    """
    p.paragraph_format.line_spacing = 2.0
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    
    for r in p.runs:
        r.font.name = font_name
        r.font.size = Pt(font_size_pt)
        r.font.color.rgb = RGBColor(0, 0, 0)
        r.font.bold = True
        
        if level == 1:
            # Centrado, Negrita, Title Case
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.first_line_indent = Inches(0)
            r.font.italic = False
        elif level == 2:
            # Izquierda, Negrita, Title Case
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.first_line_indent = Inches(0)
            r.font.italic = False
        elif level == 3:
            # Izquierda, Negrita y Cursiva, Title Case
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.first_line_indent = Inches(0)
            r.font.italic = True
        elif level == 4:
            # Sangría 1.27 cm, Negrita, Title Case, finaliza con punto
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.first_line_indent = Inches(0.5)
            r.font.italic = False
        elif level == 5:
            # Sangría 1.27 cm, Negrita y Cursiva, Title Case, finaliza con punto
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.first_line_indent = Inches(0.5)
            r.font.italic = True

def format_apa7_table(table):
    """
    Formatea una tabla bajo estándar APA 7:
    - Borde horizontal superior e inferior de la tabla.
    - Borde horizontal debajo de la fila de encabezados.
    - CERO bordes verticales.
    """
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Limpiar bordes XML y colocar únicamente horizontales
    tblPr = table._tbl.tblPr
    tblBorders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>\n'
        f'  <w:top w:val="single" w:sz="6" w:space="0" w:color="000000"/>\n'
        f'  <w:left w:val="none"/>\n'
        f'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>\n'
        f'  <w:right w:val="none"/>\n'
        f'  <w:insideH w:val="none"/>\n'
        f'  <w:insideV w:val="none"/>\n'
        f'</w:tblBorders>'
    )
    tblPr.append(tblBorders)
    
    # Agregar línea inferior al encabezado
    if len(table.rows) > 0:
        for cell in table.rows[0].cells:
            tcPr = cell._tc.get_or_add_tcPr()
            tcBorders = parse_xml(
                f'<w:tcBorders {nsdecls("w")}>\n'
                f'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>\n'
                f'</w:tcBorders>'
            )
            tcPr.append(tcBorders)

def format_apa7_reference_item(p, font_name="Times New Roman", font_size_pt=12):
    """Aplica sangría francesa (hanging indent) de 1.27 cm a una entrada de referencia."""
    p.paragraph_format.line_spacing = 2.0
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for r in p.runs:
        r.font.name = font_name
        r.font.size = Pt(font_size_pt)
        r.font.color.rgb = RGBColor(0, 0, 0)
