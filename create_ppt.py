
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUTPUT = BASE_DIR / "PPT" / "PS14_Technical_Presentation.pptx"
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Theme colours
NAVY = RGBColor(15, 35, 65)
BLUE = RGBColor(30, 105, 170)
CYAN = RGBColor(40, 190, 210)
WHITE = RGBColor(255, 255, 255)
LIGHT = RGBColor(235, 243, 250)
DARK = RGBColor(35, 45, 60)
GREY = RGBColor(210, 220, 230)

def add_background(slide):
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = NAVY

    # Decorative accent bar
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(0),
        Inches(0.15), Inches(7.5)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = CYAN
    shape.line.fill.background()

def add_title(slide, title, subtitle=None):
    box = slide.shapes.add_textbox(
        Inches(0.65), Inches(0.35),
        Inches(12), Inches(0.7)
    )
    tf = box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = WHITE

    if subtitle:
        sub = slide.shapes.add_textbox(
            Inches(0.7), Inches(1.05),
            Inches(11.8), Inches(0.45)
        )
        p = sub.text_frame.paragraphs[0]
        p.text = subtitle
        p.font.size = Pt(13)
        p.font.color.rgb = CYAN

def add_bullets(slide, items, top=1.55):
    box = slide.shapes.add_textbox(
        Inches(0.9), Inches(top),
        Inches(11.6), Inches(5.3)
    )
    tf = box.text_frame
    tf.word_wrap = True

    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = "• " + item
        p.font.size = Pt(20)
        p.font.color.rgb = WHITE
        p.space_after = Pt(17)

def add_footer(slide, number):
    box = slide.shapes.add_textbox(
        Inches(11.7), Inches(7.05),
        Inches(1), Inches(0.25)
    )
    p = box.text_frame.paragraphs[0]
    p.text = f"PS14 | {number}/10"
    p.font.size = Pt(10)
    p.font.color.rgb = CYAN
    p.alignment = PP_ALIGN.RIGHT

def new_slide(title, subtitle=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)
    add_title(slide, title, subtitle)
    add_footer(slide, len(prs.slides))
    return slide

# Slide 1: Title
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)

box = slide.shapes.add_textbox(
    Inches(0.9), Inches(1.6), Inches(11.5), Inches(2)
)
tf = box.text_frame
p = tf.paragraphs[0]
p.text = "PS 14"
p.font.size = Pt(30)
p.font.bold = True
p.font.color.rgb = CYAN

p = tf.add_paragraph()
p.text = "Validating Trust in the\nSoftware-Defined Vehicle"
p.font.size = Pt(34)
p.font.bold = True
p.font.color.rgb = WHITE
p.space_before = Pt(15)

sub = slide.shapes.add_textbox(
    Inches(1), Inches(4.5), Inches(10), Inches(0.8)
)
p = sub.text_frame.paragraphs[0]
p.text = "BMS Monitoring | Fault Detection | Risk Analysis | OTA Validation"
p.font.size = Pt(17)
p.font.color.rgb = LIGHT

add_footer(slide, 1)

# Slide 2: Overview
slide = new_slide("1. Project Overview")
add_bullets(slide, [
    "Software-Defined Vehicles use software to manage important vehicle functions.",
    "This project demonstrates a simulated vehicle software validation system.",
    "Focus areas: Battery Management System monitoring and fault detection.",
    "Includes risk-based prioritisation and Over-the-Air update validation.",
    "A Streamlit dashboard presents the validation results."
])

# Slide 3: Problem Statement
slide = new_slide("2. Problem Statement")
add_bullets(slide, [
    "Software errors can affect vehicle reliability.",
    "Abnormal battery sensor readings need to be identified.",
    "Fault conditions must be tested systematically.",
    "Modified firmware must be detected before acceptance.",
    "A structured validation approach helps examine these issues."
])

# Slide 4: Objectives
slide = new_slide("3. Project Objectives")
add_bullets(slide, [
    "Generate simulated battery sensor readings.",
    "Detect abnormal voltage and temperature conditions.",
    "Perform fault injection and automated testing.",
    "Prioritise potential faults using Risk Priority Number.",
    "Check firmware integrity using SHA-256 hashing.",
    "Demonstrate version checking, simulated OTA failure and rollback."
])

# Slide 5: System Architecture
slide = new_slide("4. System Architecture",
                  "Major modules in the PS14 validation prototype")

modules = [
    ("Battery Data\nSimulation", 0.9, 2.0),
    ("Fault\nDetection", 3.35, 2.0),
    ("Fault\nInjection", 5.8, 2.0),
    ("Risk\nAnalysis", 8.25, 2.0),
    ("Dashboard", 10.7, 2.0)
]

for label, x, y in modules:
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(x), Inches(y), Inches(1.8), Inches(1.0)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = BLUE
    shape.line.color.rgb = CYAN
    tf = shape.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.text = label
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

# Supporting modules
box = slide.shapes.add_textbox(
    Inches(1.0), Inches(4.0), Inches(11.2), Inches(1.4)
)
tf = box.text_frame
p = tf.paragraphs[0]
p.text = "Supporting Modules"
p.font.size = Pt(19)
p.font.bold = True
p.font.color.rgb = CYAN

p = tf.add_paragraph()
p.text = "Automated Testing  |  Regression Testing  |  OTA Validation  |  Validation Metrics"
p.font.size = Pt(17)
p.font.color.rgb = WHITE
p.space_before = Pt(15)

# Slide 6: Technology and Implementation
slide = new_slide("5. Technology Stack & Implementation")
add_bullets(slide, [
    "Python – Main programming language.",
    "Pandas and NumPy – Simulated battery data generation and handling.",
    "Streamlit – Interactive dashboard development.",
    "Plotly – Sensor data visualisation.",
    "Hashlib – SHA-256 checksum comparison.",
    "Unittest – Automated and regression test execution."
])

# Slide 7: Fault and Risk Analysis
slide = new_slide("6. Fault Detection & Risk Analysis")
add_bullets(slide, [
    "Simulated faults include low voltage, high voltage and overheating.",
    "Predefined thresholds classify battery readings as NORMAL or FAULT.",
    "Risk Priority Number = Severity × Occurrence × Detection Difficulty.",
    "Overheating received the highest illustrative RPN score of 420.",
    "Risk scores are assumptions for demonstration, not measured safety ratings."
])

# Slide 8: OTA Validation
slide = new_slide("7. OTA Update Validation")
add_bullets(slide, [
    "SHA-256 checksums are compared to identify firmware modifications.",
    "Genuine firmware: Integrity check PASSED.",
    "Modified firmware: Modification DETECTED.",
    "Software version compatibility check: PASSED.",
    "Update failure and rollback are demonstrated through simulation.",
    "No actual firmware installation or ECU rollback is performed."
])

# Slide 9: Testing Results
slide = new_slide("8. Testing Results & Dashboard")
add_bullets(slide, [
    "Basic automated tests: 4 out of 4 passed.",
    "Regression tests: 5 out of 5 passed.",
    "OTA automated tests: 5 out of 5 passed.",
    "Total automated test cases passed: 14 out of 14.",
    "100 simulated readings: 49 NORMAL and 51 FAULT.",
    "Streamlit dashboard displays sensor readings, faults, risk and OTA results."
])

# Slide 10: Conclusion and Future Scope
slide = new_slide("9. Conclusion & Future Enhancements")
add_bullets(slide, [
    "Demonstrates a simulated SDV software validation framework.",
    "Integrates BMS monitoring, fault detection, risk analysis and OTA checks.",
    "Future scope: real vehicle sensor integration and ML-based fault prediction.",
    "Future scope: digital signature verification and secure OTA installation.",
    "Future scope: Hardware-in-the-Loop testing with simulated ECUs.",
    "Real vehicle testing is required before practical deployment."
])

prs.save(OUTPUT)

print("POWERPOINT CREATED SUCCESSFULLY!")
print(OUTPUT)
