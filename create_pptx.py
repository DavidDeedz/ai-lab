from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Color palette
DARK_BG = RGBColor(0x1A, 0x1A, 0x2E)
ACCENT_BLUE = RGBColor(0x00, 0x7A, 0xFF)
ACCENT_GREEN = RGBColor(0x00, 0xC9, 0x7B)
ACCENT_ORANGE = RGBColor(0xFF, 0x8C, 0x00)
ACCENT_RED = RGBColor(0xFF, 0x45, 0x45)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xCC, 0xCC, 0xCC)
MED_GRAY = RGBColor(0x99, 0x99, 0x99)
DARK_TEXT = RGBColor(0x2D, 0x2D, 0x2D)
SECTION_BG = RGBColor(0x00, 0x5A, 0xCC)
LIGHT_BG = RGBColor(0xF5, 0xF7, 0xFA)
CARD_BG = RGBColor(0xFF, 0xFF, 0xFF)
SUBTLE_BG = RGBColor(0xE8, 0xEE, 0xF5)


def add_dark_bg(slide):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = DARK_BG


def add_light_bg(slide):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = LIGHT_BG


def add_section_bg(slide):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = SECTION_BG


def add_shape_box(slide, left, top, width, height, fill_color, border_color=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1)
    else:
        shape.line.fill.background()
    shape.shadow.inherit = False
    return shape


def add_text_box(slide, left, top, width, height):
    return slide.shapes.add_textbox(left, top, width, height)


def set_text(tf, text, size=18, bold=False, color=DARK_TEXT, align=PP_ALIGN.LEFT, font_name="Calibri"):
    tf.clear()
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.font.name = font_name
    p.alignment = align
    return p


def add_paragraph(tf, text, size=18, bold=False, color=DARK_TEXT, space_before=Pt(6), space_after=Pt(3), level=0, font_name="Calibri"):
    p = tf.add_paragraph()
    p.text = text
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.font.name = font_name
    p.space_before = space_before
    p.space_after = space_after
    p.level = level
    return p


# ============================================================
# SLIDE 1: Title Slide
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
add_dark_bg(slide)

# Accent line at top
line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), prs.slide_width, Inches(0.06))
line.fill.solid()
line.fill.fore_color.rgb = ACCENT_BLUE
line.line.fill.background()

tb = add_text_box(slide, Inches(1.5), Inches(1.8), Inches(10), Inches(1.2))
set_text(tb.text_frame, "TaskFlow AI Chat", size=48, bold=True, color=WHITE)

tb = add_text_box(slide, Inches(1.5), Inches(3.0), Inches(10), Inches(0.8))
set_text(tb.text_frame, "Competitive Response Strategy", size=32, color=ACCENT_BLUE)

tb = add_text_box(slide, Inches(1.5), Inches(4.2), Inches(10), Inches(0.5))
set_text(tb.text_frame, "Executive Action Plan  |  February 2026", size=18, color=MED_GRAY)

# Bottom accent
tb = add_text_box(slide, Inches(1.5), Inches(5.8), Inches(10), Inches(0.5))
set_text(tb.text_frame, "CONFIDENTIAL  \u2014  For Internal Use Only", size=14, color=MED_GRAY, align=PP_ALIGN.LEFT)


# ============================================================
# SLIDE 2: The Situation
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_light_bg(slide)

tb = add_text_box(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7))
set_text(tb.text_frame, "The Situation", size=36, bold=True, color=DARK_TEXT)

# Three cards
cards = [
    ("THE TRIGGER", "A competitor launched a \"Chat with your to-do list AI\" feature. Our exec team is concerned about falling behind.", ACCENT_RED),
    ("THE REALITY", "They're the 6th player to ship this. Asana, Monday, ClickUp, Notion, and Linear all shipped AI chat between 2023-2025.", ACCENT_BLUE),
    ("THE OPPORTUNITY", "No competitor has gotten AI chat right. User complaints are consistent: unreliable, confusing pricing, slow, black-box.", ACCENT_GREEN),
]

for i, (title, body, accent) in enumerate(cards):
    left = Inches(0.8 + i * 4.0)
    # Card background
    box = add_shape_box(slide, left, Inches(1.6), Inches(3.6), Inches(4.5), CARD_BG)
    # Accent bar at top of card
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, Inches(1.6), Inches(3.6), Inches(0.06))
    bar.fill.solid()
    bar.fill.fore_color.rgb = accent
    bar.line.fill.background()
    # Title
    tb = add_text_box(slide, Inches(0.8 + i * 4.0 + 0.25), Inches(2.0), Inches(3.1), Inches(0.5))
    set_text(tb.text_frame, title, size=14, bold=True, color=accent)
    # Body
    tb = add_text_box(slide, Inches(0.8 + i * 4.0 + 0.25), Inches(2.6), Inches(3.1), Inches(3.2))
    set_text(tb.text_frame, body, size=17, color=DARK_TEXT)


# ============================================================
# SLIDE 3: Competitive Landscape Overview
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_light_bg(slide)

tb = add_text_box(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7))
set_text(tb.text_frame, "Competitive Landscape: Everyone Has Shipped AI Chat", size=32, bold=True, color=DARK_TEXT)

competitors = [
    ("Asana", "Smart Chat\n+ AI Teammates", "Included\nin plans", "Oct 2023", ACCENT_BLUE),
    ("Monday", "Sidekick\n+ Agent Factory", "Credit-based\n$0.08/action", "Jul 2025", ACCENT_ORANGE),
    ("ClickUp", "Brain\n+ Brain MAX", "Add-on\n$9-28/user/mo", "Feb 2023", ACCENT_GREEN),
    ("Notion", "AI Agents\n(3.0)", "Business+\n$20/user/mo", "Sep 2025", RGBColor(0x9B, 0x59, 0xB6)),
    ("Linear", "Product\nIntelligence", "Business+\n$14/user/mo", "Aug 2025", RGBColor(0x58, 0x6F, 0xE8)),
    ("Todoist", "Ramble\n(Voice AI)", "Included\nin plans", "Jan 2026", ACCENT_RED),
]

for i, (name, features, pricing, launch, accent) in enumerate(competitors):
    left = Inches(0.5 + i * 2.05)
    box = add_shape_box(slide, left, Inches(1.6), Inches(1.9), Inches(5.2), CARD_BG)
    # Accent top
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, Inches(1.6), Inches(1.9), Inches(0.06))
    bar.fill.solid()
    bar.fill.fore_color.rgb = accent
    bar.line.fill.background()
    # Name
    tb = add_text_box(slide, left + Inches(0.15), Inches(1.85), Inches(1.6), Inches(0.45))
    set_text(tb.text_frame, name, size=20, bold=True, color=accent)
    # Features
    tb = add_text_box(slide, left + Inches(0.15), Inches(2.4), Inches(1.6), Inches(1.0))
    set_text(tb.text_frame, features, size=14, color=DARK_TEXT)
    # Pricing label
    tb = add_text_box(slide, left + Inches(0.15), Inches(3.7), Inches(1.6), Inches(0.3))
    set_text(tb.text_frame, "PRICING", size=10, bold=True, color=MED_GRAY)
    # Pricing
    tb = add_text_box(slide, left + Inches(0.15), Inches(4.0), Inches(1.6), Inches(0.8))
    set_text(tb.text_frame, pricing, size=13, color=DARK_TEXT)
    # Launch label
    tb = add_text_box(slide, left + Inches(0.15), Inches(5.1), Inches(1.6), Inches(0.3))
    set_text(tb.text_frame, "LAUNCHED", size=10, bold=True, color=MED_GRAY)
    # Launch
    tb = add_text_box(slide, left + Inches(0.15), Inches(5.4), Inches(1.6), Inches(0.4))
    set_text(tb.text_frame, launch, size=13, color=DARK_TEXT)


# ============================================================
# SLIDE 4: What Competitors Get Wrong
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_bg(slide)

tb = add_text_box(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7))
set_text(tb.text_frame, "What Competitors Get Wrong", size=36, bold=True, color=WHITE)

tb = add_text_box(slide, Inches(0.8), Inches(1.2), Inches(11), Inches(0.5))
set_text(tb.text_frame, "Consistent user complaints across ALL platforms create our opening", size=18, color=LIGHT_GRAY)

problems = [
    ("Unreliable Outputs", "Monday Sidekick: \"may sometimes provide incorrect results\"\nNotion: features feel \"80% complete\"\nClickUp: AI content \"too generic\"", ACCENT_RED),
    ("Confusing Pricing", "ClickUp: AI add-on costs MORE than the platform\nMonday: credit system changed 8x overnight\nNotion: pricing change called \"shameful\"", ACCENT_ORANGE),
    ("Slow Performance", "Notion: \"freezes for several minutes\"\nClickUp: \"doesn't work on Safari\"\nAll: latency on large datasets", RGBColor(0xFF, 0xD7, 0x00)),
    ("Black-Box AI", "Only Linear shows reasoning\nEvery other platform: no explanation for suggestions\nUsers can't trust what they can't verify", ACCENT_BLUE),
]

for i, (title, body, accent) in enumerate(problems):
    top = Inches(2.0 + i * 1.3)
    # Accent dot
    dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.8), top + Inches(0.08), Inches(0.2), Inches(0.2))
    dot.fill.solid()
    dot.fill.fore_color.rgb = accent
    dot.line.fill.background()
    # Title
    tb = add_text_box(slide, Inches(1.2), top, Inches(3.0), Inches(0.4))
    set_text(tb.text_frame, title, size=20, bold=True, color=accent)
    # Body
    tb = add_text_box(slide, Inches(4.5), top, Inches(8.0), Inches(1.1))
    set_text(tb.text_frame, body, size=14, color=LIGHT_GRAY)


# ============================================================
# SLIDE 5: Our Strategy - Build + Partner
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_light_bg(slide)

tb = add_text_box(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7))
set_text(tb.text_frame, "Recommendation: Build + Partner", size=36, bold=True, color=DARK_TEXT)

# Build column
box = add_shape_box(slide, Inches(0.8), Inches(1.6), Inches(5.5), Inches(5.2), CARD_BG)
bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.6), Inches(5.5), Inches(0.06))
bar.fill.solid()
bar.fill.fore_color.rgb = ACCENT_GREEN
bar.line.fill.background()

tb = add_text_box(slide, Inches(1.1), Inches(1.9), Inches(5.0), Inches(0.5))
set_text(tb.text_frame, "BUILD: Proprietary AI Chat Layer", size=22, bold=True, color=ACCENT_GREEN)

build_items = [
    "Full control over UX, data model, and model selection",
    "Tailored to TaskFlow's unique workflow patterns",
    "Multi-model APIs (Claude, GPT) for best-in-class reasoning",
    "90 days to v1, phased rollout",
    "Team: 4-6 engineers + 1 PM + 1 designer",
]
tb = add_text_box(slide, Inches(1.1), Inches(2.6), Inches(5.0), Inches(4.0))
tf = tb.text_frame
tf.word_wrap = True
set_text(tf, "", size=16)
for j, item in enumerate(build_items):
    if j == 0:
        p = tf.paragraphs[0]
    else:
        p = tf.add_paragraph()
    p.text = f"\u2713  {item}"
    p.font.size = Pt(16)
    p.font.color.rgb = DARK_TEXT
    p.font.name = "Calibri"
    p.space_before = Pt(10)

# Partner column
box = add_shape_box(slide, Inches(6.8), Inches(1.6), Inches(5.5), Inches(5.2), CARD_BG)
bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.8), Inches(1.6), Inches(5.5), Inches(0.06))
bar.fill.solid()
bar.fill.fore_color.rgb = ACCENT_BLUE
bar.line.fill.background()

tb = add_text_box(slide, Inches(7.1), Inches(1.9), Inches(5.0), Inches(0.5))
set_text(tb.text_frame, "PARTNER: AI Platform Connectors", size=22, bold=True, color=ACCENT_BLUE)

partner_items = [
    "Ship connectors for ChatGPT, Claude, MS 365 Copilot",
    "TaskFlow data accessible in tools users already love",
    "Additional discovery channel, not primary experience",
    "Mirrors ClickUp's successful dual strategy",
    "Low-lift, high-visibility marketing win",
]
tb = add_text_box(slide, Inches(7.1), Inches(2.6), Inches(5.0), Inches(4.0))
tf = tb.text_frame
tf.word_wrap = True
set_text(tf, "", size=16)
for j, item in enumerate(partner_items):
    if j == 0:
        p = tf.paragraphs[0]
    else:
        p = tf.add_paragraph()
    p.text = f"\u2713  {item}"
    p.font.size = Pt(16)
    p.font.color.rgb = DARK_TEXT
    p.font.name = "Calibri"
    p.space_before = Pt(10)


# ============================================================
# SLIDE 6: Core Principles
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_light_bg(slide)

tb = add_text_box(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7))
set_text(tb.text_frame, "Four Core Principles", size=36, bold=True, color=DARK_TEXT)

principles = [
    ("1", "Reliability Over Flash", "Ship features that work consistently. Every competitor has \"unreliable\" as a top complaint. Be the platform where AI output is trustworthy.", ACCENT_GREEN),
    ("2", "Transparency Over Magic", "Show users WHY the AI made a recommendation. Linear's approach builds trust. Clear differentiator vs. black-box competitors.", ACCENT_BLUE),
    ("3", "Included, Not Add-On", "Bundle AI into existing plans. ClickUp's $9-28/mo add-on and Monday's credit system create friction. Bundled AI drives adoption.", ACCENT_ORANGE),
    ("4", "Voice-First Differentiator", "Todoist Ramble's 5x conversion rate proves voice-to-task is a killer feature. No enterprise PM tool has this. TaskFlow can be first.", RGBColor(0x9B, 0x59, 0xB6)),
]

for i, (num, title, desc, accent) in enumerate(principles):
    col = i % 2
    row = i // 2
    left = Inches(0.8 + col * 6.1)
    top = Inches(1.5 + row * 2.8)

    box = add_shape_box(slide, left, top, Inches(5.7), Inches(2.5), CARD_BG)

    # Number circle
    circle = slide.shapes.add_shape(MSO_SHAPE.OVAL, left + Inches(0.25), top + Inches(0.3), Inches(0.5), Inches(0.5))
    circle.fill.solid()
    circle.fill.fore_color.rgb = accent
    circle.line.fill.background()
    ctf = circle.text_frame
    ctf.word_wrap = False
    cp = ctf.paragraphs[0]
    cp.text = num
    cp.font.size = Pt(20)
    cp.font.bold = True
    cp.font.color.rgb = WHITE
    cp.font.name = "Calibri"
    cp.alignment = PP_ALIGN.CENTER
    ctf.paragraphs[0].space_before = Pt(0)

    # Title
    tb = add_text_box(slide, left + Inches(1.0), top + Inches(0.3), Inches(4.4), Inches(0.5))
    set_text(tb.text_frame, title, size=22, bold=True, color=accent)

    # Description
    tb = add_text_box(slide, left + Inches(0.3), top + Inches(1.0), Inches(5.1), Inches(1.3))
    set_text(tb.text_frame, desc, size=15, color=DARK_TEXT)


# ============================================================
# SLIDE 7: Feature Prioritization
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_light_bg(slide)

tb = add_text_box(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7))
set_text(tb.text_frame, "Feature Prioritization", size=36, bold=True, color=DARK_TEXT)

phases = [
    ("MUST-HAVE", "Day 1", [
        "Natural language task queries",
        "Project status summaries",
        "Task creation from NL",
        "Smart search",
    ], ACCENT_GREEN),
    ("SHOULD-HAVE", "Day 30-60", [
        "Meeting notes \u2192 action items",
        "Auto-categorization + reasoning",
        "Slack/Teams integration",
        "AI standup summaries",
    ], ACCENT_BLUE),
    ("DIFFERENTIATORS", "Day 60-90", [
        "Voice-to-task capture",
        "AI reasoning transparency",
        "Proactive daily planner",
        "Custom workflow agents",
    ], ACCENT_ORANGE),
    ("FUTURE", "Post-90d", [
        "Multi-model selection",
        "Agent marketplace",
        "Cross-platform intelligence",
    ], MED_GRAY),
]

for i, (label, timing, items, accent) in enumerate(phases):
    left = Inches(0.5 + i * 3.1)
    box = add_shape_box(slide, left, Inches(1.5), Inches(2.9), Inches(5.3), CARD_BG)
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, Inches(1.5), Inches(2.9), Inches(0.06))
    bar.fill.solid()
    bar.fill.fore_color.rgb = accent
    bar.line.fill.background()

    tb = add_text_box(slide, left + Inches(0.2), Inches(1.75), Inches(2.5), Inches(0.4))
    set_text(tb.text_frame, label, size=14, bold=True, color=accent)

    tb = add_text_box(slide, left + Inches(0.2), Inches(2.15), Inches(2.5), Inches(0.35))
    set_text(tb.text_frame, timing, size=12, color=MED_GRAY)

    tb = add_text_box(slide, left + Inches(0.2), Inches(2.7), Inches(2.5), Inches(3.8))
    tf = tb.text_frame
    tf.word_wrap = True
    for j, item in enumerate(items):
        if j == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"\u2022  {item}"
        p.font.size = Pt(14)
        p.font.color.rgb = DARK_TEXT
        p.font.name = "Calibri"
        p.space_before = Pt(8)


# ============================================================
# SLIDE 8: 30/60/90-Day Timeline
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_bg(slide)

tb = add_text_box(slide, Inches(0.8), Inches(0.4), Inches(11), Inches(0.7))
set_text(tb.text_frame, "30/60/90-Day Implementation Timeline", size=36, bold=True, color=WHITE)

timeline_phases = [
    ("DAYS 1-30", "Foundation & Quick Win", "Ship \"Ask TaskFlow\" chat", [
        "Wk 1: Architecture & model selection (Claude API)",
        "Wk 2: Chat UI + data indexing pipeline",
        "Wk 3: NL query engine for tasks & projects",
        "Wk 4: Dogfooding, beta to 5% of users",
    ], "\u2192 Beta AI chat, <2s response time", ACCENT_GREEN),
    ("DAYS 31-60", "Intelligence Layer", "From answers to actions", [
        "Wk 5: Task creation from chat",
        "Wk 6: Auto-categorization + reasoning",
        "Wk 7: Slack/Teams integration",
        "Wk 8: AI standups, expand to 25%",
    ], "\u2192 AI that creates & categorizes work", ACCENT_BLUE),
    ("DAYS 61-90", "Differentiation", "Features no one else has", [
        "Wk 9: Voice-to-task (mobile-first)",
        "Wk 10: Proactive daily planner",
        "Wk 11: Custom workflow agents",
        "Wk 12: GA launch & marketing push",
    ], "\u2192 Voice + planning: unique in market", ACCENT_ORANGE),
]

for i, (period, title, subtitle, items, deliverable, accent) in enumerate(timeline_phases):
    left = Inches(0.5 + i * 4.2)
    box = add_shape_box(slide, left, Inches(1.4), Inches(3.9), Inches(5.5), RGBColor(0x25, 0x25, 0x40))
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, Inches(1.4), Inches(3.9), Inches(0.06))
    bar.fill.solid()
    bar.fill.fore_color.rgb = accent
    bar.line.fill.background()

    tb = add_text_box(slide, left + Inches(0.2), Inches(1.65), Inches(3.5), Inches(0.35))
    set_text(tb.text_frame, period, size=13, bold=True, color=accent)

    tb = add_text_box(slide, left + Inches(0.2), Inches(2.0), Inches(3.5), Inches(0.4))
    set_text(tb.text_frame, title, size=20, bold=True, color=WHITE)

    tb = add_text_box(slide, left + Inches(0.2), Inches(2.45), Inches(3.5), Inches(0.35))
    set_text(tb.text_frame, subtitle, size=13, color=MED_GRAY)

    tb = add_text_box(slide, left + Inches(0.2), Inches(3.0), Inches(3.5), Inches(2.8))
    tf = tb.text_frame
    tf.word_wrap = True
    for j, item in enumerate(items):
        if j == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = item
        p.font.size = Pt(13)
        p.font.color.rgb = LIGHT_GRAY
        p.font.name = "Calibri"
        p.space_before = Pt(8)

    # Deliverable
    tb = add_text_box(slide, left + Inches(0.2), Inches(5.8), Inches(3.5), Inches(0.8))
    set_text(tb.text_frame, deliverable, size=13, bold=True, color=accent)


# ============================================================
# SLIDE 9: Pricing Recommendation
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_light_bg(slide)

tb = add_text_box(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7))
set_text(tb.text_frame, "Pricing: Include AI in All Paid Plans", size=36, bold=True, color=DARK_TEXT)

# Big callout
box = add_shape_box(slide, Inches(0.8), Inches(1.5), Inches(11.7), Inches(1.3), ACCENT_GREEN)
tb = add_text_box(slide, Inches(1.2), Inches(1.7), Inches(11.0), Inches(0.9))
set_text(tb.text_frame, "Do not charge separately for AI. Bundle it into existing plans.", size=26, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

# Evidence
evidence = [
    ("\u2717  ClickUp", "AI add-on ($9-28/mo) is a top user complaint", ACCENT_RED),
    ("\u2717  Monday", "Credit system creates confusion and friction", ACCENT_RED),
    ("\u2717  Notion", "May 2025 pricing change destroyed user trust", ACCENT_RED),
    ("\u2713  Asana", "Bundled AI drives higher adoption", ACCENT_GREEN),
    ("\u2713  Todoist", "Included AI = 5x conversion on engaged users", ACCENT_GREEN),
]

for i, (comp, desc, accent) in enumerate(evidence):
    top = Inches(3.2 + i * 0.7)
    tb = add_text_box(slide, Inches(1.5), top, Inches(2.5), Inches(0.5))
    set_text(tb.text_frame, comp, size=18, bold=True, color=accent)
    tb = add_text_box(slide, Inches(4.2), top, Inches(8.0), Inches(0.5))
    set_text(tb.text_frame, desc, size=17, color=DARK_TEXT)

# Cost management
tb = add_text_box(slide, Inches(0.8), Inches(6.5), Inches(11.7), Inches(0.5))
set_text(tb.text_frame, "Cost management: Fair-use limits (500 queries/user/month standard, unlimited premium)", size=15, color=MED_GRAY, align=PP_ALIGN.CENTER)


# ============================================================
# SLIDE 10: Investment Ask
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_light_bg(slide)

tb = add_text_box(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7))
set_text(tb.text_frame, "Investment Ask", size=36, bold=True, color=DARK_TEXT)

# Resources
resources = [
    ("Engineering", "4-6 engineers\n2 backend/ML, 2 frontend,\n1 infra, 1 mobile"),
    ("Product", "1 PM\ndedicated to AI features"),
    ("Design", "1 designer\nshared after Day 30"),
    ("API Costs", "$5-15K/month\nat scale"),
    ("Timeline", "90 days to GA\nongoing iteration"),
]

for i, (label, detail) in enumerate(resources):
    left = Inches(0.5 + i * 2.5)
    box = add_shape_box(slide, left, Inches(1.5), Inches(2.3), Inches(2.5), CARD_BG)
    tb = add_text_box(slide, left + Inches(0.15), Inches(1.7), Inches(2.0), Inches(0.4))
    set_text(tb.text_frame, label, size=16, bold=True, color=ACCENT_BLUE)
    tb = add_text_box(slide, left + Inches(0.15), Inches(2.2), Inches(2.0), Inches(1.5))
    set_text(tb.text_frame, detail, size=15, color=DARK_TEXT)

# Expected outcomes
tb = add_text_box(slide, Inches(0.8), Inches(4.3), Inches(11), Inches(0.5))
set_text(tb.text_frame, "Expected Outcomes", size=24, bold=True, color=DARK_TEXT)

outcomes = [
    "Feature parity with competitors by Day 30",
    "Differentiated experience by Day 90",
    "Potential 2-5x conversion lift on AI-engaged users (based on Todoist Ramble data)",
]
tb = add_text_box(slide, Inches(1.0), Inches(5.0), Inches(11), Inches(2.0))
tf = tb.text_frame
tf.word_wrap = True
for j, item in enumerate(outcomes):
    if j == 0:
        p = tf.paragraphs[0]
    else:
        p = tf.add_paragraph()
    p.text = f"\u2713  {item}"
    p.font.size = Pt(18)
    p.font.color.rgb = ACCENT_GREEN
    p.font.name = "Calibri"
    p.space_before = Pt(10)


# ============================================================
# SLIDE 11: Risk Register
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_light_bg(slide)

tb = add_text_box(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7))
set_text(tb.text_frame, "Risk Register", size=36, bold=True, color=DARK_TEXT)

risks = [
    ("AI hallucinations", "HIGH", "HIGH", "Confidence scoring, show reasoning, \"verify\" prompts", ACCENT_RED),
    ("API cost overruns", "MED", "MED", "Fair-use limits, caching, model tiering", ACCENT_ORANGE),
    ("User trust (privacy)", "MED", "HIGH", "Transparent data policy, opt-in, SOC 2 messaging", ACCENT_ORANGE),
    ("Competitor update during build", "MED", "LOW", "Phased approach = ship incrementally", ACCENT_GREEN),
    ("Engineering hiring delays", "LOW", "HIGH", "Start with 4 engineers; APIs reduce ML need", ACCENT_GREEN),
]

# Header row
headers = ["Risk", "Likelihood", "Impact", "Mitigation"]
header_lefts = [Inches(0.8), Inches(4.5), Inches(6.0), Inches(7.5)]
header_widths = [Inches(3.5), Inches(1.4), Inches(1.4), Inches(5.0)]

for h, left, width in zip(headers, header_lefts, header_widths):
    tb = add_text_box(slide, left, Inches(1.5), width, Inches(0.4))
    set_text(tb.text_frame, h, size=14, bold=True, color=MED_GRAY)

for i, (risk, likelihood, impact, mitigation, color) in enumerate(risks):
    top = Inches(2.1 + i * 1.0)
    box = add_shape_box(slide, Inches(0.6), top, Inches(12.0), Inches(0.85), CARD_BG)

    tb = add_text_box(slide, Inches(0.8), top + Inches(0.15), Inches(3.5), Inches(0.55))
    set_text(tb.text_frame, risk, size=16, bold=True, color=DARK_TEXT)

    tb = add_text_box(slide, Inches(4.5), top + Inches(0.15), Inches(1.4), Inches(0.55))
    set_text(tb.text_frame, likelihood, size=14, bold=True, color=color, align=PP_ALIGN.CENTER)

    tb = add_text_box(slide, Inches(6.0), top + Inches(0.15), Inches(1.4), Inches(0.55))
    set_text(tb.text_frame, impact, size=14, bold=True, color=color, align=PP_ALIGN.CENTER)

    tb = add_text_box(slide, Inches(7.5), top + Inches(0.15), Inches(5.0), Inches(0.55))
    set_text(tb.text_frame, mitigation, size=14, color=DARK_TEXT)


# ============================================================
# SLIDE 12: Exec Talking Points
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_bg(slide)

tb = add_text_box(slide, Inches(0.8), Inches(0.4), Inches(11), Inches(0.7))
set_text(tb.text_frame, "Talking Points for the Exec Team", size=36, bold=True, color=WHITE)

talking_points = [
    ("\"Should we panic?\"", "No. They're the 6th to ship. The market is far from decided."),
    ("\"Are we too late?\"", "No. No one has gotten it right. The bar is surprisingly low."),
    ("\"What do customers want?\"", "Accurate answers, voice/NL input, transparency, no extra charge."),
    ("\"What's our moat?\"", "Our unique data model and workflow patterns. Generic AI can't match it."),
    ("\"What if we do nothing?\"", "High risk. Within 12 months, no AI chat = no mobile app. A disqualifier."),
    ("\"What about Height ($18M, failed)?\"", "They were a startup. We're an incumbent. That's our advantage."),
]

for i, (question, answer) in enumerate(talking_points):
    top = Inches(1.3 + i * 0.95)
    tb = add_text_box(slide, Inches(0.8), top, Inches(4.5), Inches(0.7))
    set_text(tb.text_frame, question, size=17, bold=True, color=ACCENT_BLUE)
    tb = add_text_box(slide, Inches(5.5), top, Inches(7.5), Inches(0.7))
    set_text(tb.text_frame, answer, size=16, color=LIGHT_GRAY)


# ============================================================
# SLIDE 13: Closing
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_bg(slide)

line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), prs.slide_width, Inches(0.06))
line.fill.solid()
line.fill.fore_color.rgb = ACCENT_BLUE
line.line.fill.background()

tb = add_text_box(slide, Inches(1.5), Inches(2.0), Inches(10), Inches(1.0))
set_text(tb.text_frame, "The competitor's launch is not a crisis.", size=40, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

tb = add_text_box(slide, Inches(1.5), Inches(3.2), Inches(10), Inches(1.0))
set_text(tb.text_frame, "It's a catalyst.", size=44, bold=True, color=ACCENT_GREEN, align=PP_ALIGN.CENTER)

tb = add_text_box(slide, Inches(1.5), Inches(5.0), Inches(10), Inches(1.0))
tf = tb.text_frame
tf.word_wrap = True
set_text(tf, "Build reliable, transparent, voice-enabled AI chat", size=20, color=LIGHT_GRAY, align=PP_ALIGN.CENTER)
add_paragraph(tf, "Bundled into existing plans  |  Shipped in 90 days", size=20, color=LIGHT_GRAY)
tf.paragraphs[-1].alignment = PP_ALIGN.CENTER

tb = add_text_box(slide, Inches(1.5), Inches(6.5), Inches(10), Inches(0.5))
set_text(tb.text_frame, "TaskFlow  |  February 2026  |  Confidential", size=14, color=MED_GRAY, align=PP_ALIGN.CENTER)


# Save
prs.save("/Users/davidduran/ai-lab/response-strategy.pptx")
print("Presentation saved: response-strategy.pptx")
print(f"Total slides: {len(prs.slides)}")
