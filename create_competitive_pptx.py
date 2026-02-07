from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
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
ACCENT_PURPLE = RGBColor(0x9B, 0x59, 0xB6)
ACCENT_INDIGO = RGBColor(0x58, 0x6F, 0xE8)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xCC, 0xCC, 0xCC)
MED_GRAY = RGBColor(0x99, 0x99, 0x99)
DARK_TEXT = RGBColor(0x2D, 0x2D, 0x2D)
LIGHT_BG = RGBColor(0xF5, 0xF7, 0xFA)
CARD_BG = RGBColor(0xFF, 0xFF, 0xFF)
DARK_CARD = RGBColor(0x25, 0x25, 0x40)


def add_dark_bg(slide):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = DARK_BG

def add_light_bg(slide):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = LIGHT_BG

def add_shape_box(slide, left, top, width, height, fill_color):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.fill.background()
    shape.shadow.inherit = False
    return shape

def add_accent_bar(slide, left, top, width, color):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, Inches(0.06))
    bar.fill.solid()
    bar.fill.fore_color.rgb = color
    bar.line.fill.background()

def tb(slide, left, top, width, height):
    return slide.shapes.add_textbox(left, top, width, height)

def set_text(tf, text, size=18, bold=False, color=DARK_TEXT, align=PP_ALIGN.LEFT):
    tf.clear()
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.font.name = "Calibri"
    p.alignment = align

def add_bullets(tf, items, size=15, color=DARK_TEXT, spacing=Pt(8), bullet_char="\u2022"):
    for j, item in enumerate(items):
        if j == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"{bullet_char}  {item}"
        p.font.size = Pt(size)
        p.font.color.rgb = color
        p.font.name = "Calibri"
        p.space_before = spacing


# ============================================================
# SLIDE 1: Title
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_bg(slide)
add_accent_bar(slide, Inches(0), Inches(0), prs.slide_width, ACCENT_BLUE)

t = tb(slide, Inches(1.5), Inches(1.8), Inches(10), Inches(1.2))
set_text(t.text_frame, "Competitive Analysis", size=48, bold=True, color=WHITE)
t = tb(slide, Inches(1.5), Inches(3.0), Inches(10), Inches(0.8))
set_text(t.text_frame, "AI Chat Features in Task Management", size=32, color=ACCENT_BLUE)
t = tb(slide, Inches(1.5), Inches(4.2), Inches(10), Inches(0.5))
set_text(t.text_frame, "TaskFlow Strategic Intelligence Report  |  February 2026", size=18, color=MED_GRAY)
t = tb(slide, Inches(1.5), Inches(5.8), Inches(10), Inches(0.5))
set_text(t.text_frame, "CONFIDENTIAL  \u2014  For Internal Use Only", size=14, color=MED_GRAY)


# ============================================================
# SLIDE 2: Executive Summary
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_light_bg(slide)

t = tb(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7))
set_text(t.text_frame, "Executive Summary", size=36, bold=True, color=DARK_TEXT)

# Key finding callout
box = add_shape_box(slide, Inches(0.8), Inches(1.5), Inches(11.7), Inches(1.2), ACCENT_BLUE)
t = tb(slide, Inches(1.2), Inches(1.7), Inches(11.0), Inches(0.8))
set_text(t.text_frame, "Every major competitor has shipped AI chat. The opportunity is to be better, not faster.", size=24, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

points = [
    ("6 Major Competitors", "Asana, Monday, ClickUp, Notion, Linear, and Todoist have all shipped AI chat features between 2023-2026"),
    ("Market Shifted", "AI has moved from \"add-on\" to \"core experience\" in under 12 months"),
    ("No One Has Won", "User complaints are consistent across ALL platforms: unreliable, confusing pricing, slow, black-box"),
    ("Gaps Exist", "Voice-first, reasoning transparency, and reliable agents are wide open opportunities"),
]

for i, (title, desc) in enumerate(points):
    top = Inches(3.1 + i * 1.05)
    box = add_shape_box(slide, Inches(0.8), top, Inches(11.7), Inches(0.9), CARD_BG)
    t = tb(slide, Inches(1.1), top + Inches(0.12), Inches(3.2), Inches(0.5))
    set_text(t.text_frame, title, size=18, bold=True, color=ACCENT_BLUE)
    t = tb(slide, Inches(4.5), top + Inches(0.12), Inches(7.8), Inches(0.65))
    set_text(t.text_frame, desc, size=16, color=DARK_TEXT)


# ============================================================
# SLIDE 3: Asana Deep Dive
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_light_bg(slide)

t = tb(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7))
set_text(t.text_frame, "Asana \u2014 AI Teammates", size=36, bold=True, color=ACCENT_BLUE)

# Info bar
info_items = ["Launched: Oct 2023", "Pricing: Included in paid plans", "Satisfaction: 88% (28K+ reviews)"]
for i, item in enumerate(info_items):
    t = tb(slide, Inches(0.8 + i * 4.0), Inches(1.3), Inches(3.8), Inches(0.4))
    set_text(t.text_frame, item, size=14, bold=True, color=MED_GRAY)

# Features
box = add_shape_box(slide, Inches(0.8), Inches(1.9), Inches(5.5), Inches(4.8), CARD_BG)
add_accent_bar(slide, Inches(0.8), Inches(1.9), Inches(5.5), ACCENT_GREEN)
t = tb(slide, Inches(1.1), Inches(2.15), Inches(5.0), Inches(0.4))
set_text(t.text_frame, "Feature Set", size=18, bold=True, color=ACCENT_GREEN)
t = tb(slide, Inches(1.1), Inches(2.65), Inches(5.0), Inches(3.8))
t.text_frame.word_wrap = True
add_bullets(t.text_frame, [
    "Smart Chat: NL queries on projects",
    "Smart Summaries: One-click status reports",
    "Smart Reporting: NL \u2192 chart generation",
    "AI Risk Reports: Weekly automated assessments",
    "AI Teammates (beta): Collaborative AI agents",
    "Connectors: ChatGPT, Claude, MS 365 Copilot",
    "PowerPoint dashboard exports",
], size=14, color=DARK_TEXT)

# Strengths
box = add_shape_box(slide, Inches(6.8), Inches(1.9), Inches(5.5), Inches(2.2), CARD_BG)
add_accent_bar(slide, Inches(6.8), Inches(1.9), Inches(5.5), ACCENT_GREEN)
t = tb(slide, Inches(7.1), Inches(2.15), Inches(5.0), Inches(0.4))
set_text(t.text_frame, "Strengths", size=18, bold=True, color=ACCENT_GREEN)
t = tb(slide, Inches(7.1), Inches(2.65), Inches(5.0), Inches(1.3))
t.text_frame.word_wrap = True
add_bullets(t.text_frame, [
    "Enterprise integration depth (MS 365, Google)",
    "No separate AI pricing \u2014 reduces friction",
    "Multi-platform AI connector strategy",
    "Strong enterprise buyer trust",
], size=13, color=DARK_TEXT, spacing=Pt(6), bullet_char="\u2713")

# Weaknesses
box = add_shape_box(slide, Inches(6.8), Inches(4.4), Inches(5.5), Inches(2.3), CARD_BG)
add_accent_bar(slide, Inches(6.8), Inches(4.4), Inches(5.5), ACCENT_RED)
t = tb(slide, Inches(7.1), Inches(4.65), Inches(5.0), Inches(0.4))
set_text(t.text_frame, "Weaknesses", size=18, bold=True, color=ACCENT_RED)
t = tb(slide, Inches(7.1), Inches(5.15), Inches(5.0), Inches(1.3))
t.text_frame.word_wrap = True
add_bullets(t.text_frame, [
    "AI Teammates still in beta",
    "Advanced AI gated behind higher tiers",
    "Smart Chat limited to project data scope",
    "Expensive for small teams",
], size=13, color=DARK_TEXT, spacing=Pt(6), bullet_char="\u2717")


# ============================================================
# SLIDE 4: Monday.com Deep Dive
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_light_bg(slide)

t = tb(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7))
set_text(t.text_frame, "Monday.com \u2014 Sidekick + Agent Factory", size=36, bold=True, color=ACCENT_ORANGE)

info_items = ["Launched: Jul 2025 (Sidekick)", "Pricing: ~$0.08/AI action (credits)", "Adoption: 26M+ AI actions"]
for i, item in enumerate(info_items):
    t = tb(slide, Inches(0.8 + i * 4.0), Inches(1.3), Inches(3.8), Inches(0.4))
    set_text(t.text_frame, item, size=14, bold=True, color=MED_GRAY)

box = add_shape_box(slide, Inches(0.8), Inches(1.9), Inches(5.5), Inches(4.8), CARD_BG)
add_accent_bar(slide, Inches(0.8), Inches(1.9), Inches(5.5), ACCENT_GREEN)
t = tb(slide, Inches(1.1), Inches(2.15), Inches(5.0), Inches(0.4))
set_text(t.text_frame, "Feature Set", size=18, bold=True, color=ACCENT_GREEN)
t = tb(slide, Inches(1.1), Inches(2.65), Inches(5.0), Inches(3.8))
t.text_frame.word_wrap = True
add_bullets(t.text_frame, [
    "Sidekick: Context-aware digital worker per user",
    "Agent Factory: Standalone custom agent builder",
    "Proactive suggestions based on role/company",
    "Multi-step workflow automation",
    "Custom agent voice customization",
    "Cross-platform tool integration",
], size=14, color=DARK_TEXT)

box = add_shape_box(slide, Inches(6.8), Inches(1.9), Inches(5.5), Inches(2.2), CARD_BG)
add_accent_bar(slide, Inches(6.8), Inches(1.9), Inches(5.5), ACCENT_GREEN)
t = tb(slide, Inches(7.1), Inches(2.15), Inches(5.0), Inches(0.4))
set_text(t.text_frame, "Strengths", size=18, bold=True, color=ACCENT_GREEN)
t = tb(slide, Inches(7.1), Inches(2.65), Inches(5.0), Inches(1.3))
t.text_frame.word_wrap = True
add_bullets(t.text_frame, [
    "Agent Factory works outside Monday.com",
    "Proactive AI (suggests, not just responds)",
    "Strong adoption: 150% growth, 45K+ interactions",
    "\"Cut manual work by 50%\" testimonials",
], size=13, color=DARK_TEXT, spacing=Pt(6), bullet_char="\u2713")

box = add_shape_box(slide, Inches(6.8), Inches(4.4), Inches(5.5), Inches(2.3), CARD_BG)
add_accent_bar(slide, Inches(6.8), Inches(4.4), Inches(5.5), ACCENT_RED)
t = tb(slide, Inches(7.1), Inches(4.65), Inches(5.0), Inches(0.4))
set_text(t.text_frame, "Weaknesses", size=18, bold=True, color=ACCENT_RED)
t = tb(slide, Inches(7.1), Inches(5.15), Inches(5.0), Inches(1.3))
t.text_frame.word_wrap = True
add_bullets(t.text_frame, [
    "Early-stage: \"may provide incorrect results\"",
    "Credit pricing confusing (changed 8x Nov 2025)",
    "24-hour per-item charging adds complexity",
    "Limited free trial credits",
], size=13, color=DARK_TEXT, spacing=Pt(6), bullet_char="\u2717")


# ============================================================
# SLIDE 5: ClickUp Deep Dive
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_light_bg(slide)

t = tb(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7))
set_text(t.text_frame, "ClickUp \u2014 Brain (Multi-Model Hub)", size=36, bold=True, color=ACCENT_GREEN)

info_items = ["Launched: Feb 2023 (rebranded Jan 2024)", "Pricing: $9-28/user/mo add-on", "Differentiator: Multi-model AI"]
for i, item in enumerate(info_items):
    t = tb(slide, Inches(0.8 + i * 4.0), Inches(1.3), Inches(3.8), Inches(0.4))
    set_text(t.text_frame, item, size=14, bold=True, color=MED_GRAY)

box = add_shape_box(slide, Inches(0.8), Inches(1.9), Inches(5.5), Inches(4.8), CARD_BG)
add_accent_bar(slide, Inches(0.8), Inches(1.9), Inches(5.5), ACCENT_GREEN)
t = tb(slide, Inches(1.1), Inches(2.15), Inches(5.0), Inches(0.4))
set_text(t.text_frame, "Feature Set", size=18, bold=True, color=ACCENT_GREEN)
t = tb(slide, Inches(1.1), Inches(2.65), Inches(5.0), Inches(3.8))
t.text_frame.word_wrap = True
add_bullets(t.text_frame, [
    "Autopilot Agents: Auto-assign, prioritize, create subtasks",
    "Task Creation Agent from chat & meetings",
    "AI Stand-ups: Daily blocker summaries",
    "AI Notetaker: Transcribes Zoom, Teams",
    "Multi-model: GPT-5, Claude 4.1, o3, o1-mini",
    "Enterprise Search across workspace",
    "Brain MAX: Standalone desktop AI app",
], size=14, color=DARK_TEXT)

box = add_shape_box(slide, Inches(6.8), Inches(1.9), Inches(5.5), Inches(2.2), CARD_BG)
add_accent_bar(slide, Inches(6.8), Inches(1.9), Inches(5.5), ACCENT_GREEN)
t = tb(slide, Inches(7.1), Inches(2.15), Inches(5.0), Inches(0.4))
set_text(t.text_frame, "Strengths", size=18, bold=True, color=ACCENT_GREEN)
t = tb(slide, Inches(7.1), Inches(2.65), Inches(5.0), Inches(1.3))
t.text_frame.word_wrap = True
add_bullets(t.text_frame, [
    "ONLY platform with ALL major AI models",
    "Most comprehensive feature set in market",
    "Brain MAX extends AI beyond the platform",
    "Unlimited AI usage on paid tiers",
], size=13, color=DARK_TEXT, spacing=Pt(6), bullet_char="\u2713")

box = add_shape_box(slide, Inches(6.8), Inches(4.4), Inches(5.5), Inches(2.3), CARD_BG)
add_accent_bar(slide, Inches(6.8), Inches(4.4), Inches(5.5), ACCENT_RED)
t = tb(slide, Inches(7.1), Inches(4.65), Inches(5.0), Inches(0.4))
set_text(t.text_frame, "Weaknesses", size=18, bold=True, color=ACCENT_RED)
t = tb(slide, Inches(7.1), Inches(5.15), Inches(5.0), Inches(1.3))
t.text_frame.word_wrap = True
add_bullets(t.text_frame, [
    "AI add-on costs MORE than core platform",
    "Lag, crashes, \"doesn't work on Safari\"",
    "Steep learning curve on top of complexity",
    "AI content often too generic / unreliable",
], size=13, color=DARK_TEXT, spacing=Pt(6), bullet_char="\u2717")


# ============================================================
# SLIDE 6: Notion Deep Dive
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_light_bg(slide)

t = tb(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7))
set_text(t.text_frame, "Notion \u2014 AI Agents (Notion 3.0)", size=36, bold=True, color=ACCENT_PURPLE)

info_items = ["Launched: Sept 2025 (Agents)", "Pricing: Business $20/user/mo", "Differentiator: Autonomous execution"]
for i, item in enumerate(info_items):
    t = tb(slide, Inches(0.8 + i * 4.0), Inches(1.3), Inches(3.8), Inches(0.4))
    set_text(t.text_frame, item, size=14, bold=True, color=MED_GRAY)

box = add_shape_box(slide, Inches(0.8), Inches(1.9), Inches(5.5), Inches(4.8), CARD_BG)
add_accent_bar(slide, Inches(0.8), Inches(1.9), Inches(5.5), ACCENT_GREEN)
t = tb(slide, Inches(1.1), Inches(2.15), Inches(5.0), Inches(0.4))
set_text(t.text_frame, "Feature Set", size=18, bold=True, color=ACCENT_GREEN)
t = tb(slide, Inches(1.1), Inches(2.65), Inches(5.0), Inches(3.8))
t.text_frame.word_wrap = True
add_bullets(t.text_frame, [
    "AI Agents: Autonomous multi-step project execution",
    "Custom Agents: Run on schedules/triggers offline",
    "AI Writing: Draft, edit, translate content",
    "Q&A: Search workspace + Slack, Google Drive",
    "CSV Analysis: Upload data for instant insights",
    "Multi-model: GPT-5, Claude 4.1, o3",
    "Mobile AI transcriptions (v3.2, Jan 2026)",
], size=14, color=DARK_TEXT)

box = add_shape_box(slide, Inches(6.8), Inches(1.9), Inches(5.5), Inches(2.2), CARD_BG)
add_accent_bar(slide, Inches(6.8), Inches(1.9), Inches(5.5), ACCENT_GREEN)
t = tb(slide, Inches(7.1), Inches(2.15), Inches(5.0), Inches(0.4))
set_text(t.text_frame, "Strengths", size=18, bold=True, color=ACCENT_GREEN)
t = tb(slide, Inches(7.1), Inches(2.65), Inches(5.0), Inches(1.3))
t.text_frame.word_wrap = True
add_bullets(t.text_frame, [
    "True autonomous execution at scale",
    "Update hundreds of pages simultaneously",
    "Deep workspace context awareness",
    "Elegant UX with multiple access patterns",
], size=13, color=DARK_TEXT, spacing=Pt(6), bullet_char="\u2713")

box = add_shape_box(slide, Inches(6.8), Inches(4.4), Inches(5.5), Inches(2.3), CARD_BG)
add_accent_bar(slide, Inches(6.8), Inches(4.4), Inches(5.5), ACCENT_RED)
t = tb(slide, Inches(7.1), Inches(4.65), Inches(5.0), Inches(0.4))
set_text(t.text_frame, "Weaknesses", size=18, bold=True, color=ACCENT_RED)
t = tb(slide, Inches(7.1), Inches(5.15), Inches(5.0), Inches(1.3))
t.text_frame.word_wrap = True
add_bullets(t.text_frame, [
    "May 2025 pricing change: \"shameful & untrustworthy\"",
    "Only 20 LIFETIME AI responses on Free/Plus",
    "Performance issues with 5K+ record databases",
    "Features feel \"80% complete\" with bugs",
], size=13, color=DARK_TEXT, spacing=Pt(6), bullet_char="\u2717")


# ============================================================
# SLIDE 7: Linear Deep Dive
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_light_bg(slide)

t = tb(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7))
set_text(t.text_frame, "Linear \u2014 Product Intelligence", size=36, bold=True, color=ACCENT_INDIGO)

info_items = ["Launched: Aug 2025", "Pricing: Business $14/user/mo+", "Differentiator: AI reasoning transparency"]
for i, item in enumerate(info_items):
    t = tb(slide, Inches(0.8 + i * 4.0), Inches(1.3), Inches(3.8), Inches(0.4))
    set_text(t.text_frame, item, size=14, bold=True, color=MED_GRAY)

box = add_shape_box(slide, Inches(0.8), Inches(1.9), Inches(5.5), Inches(4.8), CARD_BG)
add_accent_bar(slide, Inches(0.8), Inches(1.9), Inches(5.5), ACCENT_GREEN)
t = tb(slide, Inches(1.1), Inches(2.15), Inches(5.0), Inches(0.4))
set_text(t.text_frame, "Feature Set", size=18, bold=True, color=ACCENT_GREEN)
t = tb(slide, Inches(1.1), Inches(2.65), Inches(5.0), Inches(3.8))
t.text_frame.word_wrap = True
add_bullets(t.text_frame, [
    "Auto-triage: Suggests team/project/assignee/labels",
    "Duplicate Detection across backlog",
    "Auto-apply Rules: Configurable auto-triage",
    "Reasoning Transparency: See WHY per suggestion",
    "Semantic Search: NL issue search",
    "Customer conversation \u2192 issue creation",
    "Integrations: Claude, ChatGPT, Cursor",
], size=14, color=DARK_TEXT)

box = add_shape_box(slide, Inches(6.8), Inches(1.9), Inches(5.5), Inches(2.2), CARD_BG)
add_accent_bar(slide, Inches(6.8), Inches(1.9), Inches(5.5), ACCENT_GREEN)
t = tb(slide, Inches(7.1), Inches(2.15), Inches(5.0), Inches(0.4))
set_text(t.text_frame, "Strengths", size=18, bold=True, color=ACCENT_GREEN)
t = tb(slide, Inches(7.1), Inches(2.65), Inches(5.0), Inches(1.3))
t.text_frame.word_wrap = True
add_bullets(t.text_frame, [
    "ONLY platform showing AI reasoning",
    "3.7x faster than Jira, 2.3x faster than Asana",
    "Keyboard-first UX beloved by developers",
    "Opinionated design reduces decision fatigue",
], size=13, color=DARK_TEXT, spacing=Pt(6), bullet_char="\u2713")

box = add_shape_box(slide, Inches(6.8), Inches(4.4), Inches(5.5), Inches(2.3), CARD_BG)
add_accent_bar(slide, Inches(6.8), Inches(4.4), Inches(5.5), ACCENT_RED)
t = tb(slide, Inches(7.1), Inches(4.65), Inches(5.0), Inches(0.4))
set_text(t.text_frame, "Weaknesses", size=18, bold=True, color=ACCENT_RED)
t = tb(slide, Inches(7.1), Inches(5.15), Inches(5.0), Inches(1.3))
t.text_frame.word_wrap = True
add_bullets(t.text_frame, [
    "Software dev teams ONLY \u2014 narrow focus",
    "Limited to Business/Enterprise plans",
    "Single assignee limitation per issue",
    "Not suitable for non-technical teams",
], size=13, color=DARK_TEXT, spacing=Pt(6), bullet_char="\u2717")


# ============================================================
# SLIDE 8: Emerging Players
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_bg(slide)

t = tb(slide, Inches(0.8), Inches(0.4), Inches(11), Inches(0.7))
set_text(t.text_frame, "Emerging Players & Cautionary Tales", size=36, bold=True, color=WHITE)

players = [
    ("Todoist Ramble", "Voice-First AI", "Jan 2026", [
        "Voice-to-task: unstructured speech \u2192 tasks",
        "76K users, 290K sessions in 3 weeks",
        "5x upgrade conversion rate",
        "38 languages, all platforms",
    ], ACCENT_GREEN),
    ("Taskade", "AI Chat Workspace", "2025", [
        "Context-aware workspace AI chat",
        "700+ AI automation task types",
        "$1.6M revenue, 21 employees",
        "Free tier; $8-39/month",
    ], ACCENT_BLUE),
    ("Motion", "AI Employees", "2025", [
        "Role-specific AI agents (7 types)",
        "Custom AI employee builder",
        "Users save 2-5 hours weekly",
        "$19-34/month, no free tier",
    ], ACCENT_ORANGE),
    ("Height", "SHUTDOWN", "Sept 2025", [
        "$18M funding \u2192 still failed",
        "Couldn't compete with incumbents",
        "Pure-play AI PM tools lose",
        "Critical lesson for TaskFlow",
    ], ACCENT_RED),
]

for i, (name, subtitle, date, items, accent) in enumerate(players):
    left = Inches(0.4 + i * 3.2)
    box = add_shape_box(slide, left, Inches(1.4), Inches(2.95), Inches(5.4), DARK_CARD)
    add_accent_bar(slide, left, Inches(1.4), Inches(2.95), accent)

    t = tb(slide, left + Inches(0.2), Inches(1.65), Inches(2.55), Inches(0.4))
    set_text(t.text_frame, name, size=20, bold=True, color=accent)
    t = tb(slide, left + Inches(0.2), Inches(2.05), Inches(2.55), Inches(0.35))
    set_text(t.text_frame, f"{subtitle}  |  {date}", size=12, color=MED_GRAY)

    t = tb(slide, left + Inches(0.2), Inches(2.6), Inches(2.55), Inches(3.8))
    t.text_frame.word_wrap = True
    add_bullets(t.text_frame, items, size=13, color=LIGHT_GRAY, spacing=Pt(8))


# ============================================================
# SLIDE 9: Comparison Matrix
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_light_bg(slide)

t = tb(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7))
set_text(t.text_frame, "Feature Comparison Matrix", size=36, bold=True, color=DARK_TEXT)

# Headers
competitors_h = ["", "Asana", "Monday", "ClickUp", "Notion", "Linear", "Todoist"]
col_widths = [Inches(2.8), Inches(1.5), Inches(1.5), Inches(1.5), Inches(1.5), Inches(1.5), Inches(1.5)]
col_starts = [Inches(0.5)]
for w in col_widths[:-1]:
    col_starts.append(col_starts[-1] + w)

# Header row
for j, (header, left, width) in enumerate(zip(competitors_h, col_starts, col_widths)):
    t = tb(slide, left, Inches(1.3), width, Inches(0.4))
    if j > 0:
        set_text(t.text_frame, header, size=14, bold=True, color=ACCENT_BLUE, align=PP_ALIGN.CENTER)
    else:
        set_text(t.text_frame, header, size=14, bold=True, color=MED_GRAY)

rows = [
    ("AI Chat/Q&A", ["Yes", "Yes", "Yes", "Yes", "Ltd", "No"]),
    ("NL Task Creation", ["Yes", "Yes", "Yes", "Yes", "No", "Voice"]),
    ("Autonomous Agents", ["Beta", "Yes", "Yes", "Yes", "No", "No"]),
    ("Auto-Triage", ["Ltd", "Yes", "Yes", "No", "Yes", "No"]),
    ("Meeting Transcription", ["No", "No", "Yes", "Yes", "No", "No"]),
    ("Multi-Model", ["No", "No", "Yes", "Yes", "No", "No"]),
    ("Status Summaries", ["Yes", "Yes", "Yes", "Yes", "No", "No"]),
    ("Voice Input", ["No", "No", "No", "No", "No", "Yes"]),
    ("Custom Agent Builder", ["No", "Yes", "Yes", "Yes", "No", "No"]),
    ("Reasoning Transparency", ["No", "No", "No", "No", "Yes", "No"]),
    ("AI in Base Price", ["Yes", "Credits", "Add-on", "Biz+", "Biz+", "Yes"]),
]

for i, (feature, values) in enumerate(rows):
    top = Inches(1.8 + i * 0.47)
    bg_color = CARD_BG if i % 2 == 0 else LIGHT_BG
    box = add_shape_box(slide, Inches(0.4), top, Inches(12.4), Inches(0.44), bg_color)

    t = tb(slide, Inches(0.5), top + Inches(0.05), Inches(2.8), Inches(0.35))
    set_text(t.text_frame, feature, size=13, bold=True, color=DARK_TEXT)

    for j, val in enumerate(values):
        t = tb(slide, col_starts[j + 1], top + Inches(0.05), col_widths[j + 1], Inches(0.35))
        if val == "Yes":
            color = ACCENT_GREEN
        elif val in ("No", "Add-on"):
            color = ACCENT_RED
        elif val in ("Beta", "Ltd", "Credits", "Biz+"):
            color = ACCENT_ORANGE
        elif val == "Voice":
            color = ACCENT_BLUE
        else:
            color = DARK_TEXT
        set_text(t.text_frame, val, size=13, bold=True, color=color, align=PP_ALIGN.CENTER)


# ============================================================
# SLIDE 10: Key Market Trends
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_bg(slide)

t = tb(slide, Inches(0.8), Inches(0.4), Inches(11), Inches(0.7))
set_text(t.text_frame, "7 Key Market Trends", size=36, bold=True, color=WHITE)

trends = [
    ("AI Bundling Is Winning", "Included pricing (Asana, Todoist) beats add-ons and credits"),
    ("Multi-Model Is Table Stakes", "ClickUp & Notion offer GPT-5, Claude, o3 in one subscription"),
    ("Voice-First Is the Breakout UX", "Todoist Ramble: 5x conversion. No enterprise player has this yet"),
    ("Autonomous Agents Overpromised", "Everyone ships them, nobody's reliable. Gap = opportunity"),
    ("Pure-Play AI PM Tools Die", "Height shut down ($18M funding). Incumbents win by adding AI"),
    ("Transparency Builds Trust", "Only Linear shows reasoning. Enterprise buyers want to know WHY"),
    ("Integration Is Non-Negotiable", "Slack, MS 365, Google, ChatGPT, Claude. Siloed AI is dead"),
]

colors = [ACCENT_GREEN, ACCENT_BLUE, ACCENT_ORANGE, ACCENT_RED, ACCENT_PURPLE, ACCENT_INDIGO, ACCENT_GREEN]

for i, ((title, desc), accent) in enumerate(zip(trends, colors)):
    top = Inches(1.3 + i * 0.83)
    # Number
    t = tb(slide, Inches(0.8), top, Inches(0.5), Inches(0.5))
    set_text(t.text_frame, str(i + 1), size=20, bold=True, color=accent)
    # Title
    t = tb(slide, Inches(1.3), top, Inches(4.5), Inches(0.5))
    set_text(t.text_frame, title, size=18, bold=True, color=accent)
    # Description
    t = tb(slide, Inches(6.0), top, Inches(6.5), Inches(0.5))
    set_text(t.text_frame, desc, size=16, color=LIGHT_GRAY)


# ============================================================
# SLIDE 11: Gaps & Opportunities
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_light_bg(slide)

t = tb(slide, Inches(0.8), Inches(0.5), Inches(11), Inches(0.7))
set_text(t.text_frame, "Gaps & Opportunities for TaskFlow", size=36, bold=True, color=DARK_TEXT)

# Underserved areas
box = add_shape_box(slide, Inches(0.8), Inches(1.5), Inches(5.8), Inches(5.3), CARD_BG)
add_accent_bar(slide, Inches(0.8), Inches(1.5), Inches(5.8), ACCENT_GREEN)
t = tb(slide, Inches(1.1), Inches(1.75), Inches(5.3), Inches(0.4))
set_text(t.text_frame, "Underserved \u2014 No Competitor Does Well", size=18, bold=True, color=ACCENT_GREEN)

gaps = [
    "Voice-first task management \u2014 Only Todoist; no enterprise player",
    "AI reasoning transparency \u2014 Only Linear; others are black boxes",
    "Reliable autonomous agents \u2014 Everyone ships, nobody's reliable",
    "Affordable AI for small teams \u2014 Most gate behind expensive tiers",
    "Cross-platform task intelligence \u2014 Email + calendar + Slack + tasks",
    "Proactive daily planning \u2014 Sunsama's approach is novel but niche",
]
t = tb(slide, Inches(1.1), Inches(2.3), Inches(5.3), Inches(4.2))
t.text_frame.word_wrap = True
add_bullets(t.text_frame, gaps, size=14, color=DARK_TEXT, spacing=Pt(10))

# Must match
box = add_shape_box(slide, Inches(7.0), Inches(1.5), Inches(5.5), Inches(5.3), CARD_BG)
add_accent_bar(slide, Inches(7.0), Inches(1.5), Inches(5.5), ACCENT_BLUE)
t = tb(slide, Inches(7.3), Inches(1.75), Inches(5.0), Inches(0.4))
set_text(t.text_frame, "Must Match \u2014 Competitors Do Well", size=18, bold=True, color=ACCENT_BLUE)

must_match = [
    "Natural language task creation and queries",
    "Project status summaries and reporting",
    "Integration with ChatGPT, Claude, MS 365",
    "Meeting transcription & action item extraction",
    "Basic autonomous workflows (auto-assign, auto-categorize)",
]
t = tb(slide, Inches(7.3), Inches(2.3), Inches(5.0), Inches(4.2))
t.text_frame.word_wrap = True
add_bullets(t.text_frame, must_match, size=14, color=DARK_TEXT, spacing=Pt(10))


# ============================================================
# SLIDE 12: Closing
# ============================================================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_bg(slide)
add_accent_bar(slide, Inches(0), Inches(0), prs.slide_width, ACCENT_BLUE)

t = tb(slide, Inches(1.5), Inches(2.0), Inches(10), Inches(1.0))
set_text(t.text_frame, "The market is early.", size=40, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
t = tb(slide, Inches(1.5), Inches(3.0), Inches(10), Inches(1.0))
set_text(t.text_frame, "No one has won.", size=40, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
t = tb(slide, Inches(1.5), Inches(4.2), Inches(10), Inches(1.0))
set_text(t.text_frame, "The opportunity is to be better, not faster.", size=36, bold=True, color=ACCENT_GREEN, align=PP_ALIGN.CENTER)

t = tb(slide, Inches(1.5), Inches(6.2), Inches(10), Inches(0.5))
set_text(t.text_frame, "TaskFlow  |  February 2026  |  Confidential", size=14, color=MED_GRAY, align=PP_ALIGN.CENTER)


# Save
prs.save("/Users/davidduran/ai-lab/competitive-analysis.pptx")
print("Presentation saved: competitive-analysis.pptx")
print(f"Total slides: {len(prs.slides)}")
