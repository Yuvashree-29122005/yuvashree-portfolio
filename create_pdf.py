
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    Table, TableStyle, HRFlowable
)

file_name = "Yuvashree_Portfolio.pdf"

doc = SimpleDocTemplate(
    file_name,
    pagesize=A4,
    rightMargin=18*mm,
    leftMargin=18*mm,
    topMargin=15*mm,
    bottomMargin=15*mm
)

navy = colors.HexColor("#172554")
purple = colors.HexColor("#6366F1")
grey = colors.HexColor("#475569")
light = colors.HexColor("#EEF2FF")

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="MyName",
    parent=styles["Title"],
    fontName="Helvetica-Bold",
    fontSize=25,
    leading=30,
    textColor=navy,
    alignment=TA_CENTER,
    spaceAfter=5
))

styles.add(ParagraphStyle(
    name="Subtitle",
    parent=styles["Normal"],
    fontSize=10,
    leading=15,
    textColor=grey,
    alignment=TA_CENTER
))

styles.add(ParagraphStyle(
    name="Section",
    parent=styles["Heading2"],
    fontSize=13,
    leading=17,
    textColor=purple,
    spaceBefore=12,
    spaceAfter=5
))

styles.add(ParagraphStyle(
    name="Content",
    parent=styles["BodyText"],
    fontSize=9,
    leading=14,
    textColor=grey,
    spaceAfter=4
))

story = []

story.append(Paragraph("YUVASHREE R", styles["MyName"]))
story.append(Paragraph(
    "COMPUTER SCIENCE ENGINEERING STUDENT",
    styles["Subtitle"]
))
story.append(Spacer(1, 8))

story.append(Paragraph(
    "Email: yuvashreer21@gmail.com<br/>"
    "GitHub: github.com/Yuvashree-29122005<br/>"
    "LinkedIn: linkedin.com/in/Yuvashreer",
    styles["Subtitle"]
))

story.append(HRFlowable(
    width="100%", thickness=1, color=purple, spaceBefore=12
))

def heading(title):
    story.append(Paragraph(title, styles["Section"]))

def content(text):
    story.append(Paragraph(text, styles["Content"]))

heading("ABOUT ME")
content(
    "I am pursuing B.E. in Computer Science and Engineering "
    "at Kingston Engineering College, Vellore (2023-2027). "
    "I am interested in software development, programming, "
    "problem solving and application development."
)

heading("EDUCATION")
content(
    "<b>B.E. Computer Science and Engineering</b><br/>"
    "Kingston Engineering College, Vellore<br/>"
    "2023 - 2027"
)

heading("TECHNICAL SKILLS")

data = [
    ["Programming", "C, C++, Java, Python"],
    ["Web Technologies", "HTML, CSS, JavaScript"],
    ["Other Skills", "UI/UX Design, Problem Solving, DSA Fundamentals"]
]

table = Table(data, colWidths=[42*mm, 125*mm])
table.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (0,-1), light),
    ("TEXTCOLOR", (0,0), (-1,-1), navy),
    ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
    ("FONTNAME", (0,0), (0,-1), "Helvetica-Bold"),
    ("FONTNAME", (1,0), (1,-1), "Helvetica"),
    ("FONTSIZE", (0,0), (-1,-1), 8.5),
    ("PADDING", (0,0), (-1,-1), 7),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE")
]))
story.append(table)

heading("INTERNSHIPS AND TRAINING")
content(
    "NoviTech - Full Stack Development (2025)<br/>"
    "NoviTech - Data Analytics (2025)<br/>"
    "NoviTech - Artificial Intelligence (2025)<br/>"
    "NoviTech - Machine Learning (2025)<br/>"
    "Strydo - Backend Development (2026)<br/>"
    "Full Stack Development (January-February 2026)"
)

heading("PROJECTS")
content(
    "<b>1. SmartCharge Android Application</b><br/>"
    "Kotlin-based Android application project.<br/>"
    "Technologies: Kotlin, Android"
)

content(
    "<b>2. Rapido Ride Booking Clone</b><br/>"
    "Ride booking application project with login, registration "
    "and booking functionality.<br/>"
    "Technologies: Angular, Spring Boot, MySQL"
)

heading("CERTIFICATIONS")
content(
    "Full Stack Development - NoviTech<br/>"
    "Data Analytics - NoviTech<br/>"
    "Artificial Intelligence - NoviTech<br/>"
    "Machine Learning - NoviTech"
)

heading("CONTACT")
content(
    "Email: yuvashreer21@gmail.com<br/>"
    "GitHub: https://github.com/Yuvashree-29122005<br/>"
    "LinkedIn: https://www.linkedin.com/in/Yuvashreer"
)

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(grey)
    canvas.drawCentredString(
        A4[0] / 2, 9*mm,
        "Yuvashree R | Personal Portfolio"
    )
    canvas.restoreState()

doc.build(story, onFirstPage=footer)

print("Portfolio PDF created successfully!")
print("File name:", file_name)
