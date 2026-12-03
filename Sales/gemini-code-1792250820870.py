from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

# Initialize presentation
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Styling Constants
FONT_NAME = "Google Sans"
COLOR_BG_DARK = RGBColor(15, 23, 42)      # Deep Navy/Slate for Title Slide
COLOR_TEXT_LIGHT = RGBColor(255, 255, 255)
COLOR_BG_LIGHT = RGBColor(248, 250, 252)    # Clean Light Gray for Content Slides
COLOR_PRIMARY = RGBColor(30, 41, 59)        # Dark Slate for Headers
COLOR_ACCENT = RGBColor(14, 116, 144)       # Deep Cyan Accent
COLOR_BODY = RGBColor(71, 85, 105)          # Muted Slate for Body Text

def set_slide_background(slide, color):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_header(slide, action_title, category="PRAXIS FRAMEWORK"):
    # Category Tracker
    cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.5), Inches(0.4))
    tf_cat = cat_box.text_frame
    tf_cat.word_wrap = True
    p_cat = tf_cat.paragraphs[0]
    p_cat.text = category.upper()
    p_cat.font.name = FONT_NAME
    p_cat.font.size = Pt(10)
    p_cat.font.bold = True
    p_cat.font.color.rgb = COLOR_ACCENT
    
    # Action Title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.8), Inches(11.5), Inches(1.0))
    tf_title = title_box.text_frame
    tf_title.word_wrap = True
    p_title = tf_title.paragraphs[0]
    p_title.text = action_title
    p_title.font.name = FONT_NAME
    p_title.font.size = Pt(24)
    p_title.font.bold = True
    p_title.font.color.rgb = COLOR_PRIMARY

def add_bullet_points(slide, points):
    content_box = slide.shapes.add_textbox(Inches(0.8), Inches(2.0), Inches(11.5), Inches(4.8))
    tf = content_box.text_frame
    tf.word_wrap = True
    
    for i, pt_text in enumerate(points):
        p = tf.add_paragraph() if i > 0 else tf.paragraphs[0]
        p.text = pt_text
        p.font.name = FONT_NAME
        p.font.size = Pt(16)
        p.font.color.rgb = COLOR_BODY
        p.level = 0
        p.space_after = Pt(14)

# -------------------------------------------------------------
# SLIDE DATA DEFINITIONS (All 50 Slides)
# -------------------------------------------------------------
slides_data = [
    # Module 1: Introduction & Part 1 - Knowledge (1-15)
    ("Mastering Project, Programme, and Portfolio Management", "An Executive Overview of the Praxis Framework", [
        "Comprehensive, unified guidance for P3 management.",
        "Bridging knowledge, methods, competence, and capability maturity.",
        "Designed for modern enterprise governance and strategic delivery."
    ], True),
    ("Unifying the P3 Management Discipline", "Executive Summary", [
        "Praxis integrates fragmented bodies of knowledge, methods, competence frameworks, and maturity models into a single architecture.",
        "Eliminates artificial silos between projects and programmes.",
        "Provides scalable governance models for any organizational context."
    ], False),
    ("A Comprehensive Four-Part Architecture", "Framework Overview", [
        "Part 1: Knowledge - Defines fundamental building blocks (Context and Management).",
        "Part 2: Method - Provides lifecycle process models and documentation standards.",
        "Part 3: Competence - Establishes performance criteria for practitioners.",
        "Part 4: Capability Maturity - Guides organizational performance improvement."
    ], False),
    ("Categorizing P3 Management Functions", "Part 1: Knowledge", [
        "Contextual Functions: Support work indirectly without direct objective ownership (e.g., Sponsorship, Governance).",
        "Management Functions: Applied directly to complete deliverables and achieve objectives (e.g., Scope, Risk, Schedule)."
    ], False),
    ("Recognizing Projects, Programmes, and Portfolios as a Continuum", "Part 1: Knowledge", [
        "Boundaries between P3 tiers are fluid; they represent points on a continuous complexity scale.",
        "Functions adapt dynamically as inter-relationships and scope complexity increase."
    ], False),
    ("Balancing Environmental Realities with Strategic Governance", "1.2 Context: Nature and Nurture", [
        "Nature (Setting): Inherent properties, operational environment, and complexity of the work.",
        "Nurture (Governance & Professionalism): Strategic oversight, institutional structures, and human resource development."
    ], False),
    ("Navigating External Factors and Relationships", "1.2.1 Setting", [
        "Account for organizational hierarchies (host organizations, parent programmes, portfolios).",
        "Analyze contractual frameworks (client-contractor dynamics, joint ventures).",
        "Deploy environmental scanning tools such as PESTLE (Political, Economic, Social, Technological, Legal, Ecological)."
    ], False),
    ("Projects vs. Programmes vs. Portfolios", "1.2.1 Setting", [
        "Projects: Single-output, unique, transient endeavors (low scope complexity).",
        "Programmes: Multiple projects combined with change management for strategic benefits (higher scope complexity).",
        "Portfolios: Collections of independent or strategically aligned initiatives managed for collective return."
    ], False),
    ("Evaluating Inter-Relationships Across Five Dimensions", "1.2.1 Complexity", [
        "Scope & Uncertainty: Managing shifting specifications and initial assumptions.",
        "Change: Breadth and depth of required organizational/social impact.",
        "Innovation & Dynamics: Technical novelty and external political/social shifts over time."
    ], False),
    ("Human Behaviour as a Core Delivery Driver", "1.3.1 Interpersonal Skills", [
 