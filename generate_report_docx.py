import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def set_cell_background(cell, fill_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_color)
    tcPr.append(shd)

def create_project_report():
    doc = docx.Document()

    # Page Margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Styles
    styles = doc.styles
    normal_style = styles['Normal']
    normal_font = normal_style.font
    normal_font.name = 'Arial'
    normal_font.size = Pt(11)
    normal_font.color.rgb = RGBColor(0x33, 0x33, 0x33)

    # Helper functions
    def add_title(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(text)
        run.font.name = 'Arial'
        run.font.size = Pt(26)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0x06, 0xB6, 0xD4) # Cyan
        p.paragraph_format.space_after = Pt(6)
        return p

    def add_subtitle(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(text)
        run.font.name = 'Arial'
        run.font.size = Pt(14)
        run.font.italic = True
        run.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
        p.paragraph_format.space_after = Pt(24)
        return p

    def add_heading_1(text):
        p = doc.add_paragraph()
        run = p.add_run(text)
        run.font.name = 'Arial'
        run.font.size = Pt(18)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0x0B, 0x11, 0x20) # Navy
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(8)
        return p

    def add_heading_2(text):
        p = doc.add_paragraph()
        run = p.add_run(text)
        run.font.name = 'Arial'
        run.font.size = Pt(14)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0x06, 0xB6, 0xD4)
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(6)
        return p

    def add_paragraph(text, bold_prefix=None):
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(8)
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.font.bold = True
            r_pre.font.color.rgb = RGBColor(0x0B, 0x11, 0x20)
        p.add_run(text)
        return p

    def add_bullet(text, bold_prefix=None):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(4)
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.font.bold = True
        p.add_run(text)
        return p

    # --- COVER / TITLE ---
    add_title("PlanForge AI")
    add_subtitle("Spatial Intelligence & Architectural AI Platform\nAn AI-Powered System for 2D Blueprint Analysis and Interactive 3D Spatial Reconstruction")
    
    # Divider line
    p_div = doc.add_paragraph()
    p_div.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_div = p_div.add_run("____________________________________________________")
    r_div.font.color.rgb = RGBColor(0x06, 0xB6, 0xD4)
    p_div.paragraph_format.space_after = Pt(24)

    # --- ABSTRACT ---
    add_heading_1("ABSTRACT")
    add_paragraph(
        "In contemporary architectural engineering and real estate visualization, converting flat 2D floor plan blueprints into interactive 3D spatial models traditionally relies on manual, time-consuming Computer-Aided Design (CAD) modeling software. This project presents PlanForge AI, an automated web-based platform designed to reconstruct interactive 3D house models from 2D blueprint images using Computer Vision and WebGL procedural rendering.\n\n"
        "The system utilizes an AI-driven image processing pipeline incorporating bilateral noise filtering, adaptive Gaussian thresholding, probabilistic Hough line transforms, and collinear line-segment merging to detect exterior and interior wall boundaries. Enclosed room regions are segmented using contour analysis to calculate floor area measurements, while optical character recognition (OCR) and pattern-matching extract room labels and dimension markers to calibrate scale ratios. The detected 2D vector data is procedurally extruded into solid 3D walls, door frames, glass windows, customizable floor materials, and ceiling slabs using Three.js.\n\n"
        "Additionally, PlanForge AI features a dual 2D/3D interactive studio equipped with real-time wall node editing, a 3D furniture library, an interactive 3D distance measurement tool, a first-person WASD walkthrough navigation mode, and multi-format 3D exporting capabilities (GLTF, OBJ, STL, JSON). Operating with an asynchronous Python Flask backend and SQLite persistence, PlanForge AI bridges the gap between 2D architectural drafting and 3D spatial visualization, providing an efficient, accessible prototyping tool for architects, builders, and designers."
    )

    # --- CHAPTER 1: INTRODUCTION ---
    add_heading_1("1. INTRODUCTION")
    
    add_heading_2("1.1 Background and Motivation")
    add_paragraph(
        "Architectural blueprints and 2D floor plans are the foundational medium for communicating building designs. However, interpreting two-dimensional line drawings requires specialized technical knowledge, making it difficult for clients, property buyers, and non-expert stakeholders to conceptualize spatial volume, room layouts, and interior lighting.\n\n"
        "While modern 3D visualization software (such as AutoCAD, Revit, and Blender) enables the creation of high-fidelity 3D models, the manual modeling process is labor-intensive, requiring hours of technical drafting per plan. With advancements in Computer Vision (CV) and browser-based WebGL graphics, there is a growing demand for automated tools capable of instantly transforming 2D architectural drawings into interactive, editable 3D environments accessible directly through web browsers."
    )

    add_heading_2("1.2 Problem Statement")
    add_paragraph("Traditional 2D-to-3D architectural modeling workflows suffer from several key limitations:")
    add_bullet("Manual reconstruction of walls, openings, and rooms in 3D CAD software requires significant manual effort and domain expertise.", "High Time and Cost Investment: ")
    add_bullet("Non-technical users lack access to expensive desktop modeling software and the expertise required to navigate complex 3D viewports.", "Accessibility Barrier: ")
    add_bullet("Standard rendered static images do not allow users to dynamically drag walls, place furniture, measure real-world distances, or perform walkthroughs inside the generated house.", "Lack of Live Interactive Prototyping: ")

    add_heading_2("1.3 Proposed Solution: PlanForge AI")
    add_paragraph(
        "To address these challenges, PlanForge AI introduces an automated end-to-end web platform that processes 2D floor plan images (PNG, JPG, PDF) and generates interactive 3D house models in seconds.\n\n"
        "The platform combines an OpenCV-powered computer vision backend with a Three.js WebGL rendering engine. It automatically identifies structural elements (walls, rooms, doors, windows), estimates scale calibration, and renders a procedural 3D model. Users can seamlessly transition between a 2D floor plan editor, a 3D orbit viewport, and a first-person WASD walkthrough mode to customize walls, assign materials, place 3D furniture, measure dimensions, and export standard 3D files (GLTF, OBJ, STL)."
    )

    add_heading_2("1.4 Key Objectives")
    add_bullet("To develop a computer vision pipeline for automated wall line detection, room contour segmentation, and opening recognition from 2D blueprint images.")
    add_bullet("To implement OCR text parsing for room title extraction and automated scale calibration (pixels per foot).")
    add_bullet("To design a procedural 3D mesh extrusion engine in Three.js for generating 3D walls, doors, windows, and textured floors.")
    add_bullet("To provide an advanced 3D house editor with transform gizmos, a 3D furniture library, a distance measurement tool, and live 2D ↔ 3D synchronization.")
    add_bullet("To implement a first-person WASD walkthrough navigation mode for immersive spatial exploration inside the reconstructed house.")
    add_bullet("To support multi-format 3D exporting (GLTF, OBJ, STL, JSON) and user account management using SQLite.")

    # --- CHAPTER 2: SYSTEM ARCHITECTURE ---
    add_heading_1("2. SYSTEM ARCHITECTURE")
    add_paragraph("PlanForge AI follows a decoupled full-stack architecture comprising a Python Flask backend and a modern single-page frontend (HTML5, CSS3, WebGL, Three.js).")
    
    # Table for System Components
    table = doc.add_table(rows=5, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = 'Table Grid'

    headers = ["Layer", "Technology", "Primary Responsibility"]
    for idx, text in enumerate(headers):
        cell = table.cell(0, idx)
        set_cell_background(cell, "0B1120")
        p = cell.paragraphs[0]
        r = p.add_run(text)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    data = [
        ["Backend REST API", "Python 3.13 / Flask 3.1", "Session handling, uploads, and AI pipeline orchestration"],
        ["Computer Vision Engine", "OpenCV, NumPy, PyTesseract", "Image preprocessing, wall detection, room contours, OCR scale"],
        ["Database Layer", "SQLite / SQLAlchemy ORM", "Persistent storage of Users, Projects, and Structural JSON"],
        ["3D Graphics & Studio", "Three.js / WebGL / HTML5 Canvas", "Procedural 3D mesh extrusion, 2D plan editor, WASD walkthrough, OBJ/GLTF exporters"]
    ]

    for row_idx, row_data in enumerate(data, start=1):
        for col_idx, text in enumerate(row_data):
            cell = table.cell(row_idx, col_idx)
            if row_idx % 2 == 1:
                set_cell_background(cell, "F1F5F9")
            p = cell.paragraphs[0]
            p.add_run(text)

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # --- CHAPTER 3: COMPUTER VISION & AI METHODOLOGY ---
    add_heading_1("3. COMPUTER VISION & AI METHODOLOGY")
    add_heading_2("3.1 Image Preprocessing")
    add_paragraph("Uploaded blueprint images are converted to grayscale and filtered using a bilateral filter to reduce high-frequency noise while preserving sharp wall edges. Adaptive Gaussian thresholding converts the grayscale image into a binary mask of structural lines.")
    
    add_heading_2("3.2 Wall Detection & Line Merging")
    add_paragraph("Morphological horizontal and vertical structuring elements sweep the binary mask to isolate structural wall lines. A Probabilistic Hough Line Transform extracts line segments, followed by a custom collinear segment merging algorithm that snaps fragmented lines into clean continuous wall vectors.")

    add_heading_2("3.3 Room Contour Segmentation & Area Calculation")
    add_paragraph("The wall binary mask is inverted, turning enclosed room spaces into white foreground connected components. OpenCV contour detection extracts bounding rectangles, centroids, and polygon coordinates. Room square-footage is computed by converting pixel areas to real-world feet using scale calibration ratios.")

    add_heading_2("3.4 Opening Recognition & Parent Wall Alignment")
    add_paragraph("Door openings and window cutouts are detected along wall paths. Crucially, each opening records its parent wall's orientation angle (arctan2(dy, dx)), ensuring 3D door and window frames align flush with north/south, east/west, and diagonal walls.")

    # --- CHAPTER 4: PROCEDURAL 3D ENGINE & WALKTHROUGH ---
    add_heading_1("4. PROCEDURAL 3D ENGINE & WALKTHROUGH")
    add_heading_2("4.1 3D Mesh Extrusion")
    add_paragraph("Three.js procedurally converts 2D structural graph data into 3D BoxGeometry meshes. Exterior walls are rendered in slate blue, interior partitions in matte white, glass windows with physical refraction, mahogany door panels, and room floors with customizable materials (Hardwood, Marble, Tile, Carpet, Concrete).")

    add_heading_2("4.2 First-Person WASD Walkthrough Mode")
    add_paragraph("Users can enter First-Person Walkthrough mode by locking mouse pointer controls. Movement is mapped to WASD / Arrow keys while mouse movement pans camera pitch and yaw at a constant eye-level height (5.5 ft) inside the rooms.")

    add_heading_2("4.3 Furniture Library & 3D Measurement")
    add_paragraph("The 3D studio includes a drag-and-drop furniture library (Beds, Sofas, Tables, Chairs, Counters, Toilets, Wardrobes) with interactive TransformControls gizmos, an interactive 3D distance measurement tool, and multi-format exporters for GLTF/GLB, OBJ, and STL files.")

    # --- CHAPTER 5: CONCLUSION ---
    add_heading_1("5. CONCLUSION & FUTURE SCOPE")
    add_paragraph(
        "PlanForge AI successfully demonstrates an automated, web-based bridge between 2D floor plan blueprints and interactive 3D spatial models. By combining computer vision algorithms with WebGL procedural rendering, PlanForge AI reduces 3D modeling time from hours to seconds while offering advanced interactive editing, furniture placement, and first-person walkthrough capabilities.\n\n"
        "Future work includes integrating deep learning segmentation networks (YOLOv8 / LayoutLM) for complex stylized blueprints, multi-story floor plan stacking, and real-time multiplayer VR walkthrough support."
    )

    # Save document
    output_path = os.path.abspath('PlanForge_AI_Project_Report.docx')
    doc.save(output_path)
    print(f"Word Document created successfully at: {output_path}")

if __name__ == '__main__':
    create_project_report()
