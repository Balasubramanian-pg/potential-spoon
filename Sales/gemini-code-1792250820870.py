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
        "Praxis identifies seven critical interpersonal skills:",
        "Communication, Conflict Management, Delegation, Influencing, Leadership, Negotiation, and Teamwork."
    ], False),
    ("Balancing Transactional and Transformational Leadership", "1.3.1 Leadership", [
        "Apply situational leadership tailored to team development stages (Tuckman's Forming, Storming, Norming, Performing).",
        "Balance objective-setting rewards with inspirational mentorship."
    ], False),
    ("Core Pillars of Delivery Management", "1.3.2 Delivery Components", [
        "Scope: Defining objectives and deliverables.",
        "Schedule: Establishing timelines and milestones.",
        "Finance: Acquiring funds and managing costs.",
        "Risk: Managing threats and opportunities."
    ], False),
    ("Coordinating Cross-Component Execution", "1.3.2 Integrative Management Functions", [
        "Leveraging Organization, Stakeholders, Business Case, Planning, Control, Information, and Assurance.",
        "Acting across fundamental components to ensure cohesive execution."
    ], False),
    ("Refining Estimates Across the Lifecycle", "1.3.2 Planning", [
        "Acknowledges the 'estimating funnel', where estimates become progressively more accurate as initial uncertainties are resolved during definition and delivery."
    ], False),
    ("Maintaining Baseline Integrity", "1.3.2 Control", [
        "Combine day-to-day operational steering (cybernetic control) with rigorous gate reviews (go/no-go control) and post-implementation learning."
    ], False),

    # Module 2: Part 2 - Method (16-28)
    ("Standardizing Lifecycle Processes and Documentation", "2.1 Overview of the Praxis Method", [
        "Integrates functional procedures into a unified process model for projects, programmes, and portfolios.",
        "Central to organizational governance and compliance."
    ], False),
    ("Eliminating Artificial Distinctions", "2.1 Unified Model", [
        "Projects and programmes share identical fundamental lifecycles, differing only in scale, complexity, and change management requirements.",
        "Prevents managerial confusion and artificial constraints."
    ], False),
    ("Authorising Feasibility and Definition", "2.2.1 Identification Process", [
        "Triggered by a mandate; focuses on appointing teams, reviewing historical lessons learned, and producing an initial Brief and Definition Plan."
    ], False),
    ("Establishing Comprehensive Baselines", "2.2.2 Definition Process", [
        "Detailed planning of scope, schedule, finance, and risk to secure final executive investment approval before execution begins."
    ], False),
    ("Segmenting Execution into Manageable Stages", "2.2.3 Delivery & Boundaries", [
        "Utilizing boundaries (stages or tranches) to maintain governance control and review performance checkpoints over complex deliverables."
    ], False),
    ("Securing Long-Term Strategic Value", "2.2.4 Benefits Realisation", [
        "Tracking outcomes post-delivery to confirm that anticipated business benefits are fully realized and operationalized."
    ], False),
    ("Formalizing Handover and Administrative Closeout", "2.2.5 Closure Process", [
        "Archiving records, delivering follow-on action reports, capturing final lessons, and releasing team resources."
    ], False),
    ("Managing Collections of Strategic Work", "2.3 Portfolio Process Model", [
        "Applies a streamlined process model common to all portfolio types.",
        "Standard Portfolio (resource efficiency) vs. Structured Portfolio (strategic alignment)."
    ], False),
    ("Mobilizing Portfolio Infrastructure", "2.3.1 Portfolio Initiation", [
        "Designing governance structures, establishing standard management plans, and adopting existing initiatives into the portfolio pipeline."
    ], False),
    ("Structuring P3 Information Assets", "2.4 Documentation Categories", [
        "Governance Documents: Policies and management plans.",
        "Scope Documents: Objectives, specifications, blueprints, and business cases.",
        "Delivery Documents: Dynamic registers, logs, and progress reports."
    ], False),
    ("Defining Policy and Procedure per Function", "2.4.1 Management Plans", [
        "Every management function requires a tailored plan defining organizational policy, responsibilities, and step-by-step procedures."
    ], False),
    ("Maintaining Dynamic Control Artifacts", "2.4.3 Delivery Documents", [
        "Utilizing risk registers, issue logs, change logs, and stage delivery plans to steer daily execution and audit compliance."
    ], False),
    ("Connecting Process Models to Organizational Maturity", "2.4 Integration", [
        "Consistent application of documentation and lifecycle processes builds the operational foundation for higher capability maturity."
    ], False),

    # Module 3: Part 3 - Competence (29-38)
    ("Aligning Individual Performance with Organizational Goals", "3.1 Overview of Competence", [
        "Structured into three distinct groups: Delivery Competencies, Process Competencies, and Interpersonal Competencies."
    ], False),
    ("Adapting Competencies to Context and Complexity", "3.1 Structure & Tailoring", [
        "Each competency defines specific Objectives, Performance Criteria, and Knowledge & Understanding requirements.",
        "Tailored based on project vs. programme context and complexity."
    ], False),
    ("Benchmarking Practitioner Proficiency at Level 2", "3.1 Maturity Alignment", [
        "Individual competencies provide the skilled workforce necessary to achieve organizational Capability Maturity Level 2."
    ], False),
    ("Demonstrating Functional Execution Excellence", "3.3 Delivery Competencies", [
        "Encompassing assurance, organization management, stakeholder engagement, and business case justification."
    ], False),
    ("Rigorous Baseline Management", "3.3 Planning & Control", [
        "Proving competence in governance planning, delivery scheduling, financial control, and information management."
    ], False),
    ("Controlling Scope, Risk, Change, and Resources", "3.3 Technical Components", [
        "Demonstrating the ability to manage technical requirements, mitigate threats, process change requests, and optimize resource allocation."
    ], False),
    ("Mastering Human-Centric Leadership", "3.4 Interpersonal Competencies", [
        "Applying advanced communication, conflict resolution, delegation, and influencing techniques within temporary teams."
    ], False),
    ("Driving Collaborative Success", "3.4 Negotiation & Teamwork", [
        "Building cohesive teams in matrix and virtual environments and negotiating win-win outcomes with stakeholders."
    ], False),
    ("Enacting Lifecycle Processes Effectively", "3.5 Process Competencies", [
        "Demonstrating capability across identification, definition, delivery, boundary management, and benefit realization."
    ], False),
    ("Overseeing Multi-Initiative Structures", "3.5 Portfolio Competencies", [
        "Competency in initiating, governing, managing, and coordinating portfolios to maximize strategic return."
    ], False),

    # Module 4: Part 4 - Capability Maturity (39-50)
    ("Driving Organizational Effectiveness and Efficiency", "4.1 Capability Maturity Overview", [
        "Balancing internal capability development with external stakeholder reassurance and audit confidence."
    ], False),
    ("Columns of Capability and Rows of Maturity", "4.1 The Praxis CMM Architecture", [
        "Capability (Columns): Assessed per individual function.",
        "Maturity (Rows): Achieved by integrating functions across lifecycle processes."
    ], False),
    ("Progressing from Ad-Hoc to Embedded Practice", "4.2 Defining Capability Levels", [
        "Level 0: Unrecognized / Unstructured.",
        "Level 1: Ad-hoc / Individual heroics.",
        "Level 2: Consistent use of competent staff and plans.",
        "Level 3: Centrally defined and tailored standards."
    ], False),
    ("Establishing Institutionalized Policies and Controls", "4.2.1 Level 2 Generic Goals", [
        "Organizational policies, management plans, competent resources, assigned responsibilities, monitoring, and assurance."
    ], False),
    ("Deploying Tailored Organizational Standards", "4.2.1 Level 3 Generic Goals", [
        "Centralized procedures, contextual tailoring, independent assurance, and systematic lessons learned capture."
    ], False),
    ("Evaluating Roles, Information, and Budgets", "4.2.1 Generic Attributes", [
        "Standardizing role descriptions, configuration-controlled documentation, dedicated budgets, and interface tracking."
    ], False),
    ("Mandating Assurance for Capability Progression", "4.2.2 Assurance Prerequisite", [
        "Assurance is a mandatory prerequisite; no function can attain Level 2 or Level 3 capability without matching assurance maturity."
    ], False),
    ("Embedding Processes Across Lifecycles", "4.3.1 Maturity Levels 2 & 3", [
        "Ensuring all functions utilized within identification, definition, and delivery processes operate at corresponding capability levels."
    ], False),
    ("Shifting from Effectiveness to Efficiency", "4.3.2 Maturity Level 4", [
        "P3 delivery performance is quantitatively measured, recorded, and governed by accountable oversight bodies (e.g., PMOs)."
    ], False),
    ("Data-Driven Organizational Learning", "4.3.2 Level 4 Knowledge Management", [
        "Establishing formal communities of practice and quantitative knowledge management systems to track performance trends and training ROI."
    ], False),
    ("Continuous Innovation and Benchmarking", "4.3.2 Maturity Level 5 (Optimizing)", [
        "Actively utilizing metrics for continuous improvement, external benchmarking, and influencing wider organizational environments."
    ], False),
    ("Summary and Next Steps for Praxis Adoption", "Conclusion", [
        "Synthesize knowledge, method, competence, and maturity into a synchronized organizational transformation roadmap.",
        "Open discussion and Q&A."
    ], False)
]

# Generate Slides Programmatically
for title, subtitle_or_cat, points, is_title in slides_data:
    slide_layout = prs.slide_layouts[6] # Blank layout
    slide = prs.slides.add_slide(slide_layout)
    
    if is_title:
        set_slide_background(slide, COLOR_BG_DARK)
        
        # Title text box
        tb = slide.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(11.3), Inches(3.5))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.text = title
        p.font.name = FONT_NAME
        p.font.size = Pt(40)
        p.font.bold = True
        p.font.color.rgb = COLOR_TEXT_LIGHT
        p.space_after = Pt(20)
        
        p2 = tf.add_paragraph()
        p2.text = subtitle_or_cat
        p2.font.name = FONT_NAME
        p2.font.size = Pt(22)
        p2.font.color.rgb = RGBColor(148, 163, 184)
        p2.space_after = Pt(20)
        
        for pt in points:
            p3 = tf.add_paragraph()
            p3.text = f"• {pt}"
            p3.font.name = FONT_NAME
            p3.font.size = Pt(14)
            p3.font.color.rgb = RGBColor(203, 213, 225)
    else:
        set_slide_background(slide, COLOR_BG_LIGHT)
        add_header(slide, title, subtitle_or_cat)
        add_bullet_points(slide, points)

# Save presentation
prs.save("Praxis_Framework_50_Slides.pptx")
print("Presentation generated successfully: Praxis_Framework_50_Slides.pptx")