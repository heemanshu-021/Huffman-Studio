#!/usr/bin/env python3
"""
Huffman Studio — Professional Project Presentation Generator (16:9 Widescreen)
Generates an 18-slide PowerPoint presentation with real screenshots, dark SaaS developer theme,
clean structured cards, and comprehensive speaker notes.
"""

import os
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# Paths
OUTPUT_DIR = "/Users/heemanshusingh/Huffman-Studio/presentation"
ASSETS_DIR = os.path.join(OUTPUT_DIR, "assets")
PPTX_PATH = os.path.join(OUTPUT_DIR, "Huffman-Studio-Project-Presentation.pptx")

# 16:9 Dimensions
SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)

# Color Palette (Dark Theme with Emerald & Cyan Accents)
BG_COLOR = RGBColor(11, 15, 25)           # #0B0F19 Near-black canvas
CARD_BG = RGBColor(18, 24, 40)            # #121828 Deep slate card
CARD_BG_LIGHT = RGBColor(26, 35, 58)      # #1A233A Elevated card
CARD_BORDER = RGBColor(38, 52, 82)        # #263452 Subtle border stroke
EMERALD_BORDER = RGBColor(16, 185, 129)   # #10B981 Accent border
CYAN_BORDER = RGBColor(6, 182, 212)       # #06B6D4 Accent border

TEXT_WHITE = RGBColor(248, 250, 252)      # #F8FAFC Heading / primary
TEXT_MUTED = RGBColor(148, 163, 184)      # #94A3B8 Secondary
TEXT_SUB = RGBColor(203, 213, 225)        # #CBD5E1 Body text
TEXT_DARK = RGBColor(11, 15, 25)

ACCENT_EMERALD = RGBColor(16, 185, 129)   # #10B981 Primary accent
ACCENT_CYAN = RGBColor(6, 182, 212)       # #06B6D4 Secondary accent
ACCENT_INDIGO = RGBColor(99, 102, 241)    # #6366F1 Accent
ACCENT_AMBER = RGBColor(245, 158, 11)     # #F59E0B Warning / caution
ACCENT_ROSE = RGBColor(244, 63, 94)       # #F43F5E Error / alert


def set_slide_background(slide):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = BG_COLOR


def add_header(slide, category_text, title_text, subtitle_text, slide_num_str):
    """Adds a standard premium header to slides 2-18"""
    # Category Pill
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.42), Inches(2.2), Inches(0.28))
    pill.fill.solid()
    pill.fill.fore_color.rgb = RGBColor(16, 185, 129)
    pill.line.color.rgb = RGBColor(16, 185, 129)
    tf = pill.text_frame
    tf.word_wrap = False
    p = tf.paragraphs[0]
    p.text = category_text.upper()
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_DARK
    p.alignment = PP_ALIGN.CENTER

    # Slide Number Indicator
    num_box = slide.shapes.add_textbox(Inches(11.5), Inches(0.38), Inches(1.1), Inches(0.35))
    ntf = num_box.text_frame
    np = ntf.paragraphs[0]
    np.text = slide_num_str
    np.font.name = "Arial"
    np.font.size = Pt(11)
    np.font.bold = True
    np.font.color.rgb = ACCENT_CYAN
    np.alignment = PP_ALIGN.RIGHT

    # Slide Title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.75), Inches(11.8), Inches(0.55))
    ttf = title_box.text_frame
    ttf.word_wrap = True
    tp = ttf.paragraphs[0]
    tp.text = title_text
    tp.font.name = "Arial"
    tp.font.size = Pt(22)
    tp.font.bold = True
    tp.font.color.rgb = TEXT_WHITE

    # Slide Subtitle
    sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.3), Inches(11.8), Inches(0.35))
    stf = sub_box.text_frame
    stf.word_wrap = True
    sp = stf.paragraphs[0]
    sp.text = subtitle_text
    sp.font.name = "Arial"
    sp.font.size = Pt(11)
    sp.font.color.rgb = TEXT_MUTED

    # Bottom Footer Line
    footer_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(7.05), Inches(11.733), Inches(0.015))
    footer_line.fill.solid()
    footer_line.fill.fore_color.rgb = RGBColor(30, 41, 65)
    footer_line.line.fill.background()

    # Footer Text Left & Right
    foot_left = slide.shapes.add_textbox(Inches(0.8), Inches(7.08), Inches(6.0), Inches(0.3))
    fl_p = foot_left.text_frame.paragraphs[0]
    fl_p.text = "Huffman Studio — Lossless Text Compression & Archive System"
    fl_p.font.name = "Arial"
    fl_p.font.size = Pt(9)
    fl_p.font.color.rgb = RGBColor(100, 116, 139)

    foot_right = slide.shapes.add_textbox(Inches(8.5), Inches(7.08), Inches(4.033), Inches(0.3))
    fr_p = foot_right.text_frame.paragraphs[0]
    fr_p.text = "Java 21 LTS · Spring Boot · React 18 · TypeScript"
    fr_p.font.name = "Arial"
    fr_p.font.size = Pt(9)
    fr_p.font.color.rgb = RGBColor(100, 116, 139)
    fr_p.alignment = PP_ALIGN.RIGHT


def add_card(slide, left, top, width, height, bg=CARD_BG, border=CARD_BORDER):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg
    shape.line.color.rgb = border
    shape.line.width = Pt(1)
    return shape


def add_screenshot(slide, img_name, left, top, width, height, title=None, caption=None):
    img_path = os.path.join(ASSETS_DIR, img_name)
    if os.path.exists(img_path):
        frame = add_card(slide, left - Inches(0.03), top - Inches(0.03), width + Inches(0.06), height + Inches(0.06), bg=CARD_BG_LIGHT, border=ACCENT_EMERALD)
        pic = slide.shapes.add_picture(img_path, left, top, width=width, height=height)
        if title or caption:
            cap_box = slide.shapes.add_textbox(left, top + height + Inches(0.02), width, Inches(0.28))
            cp = cap_box.text_frame.paragraphs[0]
            cp.text = f"{title}: {caption}" if title and caption else (title or caption)
            cp.font.name = "Arial"
            cp.font.size = Pt(8.5)
            cp.font.bold = True
            cp.font.color.rgb = ACCENT_CYAN
            cp.alignment = PP_ALIGN.CENTER
        return pic
    else:
        card = add_card(slide, left, top, width, height, bg=CARD_BG, border=ACCENT_AMBER)
        tf = card.text_frame
        p = tf.paragraphs[0]
        p.text = f"[Screenshot: {img_name}]"
        p.font.color.rgb = ACCENT_AMBER
        return card


def set_speaker_notes(slide, notes):
    slide.notes_slide.notes_text_frame.text = notes.strip()


print("Initializing Huffman Studio presentation builder...")
prs = Presentation()
prs.slide_width = SLIDE_WIDTH
prs.slide_height = SLIDE_HEIGHT
blank_layout = prs.slide_layouts[6]

# =========================================================================
# SLIDE 1 — TITLE SLIDE
# =========================================================================
slide1 = prs.slides.add_slide(blank_layout)
set_slide_background(slide1)

bg_glow = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.8), Inches(11.733), Inches(5.9))
bg_glow.fill.solid()
bg_glow.fill.fore_color.rgb = RGBColor(16, 22, 38)
bg_glow.line.color.rgb = RGBColor(30, 45, 75)
bg_glow.line.width = Pt(1.5)

pill1 = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), Inches(1.2), Inches(2.3), Inches(0.32))
pill1.fill.solid()
pill1.fill.fore_color.rgb = ACCENT_EMERALD
pill1.line.color.rgb = ACCENT_EMERALD
p1 = pill1.text_frame.paragraphs[0]
p1.text = "ACADEMIC PROJECT DEFENSE"
p1.font.name = "Arial"
p1.font.size = Pt(9.5)
p1.font.bold = True
p1.font.color.rgb = TEXT_DARK
p1.alignment = PP_ALIGN.CENTER

pill2 = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(3.65), Inches(1.2), Inches(1.9), Inches(0.32))
pill2.fill.solid()
pill2.fill.fore_color.rgb = RGBColor(20, 35, 60)
pill2.line.color.rgb = ACCENT_CYAN
p2 = pill2.text_frame.paragraphs[0]
p2.text = "PURE JAVA 21 ENGINE"
p2.font.name = "Arial"
p2.font.size = Pt(9.5)
p2.font.bold = True
p2.font.color.rgb = ACCENT_CYAN
p2.alignment = PP_ALIGN.CENTER

pill3 = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(5.7), Inches(1.2), Inches(1.9), Inches(0.32))
pill3.fill.solid()
pill3.fill.fore_color.rgb = RGBColor(20, 35, 60)
pill3.line.color.rgb = ACCENT_INDIGO
p3 = pill3.text_frame.paragraphs[0]
p3.text = "CRC-32 VERIFIED"
p3.font.name = "Arial"
p3.font.size = Pt(9.5)
p3.font.bold = True
p3.font.color.rgb = ACCENT_INDIGO
p3.alignment = PP_ALIGN.CENTER

tb_title = slide1.shapes.add_textbox(Inches(1.2), Inches(1.75), Inches(10.8), Inches(1.1))
t_tf = tb_title.text_frame
t_tf.word_wrap = True
tp = t_tf.paragraphs[0]
tp.text = "HUFFMAN STUDIO"
tp.font.name = "Arial Black"
tp.font.size = Pt(44)
tp.font.bold = True
tp.font.color.rgb = TEXT_WHITE

tb_sub = slide1.shapes.add_textbox(Inches(1.2), Inches(2.9), Inches(10.8), Inches(0.6))
s_tf = tb_sub.text_frame
s_tf.word_wrap = True
sp = s_tf.paragraphs[0]
sp.text = "Professional Text Compression & Binary Archive System"
sp.font.name = "Arial"
sp.font.size = Pt(20)
sp.font.bold = True
sp.font.color.rgb = ACCENT_EMERALD

tb_tag = slide1.shapes.add_textbox(Inches(1.2), Inches(3.55), Inches(10.8), Inches(0.5))
tg_tf = tb_tag.text_frame
tg_tf.word_wrap = True
tgp = tg_tf.paragraphs[0]
tgp.text = "Authentic Bitstream Packing, Preorder Tree Serialization & CRC-32 Data Integrity"
tgp.font.name = "Arial"
tgp.font.size = Pt(13)
tgp.font.color.rgb = TEXT_MUTED

card_left = add_card(slide1, Inches(1.2), Inches(4.3), Inches(5.2), Inches(2.0), bg=CARD_BG, border=CARD_BORDER)
ltf = card_left.text_frame
ltf.word_wrap = True
lp1 = ltf.paragraphs[0]
lp1.text = "STUDENT & COURSE DETAILS"
lp1.font.name = "Arial"
lp1.font.size = Pt(10.5)
lp1.font.bold = True
lp1.font.color.rgb = ACCENT_CYAN

lp2 = ltf.add_paragraph()
lp2.text = "• Presenter: Heemanshu Singh"
lp2.font.size = Pt(11)
lp2.font.color.rgb = TEXT_WHITE

lp3 = ltf.add_paragraph()
lp3.text = "• Course: 25CSE0202 — Programming in Java / Algorithms"
lp3.font.size = Pt(10)
lp3.font.color.rgb = TEXT_SUB

lp4 = ltf.add_paragraph()
lp4.text = "• Institution: Chitkara University, Punjab"
lp4.font.size = Pt(10)
lp4.font.color.rgb = TEXT_MUTED

card_right = add_card(slide1, Inches(6.6), Inches(4.3), Inches(5.5), Inches(2.0), bg=CARD_BG, border=CARD_BORDER)
rtf = card_right.text_frame
rtf.word_wrap = True
rp1 = rtf.paragraphs[0]
rp1.text = "ENGINEERING HIGHLIGHTS"
rp1.font.name = "Arial"
rp1.font.size = Pt(10.5)
rp1.font.bold = True
rp1.font.color.rgb = ACCENT_EMERALD

rp2 = rtf.add_paragraph()
rp2.text = "• 100% Lossless Restoration via IEEE 802.3 CRC-32 Checksums"
rp2.font.size = Pt(10)
rp2.font.color.rgb = TEXT_SUB

rp3 = rtf.add_paragraph()
rp3.text = "• Pure Java 21 Min-Heap Engine & Custom .huf Binary Container"
rp3.font.size = Pt(10)
rp3.font.color.rgb = TEXT_SUB

rp4 = rtf.add_paragraph()
rp4.text = "• React 18 + Vite SPA with Interactive SVG Tree Visualizer"
rp4.font.size = Pt(10)
rp4.font.color.rgb = TEXT_SUB

rp5 = rtf.add_paragraph()
rp5.text = "• 188 JUnit 5 Automated Unit & Integration Tests (100% Pass)"
rp5.font.size = Pt(10)
rp5.font.color.rgb = TEXT_SUB

set_speaker_notes(slide1, """
Good morning respected evaluators, professors, and peers.
Today, I am proud to present Huffman Studio, a complete full-stack text compression and binary archive system.
While Huffman coding is a foundational concept taught in data structures and algorithms, most academic implementations stop at toy demonstrations that write simulated bit strings like '0101' as ASCII text.
Huffman Studio bridges the gap between academic theory and production software engineering by implementing authentic bit-level byte packing using custom BitWriter and BitReader abstractions, a proprietary self-contained .huf binary container format, full Unicode 15.0 multi-byte support, CRC-32 integrity validation, and an interactive React-based diagnostic visualizer powered by a Java 21 Spring Boot REST backend.
Over the next 15 minutes, I will walk you through the theoretical principles, system architecture, binary file specifications, real live application workflows, and our comprehensive testing suite.
""")

# =========================================================================
# SLIDE 2 — INTRODUCTION
# =========================================================================
slide2 = prs.slides.add_slide(blank_layout)
set_slide_background(slide2)
add_header(slide2, "FOUNDATIONAL CONCEPTS", "Introduction to Data Compression", "Why lossless data compression matters and how variable-length entropy coding works", "02 / 18")

c1 = add_card(slide2, Inches(0.8), Inches(1.85), Inches(3.6), Inches(4.9))
t1 = c1.text_frame
t1.word_wrap = True
p = t1.paragraphs[0]
p.text = "1. What is Compression?"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = ACCENT_EMERALD

bullets1 = [
    ("Lossless vs. Lossy:", "Text, database records, and executable archives require 100% exact, bit-for-bit restoration. Lossy methods (e.g. JPEG) cannot be used on text."),
    ("Bandwidth & Storage:", "Uncompressed text consumes massive disk footprint and network bandwidth across modern cloud systems."),
    ("Statistical Redundancy:", "Natural language and code contain non-uniform character distributions ripe for entropy encoding.")
]
for title, desc in bullets1:
    bp1 = t1.add_paragraph()
    bp1.text = f"• {title}"
    bp1.font.bold = True
    bp1.font.size = Pt(11)
    bp1.font.color.rgb = TEXT_WHITE
    bp2 = t1.add_paragraph()
    bp2.text = f"  {desc}"
    bp2.font.size = Pt(10)
    bp2.font.color.rgb = TEXT_SUB

c2 = add_card(slide2, Inches(4.7), Inches(1.85), Inches(3.8), Inches(4.9))
t2 = c2.text_frame
t2.word_wrap = True
p = t2.paragraphs[0]
p.text = "2. Fixed vs. Variable Length"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = ACCENT_CYAN

bullets2 = [
    ("Fixed-Length (ASCII/UTF-8):", "Every symbol uses at least 8 bits (1 byte) regardless of whether it appears 10,000 times or once."),
    ("Variable-Length Coding:", "Assigns short bit sequences (e.g. 2–4 bits) to frequent symbols like 'e' or space, and longer codes (e.g. 10–12 bits) to rare symbols."),
    ("Prefix-Free Guarantee:", "No assigned code is a prefix of another code. Decoders read a continuous stream unambiguously without delimiters.")
]
for title, desc in bullets2:
    bp1 = t2.add_paragraph()
    bp1.text = f"• {title}"
    bp1.font.bold = True
    bp1.font.size = Pt(11)
    bp1.font.color.rgb = TEXT_WHITE
    bp2 = t2.add_paragraph()
    bp2.text = f"  {desc}"
    bp2.font.size = Pt(10)
    bp2.font.color.rgb = TEXT_SUB

c3 = add_card(slide2, Inches(8.8), Inches(1.85), Inches(3.733), Inches(4.9), border=EMERALD_BORDER)
t3 = c3.text_frame
t3.word_wrap = True
p = t3.paragraphs[0]
p.text = "3. Worked Example: 74% Savings"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = ACCENT_EMERALD

sample_box = [
    ("Target Input String:", "'AAAAAAABBBCCD' (13 chars)"),
    ("Standard 8-Bit ASCII:", "13 chars × 8 bits = 104 bits (13 bytes)"),
    ("Huffman Code Assignments:", "• 'A' (freq 7) → '0' (1 bit)\n• 'B' (freq 3) → '10' (2 bits)\n• 'C' (freq 2) → '110' (3 bits)\n• 'D' (freq 1) → '111' (3 bits)"),
    ("Encoded Payload Bits:", "(7×1) + (3×2) + (2×3) + (1×3)\n= 7 + 6 + 6 + 3 = 22 bits!"),
    ("Net Space Reduction:", "From 104 bits down to 22 bits\nSpace Savings: 78.8%!")
]
for title, desc in sample_box:
    bp1 = t3.add_paragraph()
    bp1.text = title
    bp1.font.bold = True
    bp1.font.size = Pt(10.5)
    bp1.font.color.rgb = ACCENT_CYAN
    bp2 = t3.add_paragraph()
    bp2.text = desc
    bp2.font.size = Pt(10)
    bp2.font.color.rgb = TEXT_WHITE

set_speaker_notes(slide2, """
To understand why Huffman Studio exists, we must first look at how standard computers represent text.
In standard ASCII or UTF-8, every character consumes at least 8 bits, whether it is the most common letter 'e' or a rare character like 'z'.
In natural language and source code, character frequencies are heavily skewed.
Huffman coding capitalizes on this statistical redundancy by assigning variable-length binary codes: frequent symbols get short codes, and rare symbols get longer codes.
As shown in our comparison matrix on the right, an input of 13 characters can be reduced from 104 bits down to just 22 bits, achieving over 78% compression on the raw bitstream!
Huffman Studio takes this mathematical advantage and turns it into real, downloadable binary archives with byte-for-byte lossless fidelity.
""")

# =========================================================================
# SLIDE 3 — PROBLEM STATEMENT
# =========================================================================
slide3 = prs.slides.add_slide(blank_layout)
set_slide_background(slide3)
add_header(slide3, "PROBLEM CONTEXT", "Problem Statement & Industry Gaps", "Bridging the divide between textbook academic theory and real-world archive engineering", "03 / 18")

cards3 = [
    ("Storage & Bandwidth Bloat", "Text Representation Inefficiencies", [
        "Uncompressed text files, server logs, JSON REST payloads, and source code repositories waste tremendous storage and cloud network transfer costs.",
        "Traditional 8-bit or 16-bit encoding treats every character identically, ignoring empirical probability distributions."
    ], Inches(0.8), Inches(1.85), Inches(5.7), Inches(2.35), ACCENT_ROSE),
    
    ("Academic Simulation Trap", "Toy Demonstrations vs. True Bit Packing", [
        "Most classroom Huffman programs simulate compression by writing ASCII characters '0' and '1' to output files.",
        "Writing '0' as an ASCII byte actually MULTIPLIES file size by 8x instead of compressing it! Real compression requires genuine bitwise bit-packing."
    ], Inches(6.8), Inches(1.85), Inches(5.7), Inches(2.35), ACCENT_AMBER),

    ("Container Portability Void", "The Missing Self-Contained Archive", [
        "Decompressors cannot rely on shared in-memory state or external frequency tables. The archive must carry its own tree topology.",
        "Without a standardized binary file format (magic bytes, headers, tree serialization), archives cannot be decompressed independently across machines."
    ], Inches(0.8), Inches(4.45), Inches(5.7), Inches(2.35), ACCENT_CYAN),

    ("Data Integrity & Unicode Gaps", "Silent Corruption & Multi-Byte Crashes", [
        "Standard implementations crash on emojis, Devanagari, and CJK characters due to Java's 16-bit char surrogate-pair splitting.",
        "Without bit-level verification (e.g. CRC-32), bit corruption or truncation during transit goes undetected, leading to corrupted restored output."
    ], Inches(6.8), Inches(4.45), Inches(5.7), Inches(2.35), ACCENT_EMERALD)
]

for title, sub, bullets, l, t, w, h, accent in cards3:
    c = add_card(slide3, l, t, w, h, bg=CARD_BG, border=CARD_BORDER)
    tf = c.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.text = title
    p1.font.size = Pt(13)
    p1.font.bold = True
    p1.font.color.rgb = accent
    
    p2 = tf.add_paragraph()
    p2.text = sub
    p2.font.size = Pt(10)
    p2.font.color.rgb = TEXT_MUTED
    
    for b in bullets:
        bp = tf.add_paragraph()
        bp.text = f"• {b}"
        bp.font.size = Pt(9.5)
        bp.font.color.rgb = TEXT_SUB

set_speaker_notes(slide3, """
The core motivation behind Huffman Studio addresses four critical challenges.
First, real-world text data contains enormous redundancy, yet standard systems store it uncompressed.
Second, in university coursework, students often write programs that simulate Huffman coding by outputting strings of '0' and '1' characters—which actually increases file size by 800% because each '0' is stored as an 8-bit ASCII character!
Third, real archive formats like ZIP or GZIP are self-contained: when you send a compressed file to another machine, that machine has no prior knowledge of your text, so the archive must store the reconstruction rules compactly.
Fourth, traditional implementations crash when handling modern Unicode like emojis or Hindi text, and they lack integrity verification.
Huffman Studio solves all four problems in a unified full-stack engineering solution.
""")

# =========================================================================
# SLIDE 4 — PROJECT OBJECTIVES
# =========================================================================
slide4 = prs.slides.add_slide(blank_layout)
set_slide_background(slide4)
add_header(slide4, "SYSTEM GOALS", "Core Project Objectives", "Delivering a production-quality, mathematically rigorous compression platform", "04 / 18")

obj_items = [
    ("1. Pure Java 21 Algorithmic Engine", "Implement frequency counting, min-heap priority queue construction, DFS code generation, and bitstream serialization from scratch with zero third-party compression libraries.", ACCENT_EMERALD),
    ("2. Authentic .huf Binary Container", "Design a custom binary container format featuring a 29-byte big-endian fixed header, preorder tree topology serialization, and packed payload stream with bit padding elimination.", ACCENT_CYAN),
    ("3. Guaranteed Lossless Integrity via CRC-32", "Incorporate IEEE 802.3 CRC-32 cyclic redundancy checks to guarantee byte-for-byte identity between original and restored text files upon decompression.", ACCENT_INDIGO),
    ("4. Complete Unicode 15.0 & Edge Case Support", "Support the full Unicode spectrum (0 to 0x10FFFF) via 32-bit code points (including emojis, Hindi, CJK) and gracefully handle edge cases (empty strings, single characters).", ACCENT_AMBER),
    ("5. Full-Stack Web Suite with Live Tree Visualizer", "Build an intuitive React 18 single-page application with real-time backend health monitoring, drag-and-drop file processing, and an interactive pan/zoom SVG Huffman tree visualizer.", ACCENT_EMERALD),
    ("6. Enterprise-Grade Verification & Testing", "Establish complete software reliability through a 188-test automated JUnit 5 and MockMvc test suite validating edge cases, corrupted archives, and REST API contracts.", ACCENT_CYAN)
]

for idx, (title, desc, accent) in enumerate(obj_items):
    col = idx % 2
    row = idx // 2
    l = Inches(0.8 + col * 5.95)
    t = Inches(1.85 + row * 1.65)
    w = Inches(5.75)
    h = Inches(1.5)
    
    card = add_card(slide4, l, t, w, h, bg=CARD_BG, border=CARD_BORDER)
    tf = card.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.text = title
    p1.font.size = Pt(12.5)
    p1.font.bold = True
    p1.font.color.rgb = accent
    
    p2 = tf.add_paragraph()
    p2.text = desc
    p2.font.size = Pt(10)
    p2.font.color.rgb = TEXT_SUB

set_speaker_notes(slide4, """
Our project objectives were defined with high academic and software engineering rigor.
First, we set out to build a pure Java 21 engine with zero external compression libraries—every bit manipulation, min-heap operation, and tree walk is written from scratch.
Second, we designed the .huf binary container format to ensure files are fully portable and decompressible on any system.
Third, we instituted strict lossless integrity verification using CRC-32 checksums.
Fourth, we engineered full Unicode code-point support, guaranteeing that multi-byte characters like emojis and Hindi text are encoded without surrogate-pair corruption.
Fifth, we created an interactive developer frontend that provides deep visual diagnostics into the tree topology and symbol frequency distribution.
Finally, we backed every module with 188 automated tests to verify stability under all operating conditions.
""")

# =========================================================================
# SLIDE 5 — TECHNOLOGY STACK
# =========================================================================
slide5 = prs.slides.add_slide(blank_layout)
set_slide_background(slide5)
add_header(slide5, "TECHNOLOGY STACK", "Technology Stack & Ecosystem", "Modern, enterprise-grade tooling selected for performance, type safety, and reliability", "05 / 18")

tech_cols = [
    ("Backend Core", ACCENT_EMERALD, [
        ("Java 21 LTS", "Modern language features: Java Records for immutable DTOs, switch expressions, String.codePoints() stream."),
        ("Spring Boot 3.3.5", "REST API architecture, multipart file streaming, dependency injection, and centralized exception advice."),
        ("Apache Maven", "Build lifecycle, dependency management, and automated test execution harness."),
        ("Pure Java I/O", "ByteArrayOutputStream, DataOutputStream, ByteBuffer, and java.nio.file.Files.")
    ]),
    ("Frontend Client", ACCENT_CYAN, [
        ("React 18", "Modern concurrent React architecture with hooks, reactive state, and modular component hierarchy."),
        ("TypeScript 5.6", "Strict compile-time type safety mirroring backend DTO models and response structures."),
        ("Vite 5.4", "Blazing-fast hot module reloading (HMR) and optimized ES module production builds."),
        ("Tailwind CSS 3.4", "Custom dark-mode SaaS design system with emerald/cyan glow effects and responsive layouts.")
    ]),
    ("Visual Diagnostics", ACCENT_INDIGO, [
        ("Interactive SVG Canvas", "Custom mathematical layout engine calculating node coordinates, branch angles, and pan/zoom transforms."),
        ("Recharts 2.13", "Reactive SVG frequency distribution bar charts with interactive tooltips."),
        ("Lucide React Icons", "Crisp developer-tool iconography supporting visual workflow indicators."),
        ("React Router 6", "Client-side routing across Dashboard, Compressor, Decompressor, and Visualizer views.")
    ]),
    ("Standards & QA", ACCENT_AMBER, [
        ("JUnit 5 & MockMvc", "188 automated test cases covering unit algorithms, corruption checks, and REST endpoints."),
        ("IEEE 802.3 CRC-32", "Hardware-grade cyclic redundancy check ensuring 100% byte fidelity."),
        ("Unicode 15.0 UTF-8", "Standardized multi-byte encoding covering all world languages and emojis."),
        ("Big-Endian Serialization", "Network-standard byte ordering for cross-platform binary file portability.")
    ])
]

for idx, (col_title, accent, items) in enumerate(tech_cols):
    l = Inches(0.8 + idx * 2.98)
    t = Inches(1.85)
    w = Inches(2.8)
    h = Inches(4.9)
    card = add_card(slide5, l, t, w, h, bg=CARD_BG, border=CARD_BORDER)
    tf = card.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = col_title
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = accent
    
    for item_t, item_d in items:
        p1 = tf.add_paragraph()
        p1.text = f"• {item_t}"
        p1.font.bold = True
        p1.font.size = Pt(10)
        p1.font.color.rgb = TEXT_WHITE
        
        p2 = tf.add_paragraph()
        p2.text = f"  {item_d}"
        p2.font.size = Pt(8.8)
        p2.font.color.rgb = TEXT_SUB

set_speaker_notes(slide5, """
The technology stack of Huffman Studio was chosen to combine raw backend computational speed with a modern, responsive user experience.
On the backend, we run Java 21 LTS with Spring Boot 3.3.5. We leverage modern Java features like Records for immutable Data Transfer Objects, switch expressions for tree operations, and IntStream for Unicode code points.
On the frontend, we use React 18 with TypeScript 5.6 to ensure compile-time type safety between the frontend and backend API contracts. Vite 5.4 provides rapid hot-module reloading and optimized bundling.
For visual analytics, we combine Recharts with our custom SVG canvas for rendering the binary tree.
Finally, our test suite runs 188 JUnit 5 tests, ensuring comprehensive test coverage across every algorithm component and API endpoint.
""")

# =========================================================================
# SLIDE 6 — SYSTEM ARCHITECTURE
# =========================================================================
slide6 = prs.slides.add_slide(blank_layout)
set_slide_background(slide6)
add_header(slide6, "SYSTEM ARCHITECTURE", "Full-Stack System Architecture", "Decoupled two-tier architecture adhering to Separation of Concerns and Clean Architecture", "06 / 18")

layers = [
    ("TIER 1: PRESENTATION TIER (React 18 + TypeScript SPA)", ACCENT_CYAN,
     "• Views: DashboardPage, CompressorPage, DecompressorPage, VisualizerPage, HowItWorksPage\n"
     "• State & Hooks: useHealthCheck (backend polling), useSessionStats (session metrics), ToastProvider\n"
     "• API Client Layer: apiClient.ts, compressionService, decompressionService, analysisService",
     Inches(0.8), Inches(1.85), Inches(11.733), Inches(1.1)),

    ("NETWORK BRIDGE: HTTP/1.1 REST CONTRACTS & MULTIPART STREAMS", ACCENT_INDIGO,
     "• POST /api/compress  → Accepts multipart .txt file  → Returns binary .huf stream + X-Statistics headers\n"
     "• POST /api/decompress → Accepts multipart .huf archive → Reconstructs tree & streams restored UTF-8 text\n"
     "• POST /api/analyze   → Ingests text/file  → Emits TreeNodeDto hierarchy, symbol frequencies, and codes\n"
     "• GET  /api/health    → Lightweight operational readiness heartbeat, engine version & timestamp",
     Inches(0.8), Inches(3.05), Inches(11.733), Inches(1.2)),

    ("TIER 2: REST CONTROLLERS & SERVICE ORCHESTRATION (Spring Boot)", ACCENT_EMERALD,
     "• Controllers: CompressionController, DecompressionController, AnalysisController, HealthController\n"
     "• Services: CompressionApiService, DecompressionApiService, AnalysisApiService, HealthService\n"
     "• Exception Handling: GlobalExceptionHandler (@RestControllerAdvice) with structured JSON ErrorResponse",
     Inches(0.8), Inches(4.35), Inches(11.733), Inches(1.1)),

    ("TIER 3: CORE COMPRESSION & ARCHIVE ENGINE (Pure Java 21)", ACCENT_AMBER,
     "• Algorithm: FrequencyCounter, HuffmanTreeBuilder, HuffmanCodeGenerator, HuffmanEncoder, HuffmanDecoder\n"
     "• Bitstream I/O: BitWriter (packs bits to ByteArrayOutputStream), BitReader (extracts bits from byte buffer)\n"
     "• Binary Container: HuffmanArchiveWriter (29B header + preorder tree + payload), HuffmanArchiveReader",
     Inches(0.8), Inches(5.55), Inches(11.733), Inches(1.25))
]

for title, accent, content, l, t, w, h in layers:
    card = add_card(slide6, l, t, w, h, bg=CARD_BG, border=CARD_BORDER)
    tf = card.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = accent
    
    for line in content.split("\n"):
        lp = tf.add_paragraph()
        lp.text = line
        lp.font.size = Pt(9.2)
        lp.font.color.rgb = TEXT_SUB

set_speaker_notes(slide6, """
Here we see the architectural blueprint of Huffman Studio.
We follow a strict Clean Layered Architecture with complete Separation of Concerns.
The client is a React Single Page Application that communicates with the Spring Boot server exclusively through well-defined REST contracts.
The server itself is divided into three distinct layers:
The Controller layer, which is thin and only handles HTTP routing and status mapping;
The Service layer, which orchestrates validation, DTO transformation, and session metrics;
And the Pure Java Algorithm layer, which contains zero framework dependencies.
This architectural isolation ensures that the core compression engine can be tested independently of Spring Boot or run as a standalone CLI if needed.
""")

# =========================================================================
# SLIDE 7 — HOW HUFFMAN CODING WORKS
# =========================================================================
slide7 = prs.slides.add_slide(blank_layout)
set_slide_background(slide7)
add_header(slide7, "ALGORITHM THEORY", "How Huffman Coding Works", "Optimal prefix-free coding through the greedy algorithm strategy", "07 / 18")

cards7 = [
    ("1. The Greedy Strategy", ACCENT_EMERALD, [
        ("Greedy Choice Property:", "At each step, the algorithm chooses the two available nodes with the lowest frequencies and merges them into a parent subtree."),
        ("Optimal Substructure:", "An optimal tree for an alphabet of size N contains within it the optimal tree for the reduced alphabet of size N-1 formed by merging the two rarest symbols.")
    ], Inches(0.8), Inches(1.85), Inches(5.7), Inches(2.4)),

    ("2. Mathematical Optimality", ACCENT_CYAN, [
        ("Minimizes Weighted Path Length:", "WEPL = Σ (frequency_i × depth_i). Proved mathematically by David Huffman (1952) to be optimal for symbol-by-symbol coding."),
        ("Approaching Shannon Entropy:", "Achieves average code length L bounded by: H(X) ≤ L < H(X) + 1 bits/symbol, where H(X) is the theoretical entropy limit.")
    ], Inches(6.8), Inches(1.85), Inches(5.7), Inches(2.4)),

    ("3. The Prefix-Free Property", ACCENT_INDIGO, [
        ("Instantaneous Decoding:", "No valid code is a prefix of any other code (e.g. if 'E' is '0', no other code begins with '0' alone)."),
        ("Zero Delimiter Overhead:", "The decoder traverses the bitstream continuously from left to right, identifying characters instantaneously without spaces or commas.")
    ], Inches(0.8), Inches(4.45), Inches(5.7), Inches(2.35)),

    ("4. Deterministic Min-Heap", ACCENT_AMBER, [
        ("PriorityQueue Implementation:", "Java's PriorityQueue maintains O(log K) insertion and removal for the greedy selection step."),
        ("Tie-Breaking Guarantee:", "When frequencies collide, HuffmanNode breaks ties using code-point values, guaranteeing identical tree shapes across all JVMs.")
    ], Inches(6.8), Inches(4.45), Inches(5.7), Inches(2.35))
]

for title, accent, items, l, t, w, h in cards7:
    c = add_card(slide7, l, t, w, h, bg=CARD_BG, border=CARD_BORDER)
    tf = c.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = accent
    
    for item_t, item_d in items:
        p1 = tf.add_paragraph()
        p1.text = f"• {item_t}"
        p1.font.bold = True
        p1.font.size = Pt(10)
        p1.font.color.rgb = TEXT_WHITE
        p2 = tf.add_paragraph()
        p2.text = f"  {item_d}"
        p2.font.size = Pt(9.2)
        p2.font.color.rgb = TEXT_SUB

set_speaker_notes(slide7, """
Let us examine the algorithmic theory that powers Huffman Studio.
Invented by David Huffman in 1952, this is a quintessential greedy algorithm.
At every step, the algorithm extracts the two nodes with the lowest frequencies from a min-heap and merges them into a parent node whose frequency is their sum.
By repeating this process until only one node remains, it constructs a binary tree that mathematically minimizes the Weighted External Path Length.
A crucial feature of the resulting codes is the Prefix-Free property: no character's code is a prefix of another code.
For instance, if 'E' is encoded as '0', no other code begins with '0' alone.
This enables the decoder to scan an unbroken stream of bits and immediately identify character boundaries without needing spaces, commas, or delimiters.
""")

# =========================================================================
# SLIDE 8 — HUFFMAN ALGORITHM WORKFLOW
# =========================================================================
slide8 = prs.slides.add_slide(blank_layout)
set_slide_background(slide8)
add_header(slide8, "EXECUTION PIPELINE", "Compression & Decompression Workflow", "Step-by-step transformation from raw UTF-8 text to packed binary archive and back", "08 / 18")

comp_card = add_card(slide8, Inches(0.8), Inches(1.85), Inches(5.7), Inches(4.95), bg=CARD_BG, border=EMERALD_BORDER)
ctf = comp_card.text_frame
ctf.word_wrap = True
cp = ctf.paragraphs[0]
cp.text = "COMPRESSION PIPELINE (7 STEPS)"
cp.font.size = Pt(13)
cp.font.bold = True
cp.font.color.rgb = ACCENT_EMERALD

comp_steps = [
    ("Step 1: Frequency Scan", "Scan text via String.codePoints(); count symbol occurrences into LinkedHashMap in O(N) time."),
    ("Step 2: Min-Heap Queue", "Insert all unique leaf nodes into PriorityQueue<HuffmanNode> sorted by frequency ascending."),
    ("Step 3: Pairwise Merging", "Greedily extract 2 lowest nodes, merge into parent(freq=L+R), re-insert until 1 root remains."),
    ("Step 4: Prefix Code DFS", "Traverse tree from root to leaves via DFS; append '0' for left, '1' for right. Map each code point."),
    ("Step 5: Bitstream Encoding", "Replace each character in input with its binary prefix code into a bit-sequence representation."),
    ("Step 6: True Bit Packing", "BitWriter packs bits into bytes (8 bits per byte) with terminal zero-padding in O(N) time."),
    ("Step 7: Archive Assembly", "Serialize preorder tree + CRC-32 + 29-byte header → Emit final downloadable .huf archive.")
]
for title, desc in comp_steps:
    p1 = ctf.add_paragraph()
    p1.text = title
    p1.font.bold = True
    p1.font.size = Pt(9.8)
    p1.font.color.rgb = ACCENT_CYAN
    p2 = ctf.add_paragraph()
    p2.text = f"  {desc}"
    p2.font.size = Pt(8.8)
    p2.font.color.rgb = TEXT_SUB

decomp_card = add_card(slide8, Inches(6.8), Inches(1.85), Inches(5.7), Inches(4.95), bg=CARD_BG, border=CYAN_BORDER)
dtf = decomp_card.text_frame
dtf.word_wrap = True
dp = dtf.paragraphs[0]
dp.text = "DECOMPRESSION PIPELINE (5 STEPS)"
dp.font.size = Pt(13)
dp.font.bold = True
dp.font.color.rgb = ACCENT_CYAN

decomp_steps = [
    ("Step 1: Validate Header", "Read 29-byte header; verify 'HUFN' magic, version 1, code-point count, and CRC-32 checksum."),
    ("Step 2: Tree Deserialization", "Reconstruct exact tree topology from preorder serialized bytes (0x01=leaf, 0x00=internal)."),
    ("Step 3: Bitstream Unpacking", "BitReader streams bits from packed payload byte buffer, ignoring terminal zero-padding bits."),
    ("Step 4: Tree Traversal Decode", "Walk from root: bit '0' moves left, bit '1' moves right. Upon reaching leaf, output code point."),
    ("Step 5: CRC-32 Integrity Verification", "Compute CRC-32 on restored UTF-8 bytes; match against header. Emit 100% verified text.")
]
for title, desc in decomp_steps:
    p1 = dtf.add_paragraph()
    p1.text = title
    p1.font.bold = True
    p1.font.size = Pt(10.5)
    p1.font.color.rgb = ACCENT_EMERALD
    p2 = dtf.add_paragraph()
    p2.text = f"  {desc}"
    p2.font.size = Pt(9.2)
    p2.font.color.rgb = TEXT_SUB

set_speaker_notes(slide8, """
This slide illustrates the full execution pipeline.
On the left is the compression flow: we start with raw text, scan Unicode code points, build a frequency table, populate our min-heap, merge nodes into a binary tree, generate prefix codes via Depth-First Search, pack the bits into bytes using BitWriter, and append our 29-byte header.
On the right is the decompression flow: the decompressor reads the header, validates the 'HUFN' magic bytes, reconstructs the tree directly from its preorder serialized bytes, and walks the tree bit-by-bit using BitReader.
Finally, it computes the CRC-32 checksum of the restored text. If the computed checksum matches the header, the file is guaranteed to be 100% byte-identical to the original.
""")

# =========================================================================
# SLIDE 9 — BINARY ARCHIVE FORMAT (.huf)
# =========================================================================
slide9 = prs.slides.add_slide(blank_layout)
set_slide_background(slide9)
add_header(slide9, "BINARY SPECIFICATION", "The .huf Binary Container Specification", "Big-endian, self-contained binary archive layout engineered from scratch", "09 / 18")

c9_left = add_card(slide9, Inches(0.8), Inches(1.85), Inches(6.8), Inches(4.95))
t9l = c9_left.text_frame
t9l.word_wrap = True
p = t9l.paragraphs[0]
p.text = "FIXED 29-BYTE CONTAINER HEADER"
p.font.size = Pt(12.5)
p.font.bold = True
p.font.color.rgb = ACCENT_EMERALD

header_fields = [
    ("Bytes 0–3 (4B)", "Magic Signature", "ASCII 'HUFN' (0x48 0x55 0x46 0x4E). Identifies format."),
    ("Byte 4 (1B)", "Format Version", "Current version 0x01. Enforces backwards compatibility."),
    ("Bytes 5–12 (8B)", "Code-Point Count", "Big-endian long. Total original Unicode code points."),
    ("Bytes 13–20 (8B)", "Payload Bit Count", "Big-endian long. Meaningful data bits (skips padding)."),
    ("Bytes 21–24 (4B)", "Tree Node Count", "Big-endian int. Total nodes in serialized tree section."),
    ("Bytes 25–28 (4B)", "CRC-32 Checksum", "Unsigned 32-bit CRC of original text's UTF-8 bytes.")
]
for offset, name, desc in header_fields:
    p1 = t9l.add_paragraph()
    p1.text = f"{offset} — {name}"
    p1.font.bold = True
    p1.font.size = Pt(9.8)
    p1.font.color.rgb = ACCENT_CYAN
    p2 = t9l.add_paragraph()
    p2.text = f"  {desc}"
    p2.font.size = Pt(8.8)
    p2.font.color.rgb = TEXT_SUB

c9_right = add_card(slide9, Inches(7.8), Inches(1.85), Inches(4.733), Inches(4.95))
t9r = c9_right.text_frame
t9r.word_wrap = True
p = t9r.paragraphs[0]
p.text = "VARIABLE-LENGTH SECTIONS"
p.font.size = Pt(12.5)
p.font.bold = True
p.font.color.rgb = ACCENT_CYAN

sec_items = [
    ("Preorder Tree Section (Offset 29+)", [
        "Traversed in preorder DFS: Root → Left → Right.",
        "Leaf Node: 0x01 byte + 4-byte big-endian Unicode code point (5 bytes total).",
        "Internal Node: 0x00 marker byte (1 byte total).",
        "Reconstructs full tree without storing frequency counts!"
    ]),
    ("Packed Payload Section", [
        "Packed bits written high-order bit first.",
        "Terminal byte padded with 0 to 7 zero-bits.",
        "Payload Bit Count tells reader exactly where data ends."
    ]),
    ("Understanding Container Overhead", [
        "Fixed Header (29B) + Tree overhead (~5B/symbol).",
        "Files < 200B grow slightly due to container overhead.",
        "Files > 1 KB achieve 30% to 75% net space savings."
    ])
]
for title, bullets in sec_items:
    p1 = t9r.add_paragraph()
    p1.text = title
    p1.font.bold = True
    p1.font.size = Pt(10)
    p1.font.color.rgb = ACCENT_AMBER
    for b in bullets:
        bp = t9r.add_paragraph()
        bp.text = f"• {b}"
        bp.font.size = Pt(8.6)
        bp.font.color.rgb = TEXT_SUB

set_speaker_notes(slide9, """
A key technical innovation in Huffman Studio is our custom .huf binary container format.
The file begins with a strict 29-byte fixed header in big-endian network byte order.
It opens with the 4-byte ASCII magic signature 'HUFN', followed by the format version 1.
It stores the total original code-point count, the exact count of meaningful encoded bits to discard terminal padding, the serialized tree node count, and the 32-bit CRC checksum.
Immediately following the header is the serialized tree topology stored in preorder format: each leaf is marked with a 0x01 byte followed by its 4-byte code point, and internal nodes are marked with 0x00.
An important engineering reality to highlight: for very small files under 200 bytes, this 29-byte header and tree metadata create container overhead.
But as file size grows past 1 kilobyte, the compression savings rapidly surpass the container overhead, saving up to 75% space.
""")

# =========================================================================
# SLIDE 10 — APPLICATION DASHBOARD (SCREENSHOT)
# =========================================================================
slide10 = prs.slides.add_slide(blank_layout)
set_slide_background(slide10)
add_header(slide10, "LIVE APPLICATION UI", "Application Dashboard & System Status", "Operational command center with real-time backend health monitoring and session metrics", "10 / 18")

add_screenshot(slide10, "01_dashboard.png", Inches(0.8), Inches(1.85), Inches(8.0), Inches(4.56), title="Huffman Studio Dashboard", caption="Running live on localhost:5173 with Java 21 backend")

callout10 = add_card(slide10, Inches(9.0), Inches(1.85), Inches(3.533), Inches(4.6), bg=CARD_BG, border=CARD_BORDER)
tf10 = callout10.text_frame
tf10.word_wrap = True
p = tf10.paragraphs[0]
p.text = "DASHBOARD CAPABILITIES"
p.font.size = Pt(12)
p.font.bold = True
p.font.color.rgb = ACCENT_EMERALD

d_features = [
    ("Engine Health Monitor", "Real-time heartbeat polling of /api/health confirming Java 21 engine status (UP) and version 1.0.0."),
    ("Direct Workflow Access", "One-click access to File Compressor, Archive Decompressor, and Interactive Tree Visualizer."),
    ("Session Analytics", "Live session metrics tracking total processed files, cumulative bytes saved, and compression ratios."),
    ("SaaS Dark Theme", "Tailwind CSS design system with emerald glow accents and responsive layout.")
]
for title, desc in d_features:
    p1 = tf10.add_paragraph()
    p1.text = f"• {title}"
    p1.font.bold = True
    p1.font.size = Pt(10)
    p1.font.color.rgb = ACCENT_CYAN
    p2 = tf10.add_paragraph()
    p2.text = f"  {desc}"
    p2.font.size = Pt(8.8)
    p2.font.color.rgb = TEXT_SUB

set_speaker_notes(slide10, """
This is a real screenshot of the live Huffman Studio application running in our local environment.
As you can see, the user interface adopts a modern dark developer-tool aesthetic.
At the top, dynamic badges confirm that our Java 21 Spring Boot engine is online and reporting health status 'UP'.
The dashboard gives users immediate access to the three core operational workflows: compressing text files, decompressing archives, and exploring the tree visualizer.
In the session statistics section, the application tracks cumulative operational metrics across the user's active session, providing clear transparency into compression ratios and total bytes saved.
""")

# =========================================================================
# SLIDE 11 — TEXT & FILE COMPRESSION (DUAL SCREENSHOTS: BEFORE / AFTER)
# =========================================================================
slide11 = prs.slides.add_slide(blank_layout)
set_slide_background(slide11)
add_header(slide11, "CORE WORKFLOW", "Text & File Compression Engine", "Drag-and-drop file ingestion, stage progression, and downloadable archive generation", "11 / 18")

add_screenshot(slide11, "05_compressor_input.png", Inches(0.8), Inches(1.85), Inches(4.3), Inches(2.45), title="Step 1: Input Selection", caption="Text file staged for compression")
add_screenshot(slide11, "06_compression_result.png", Inches(5.3), Inches(1.85), Inches(4.3), Inches(2.45), title="Step 2: Archive Generated", caption="Authentic 32.3% physical savings")

bot_card11 = add_card(slide11, Inches(0.8), Inches(4.65), Inches(8.8), Inches(2.15), bg=CARD_BG, border=EMERALD_BORDER)
btf11 = bot_card11.text_frame
btf11.word_wrap = True
bp = btf11.paragraphs[0]
bp.text = "REAL COMPRESSION METRICS & SAVINGS VERIFICATION"
bp.font.size = Pt(11)
bp.font.bold = True
bp.font.color.rgb = ACCENT_EMERALD

comp_details = [
    ("Original Size:", "10,176 bytes (~10.18 KB UTF-8 plain text)"),
    ("Archive Size:", "6,890 bytes (.huf self-contained binary container)"),
    ("Compression Ratio:", "1.48x reduction factor | Space Saved: 32.3% net savings"),
    ("Payload Bits:", "54,584 meaningful bits packed into 6,823 bytes (with zero-padding elimination)")
]
for lbl, val in comp_details:
    p = btf11.add_paragraph()
    p.text = f"• {lbl} {val}"
    p.font.size = Pt(9.2)
    p.font.color.rgb = TEXT_WHITE

r_card11 = add_card(slide11, Inches(9.8), Inches(1.85), Inches(2.733), Inches(4.95), bg=CARD_BG, border=CARD_BORDER)
rtf11 = r_card11.text_frame
rtf11.word_wrap = True
rp = rtf11.paragraphs[0]
rp.text = "WORKFLOW DETAILS"
rp.font.size = Pt(11)
rp.font.bold = True
rp.font.color.rgb = ACCENT_CYAN

w_details = [
    ("50 MB Threshold:", "Supports plain text up to 50 MB with client-side file-type validation."),
    ("4-Stage Feedback:", "Live visual progress: UTF-8 check → Frequency scan → Min-heap build → BitWriter packing."),
    ("Instant Download:", "REST API returns Content-Disposition header triggering immediate .huf file save.")
]
for lbl, val in w_details:
    p1 = rtf11.add_paragraph()
    p1.text = f"• {lbl}"
    p1.font.bold = True
    p1.font.size = Pt(9.5)
    p1.font.color.rgb = ACCENT_EMERALD
    p2 = rtf11.add_paragraph()
    p2.text = f"  {val}"
    p2.font.size = Pt(8.5)
    p2.font.color.rgb = TEXT_SUB

set_speaker_notes(slide11, """
Here we see the Compressor module in action, showing both the input stage and the completed result.
On the top-left screenshot, the user has staged a 10.18 kilobyte document.
On the top-right screenshot is the actual result panel after executing the compression.
Notice the exact metrics: the original text of 10,176 bytes was compressed down to a 6,890-byte .huf archive.
This represents an authentic 32.3% reduction in physical storage, including the 29-byte fixed header and all serialized tree metadata.
The backend automatically dispatches the binary stream with appropriate Content-Disposition headers, triggering an instant download of the .huf archive.
""")

# =========================================================================
# SLIDE 12 — DECOMPRESSION & INTEGRITY (DUAL SCREENSHOTS: BEFORE / AFTER)
# =========================================================================
slide12 = prs.slides.add_slide(blank_layout)
set_slide_background(slide12)
add_header(slide12, "CORE WORKFLOW", "Archive Decompression & CRC-32 Integrity", "Reconstructing tree topologies from binary bitstreams with mathematical integrity checks", "12 / 18")

add_screenshot(slide12, "07_decompressor_input.png", Inches(0.8), Inches(1.85), Inches(4.3), Inches(2.45), title="Step 1: Select Archive", caption=".huf binary container uploaded")
add_screenshot(slide12, "08_decompression_result.png", Inches(5.3), Inches(1.85), Inches(4.3), Inches(2.45), title="Step 2: Restored Content", caption="CRC-32 Verified badge & text preview")

bot_card12 = add_card(slide12, Inches(0.8), Inches(4.65), Inches(8.8), Inches(2.15), bg=CARD_BG, border=CYAN_BORDER)
btf12 = bot_card12.text_frame
btf12.word_wrap = True
bp = btf12.paragraphs[0]
bp.text = "INTEGRITY & RECONSTRUCTION SPECIFICATIONS"
bp.font.size = Pt(11)
bp.font.bold = True
bp.font.color.rgb = ACCENT_CYAN

decomp_details = [
    ("Header Authentication:", "Verifies 'HUFN' magic signature (0x48 0x55 0x46 0x4E) and format version 0x01."),
    ("Preorder Deserialization:", "Rebuilds tree topology from raw bytes (0x01=leaf with 4B code point, 0x00=internal)."),
    ("Bit-by-Bit Decoding:", "BitReader reads bits, walking from root to leaf until recorded code-point count is satisfied."),
    ("CRC-32 Verification:", "Restored text's CRC-32 matches header checksum exactly — 100% byte-for-byte lossless fidelity.")
]
for lbl, val in decomp_details:
    p = btf12.add_paragraph()
    p.text = f"• {lbl} {val}"
    p.font.size = Pt(9.2)
    p.font.color.rgb = TEXT_WHITE

r_card12 = add_card(slide12, Inches(9.8), Inches(1.85), Inches(2.733), Inches(4.95), bg=CARD_BG, border=CARD_BORDER)
rtf12 = r_card12.text_frame
rtf12.word_wrap = True
rp = rtf12.paragraphs[0]
rp.text = "USER CAPABILITIES"
rp.font.size = Pt(11)
rp.font.bold = True
rp.font.color.rgb = ACCENT_EMERALD

u_details = [
    ("Integrity Badge:", "Displays green 'CRC-32 Verified' badge confirming zero data alteration."),
    ("Live Text Preview:", "Scrollable preview allows immediate review of recovered text."),
    ("One-Click Copy:", "Copy full restored text to clipboard with instant toast notification."),
    ("Export Options:", "Download recovered plain text file with sanitized original filename.")
]
for lbl, val in u_details:
    p1 = rtf12.add_paragraph()
    p1.text = f"• {lbl}"
    p1.font.bold = True
    p1.font.size = Pt(9.5)
    p1.font.color.rgb = ACCENT_CYAN
    p2 = rtf12.add_paragraph()
    p2.text = f"  {val}"
    p2.font.size = Pt(8.5)
    p2.font.color.rgb = TEXT_SUB

set_speaker_notes(slide12, """
Decompression is the true test of a lossless compression system.
On this slide, we demonstrate the Decompressor module through both stages: uploading the .huf archive and reviewing the restored content.
The backend reads the 29-byte header, confirms the 'HUFN' magic signature, and reconstructs the Huffman tree entirely from the preorder serialized byte section.
It then traverses the tree using BitReader to decode each symbol until the exact recorded code-point count is reached.
Once decoded, the system computes the CRC-32 checksum of the restored text and compares it against the header checksum.
As highlighted by the green 'CRC-32 Verified' badge, the restored text matches the original byte-for-byte, proving 100% lossless fidelity.
""")

# =========================================================================
# SLIDE 13 — HUFFMAN TREE VISUALIZER (SCREENSHOT)
# =========================================================================
slide13 = prs.slides.add_slide(blank_layout)
set_slide_background(slide13)
add_header(slide13, "VISUAL DIAGNOSTICS", "Interactive Huffman Tree Visualizer", "Real-time SVG rendering of min-heap tree topologies, branch paths, and symbol allocations", "13 / 18")

add_screenshot(slide13, "03_tree_visualizer.png", Inches(0.8), Inches(1.85), Inches(8.3), Inches(4.55), title="Interactive SVG Huffman Tree", caption="Hierarchical tree with branch bits (0/1) and leaf symbols")

c13 = add_card(slide13, Inches(9.3), Inches(1.85), Inches(3.233), Inches(4.6), bg=CARD_BG, border=CARD_BORDER)
tf13 = c13.text_frame
tf13.word_wrap = True
p = tf13.paragraphs[0]
p.text = "VISUALIZER FEATURES"
p.font.size = Pt(12)
p.font.bold = True
p.font.color.rgb = ACCENT_EMERALD

vis_features = [
    ("Hierarchical Nodes", "Leaf nodes show characters and counts; internal nodes show combined subtree weights."),
    ("Branch Bit Labels", "Left edges marked with '0', right edges with '1' for direct code path tracing."),
    ("Pan & Zoom Engine", "Interactive canvas dragging, zoom scaling (0.3x–1.2x), and automated centering."),
    ("Preset Datasets", "Quick-load presets for Pangrams, Hindi Unicode, Emojis, and Source Code.")
]
for title, desc in vis_features:
    p1 = tf13.add_paragraph()
    p1.text = f"• {title}"
    p1.font.bold = True
    p1.font.size = Pt(10)
    p1.font.color.rgb = ACCENT_CYAN
    p2 = tf13.add_paragraph()
    p2.text = f"  {desc}"
    p2.font.size = Pt(8.6)
    p2.font.color.rgb = TEXT_SUB

set_speaker_notes(slide13, """
One of the standout features of Huffman Studio is our interactive Huffman Tree Visualizer, captured live on this slide.
When the user inputs text, the Java backend analyzes the code points, builds the tree, and serializes the complete node hierarchy into a TreeNodeDto structure.
The frontend takes this hierarchy, computes mathematical coordinates using a recursive tree layout algorithm, and renders an interactive SVG canvas.
Evaluators can directly observe the prefix-free property: leaf nodes have no children, and following the branch labels '0' and '1' from the root directly yields each character's canonical Huffman code.
The canvas supports smooth dragging, zooming, and automated centering.
""")

# =========================================================================
# SLIDE 14 — HOW IT WORKS & CHARACTER INSPECTOR (DUAL SCREENSHOTS)
# =========================================================================
slide14 = prs.slides.add_slide(blank_layout)
set_slide_background(slide14)
add_header(slide14, "ANALYTICS & EDUCATION", "How It Works & Character Inspector", "Educational walkthroughs, symbol entropy analytics, and code-length distributions", "14 / 18")

add_screenshot(slide14, "02_how_it_works.png", Inches(0.8), Inches(1.85), Inches(4.3), Inches(2.45), title="Educational Walkthrough", caption="Interactive algorithm steps & source code")
add_screenshot(slide14, "04_character_inspector.png", Inches(5.3), Inches(1.85), Inches(4.3), Inches(2.45), title="Character Inspector & Table", caption="Prefix codes, bit lengths & Recharts distribution")

bot_card14 = add_card(slide14, Inches(0.8), Inches(4.65), Inches(8.8), Inches(2.15), bg=CARD_BG, border=EMERALD_BORDER)
btf14 = bot_card14.text_frame
btf14.word_wrap = True
bp = btf14.paragraphs[0]
bp.text = "EDUCATIONAL & QUANTITATIVE ANALYTICS"
bp.font.size = Pt(11)
bp.font.bold = True
bp.font.color.rgb = ACCENT_EMERALD

edu_details = [
    ("Interactive Curriculum:", "How It Works page breaks down all 7 algorithm steps with production Java snippets."),
    ("Searchable Code Table:", "Sortable table showing character, hex code point, frequency, Huffman code, and bit length."),
    ("Recharts Bar Chart:", "Displays top symbol frequencies and occurrence percentages dynamically."),
    ("Shannon Entropy Metrics:", "Compares theoretical entropy limit against achieved average bit length per symbol.")
]
for lbl, val in edu_details:
    p = btf14.add_paragraph()
    p.text = f"• {lbl} {val}"
    p.font.size = Pt(9.2)
    p.font.color.rgb = TEXT_WHITE

r_card14 = add_card(slide14, Inches(9.8), Inches(1.85), Inches(2.733), Inches(4.95), bg=CARD_BG, border=CARD_BORDER)
rtf14 = r_card14.text_frame
rtf14.word_wrap = True
rp = rtf14.paragraphs[0]
rp.text = "INSPECTION TOOLS"
rp.font.size = Pt(11)
rp.font.bold = True
rp.font.color.rgb = ACCENT_CYAN

insp_details = [
    ("Symbol Focus:", "Click any symbol to highlight its node in the binary tree."),
    ("Code Tracing:", "Verify that frequent symbols get 2–4 bits while rare symbols get 8–12 bits."),
    ("Entropy Diagnostics:", "Evaluates how closely the empirical code distribution matches Shannon's limit."),
    ("Export Table:", "One-click copy of generated code tables for academic review.")
]
for lbl, val in insp_details:
    p1 = rtf14.add_paragraph()
    p1.text = f"• {lbl}"
    p1.font.bold = True
    p1.font.size = Pt(9.5)
    p1.font.color.rgb = ACCENT_EMERALD
    p2 = rtf14.add_paragraph()
    p2.text = f"  {val}"
    p2.font.size = Pt(8.5)
    p2.font.color.rgb = TEXT_SUB

set_speaker_notes(slide14, """
Slide 14 highlights our educational walkthrough and quantitative symbol inspection tools.
On the top-left is the How It Works page, which teaches evaluators and students the seven discrete phases of the algorithm, complete with Java source code snippets from FrequencyCounter and HuffmanTreeBuilder.
On the top-right is our quantitative analytics panel.
The searchable code table details every character in the alphabet, its Unicode code point in hexadecimal, its raw frequency, its assigned binary code, and its bit length.
Below the table, a reactive bar chart visualizes the symbol distribution.
Clicking any character in the table or canvas activates the Character Inspector, allowing examiners to inspect individual symbol contributions to the overall compressed stream.
""")

# =========================================================================
# SLIDE 15 — TESTING & VERIFICATION STRATEGY
# =========================================================================
slide15 = prs.slides.add_slide(blank_layout)
set_slide_background(slide15)
add_header(slide15, "QUALITY ASSURANCE", "Testing & Verification Strategy", "188 automated JUnit 5 tests confirming mathematical precision, security, and edge-case resilience", "15 / 18")

test_cards = [
    ("Algorithmic Core Tests (4 Suites)", ACCENT_EMERALD, [
        "FrequencyCounterTest: Verifies Unicode code-point extraction, whitespace, multi-byte glyphs.",
        "HuffmanTreeBuilderTest: Min-heap sorting, tie-breaking determinism, single-node trees.",
        "HuffmanCodeGeneratorTest: Validates prefix-free property across all depths via DFS.",
        "BitWriterReaderTest: Bit-level byte packing, byte boundary crossing, padding bit alignment."
    ], Inches(0.8), Inches(1.85), Inches(5.7), Inches(2.35)),

    ("Round-Trip & File Operations (4 Suites)", ACCENT_CYAN, [
        "HuffmanArchiveRoundTripTest: In-memory round-trips across 12 parameterized string patterns.",
        "Edge Cases Tested: Empty string, single repeated char ('zzzzz'), uniform and skewed distributions.",
        "Large Text Round Trips: 5,000+ character documents, repeated paragraphs, and source files.",
        "Multilingual Tests: Hindi (Devanagari), Chinese, Japanese, Arabic, and emoji code points."
    ], Inches(6.8), Inches(1.85), Inches(5.7), Inches(2.35)),

    ("Corruption & Tamper Defense (2 Suites)", ACCENT_ROSE, [
        "HuffmanArchiveCorruptionTest: Deliberately corrupted archives tested against reader.",
        "Header Corruption: Invalid magic signature (not 'HUFN'), unsupported version byte.",
        "Integrity Rejection: Single-bit flipped payload triggers CorruptedArchiveException via CRC-32.",
        "Tree Validation: Truncated tree bytes, duplicate leaves, invalid code-point ranges rejected."
    ], Inches(0.8), Inches(4.45), Inches(5.7), Inches(2.35)),

    ("REST API Integration Tests (4 Suites)", ACCENT_AMBER, [
        "Spring Boot MockMvc: Full HTTP lifecycle testing without external network dependencies.",
        "CompressionControllerTest: Validates 200 OK, .huf download, X-Statistics headers, 400 Bad Request.",
        "DecompressionControllerTest: Multi-part .huf upload, content restoration, error mapping.",
        "AnalysisControllerTest: JSON and multipart analysis requests emitting valid TreeNodeDto."
    ], Inches(6.8), Inches(4.45), Inches(5.7), Inches(2.35))
]

for title, accent, bullets, l, t, w, h in test_cards:
    c = add_card(slide15, l, t, w, h, bg=CARD_BG, border=CARD_BORDER)
    tf = c.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = accent
    
    for b in bullets:
        bp = tf.add_paragraph()
        bp.text = f"• {b}"
        bp.font.size = Pt(8.8)
        bp.font.color.rgb = TEXT_SUB

set_speaker_notes(slide15, """
Quality assurance was treated as a first-class engineering requirement throughout development.
Huffman Studio is backed by 188 automated JUnit 5 tests with a 100% pass rate.
Our test strategy spans four distinct tiers:
Algorithmic unit tests that verify mathematical correctness;
Round-trip parametric tests that test varied input lengths and skewed distributions;
Corruption resistance tests that deliberately alter archive bytes to verify that our system correctly detects and rejects tampered files;
And Spring MockMvc integration tests that validate HTTP status codes, filename sanitization, and REST API error envelopes.
""")

# =========================================================================
# SLIDE 16 — TECHNICAL CHALLENGES & DEFENSIVE SOLUTIONS
# =========================================================================
slide16 = prs.slides.add_slide(blank_layout)
set_slide_background(slide16)
add_header(slide16, "ENGINEERING DEFENSE", "Key Technical Challenges & Solutions", "Overcoming subtle algorithmic, serialization, and encoding obstacles during development", "16 / 18")

challenges = [
    ("Challenge 1: Unicode Code Points vs. Java char", ACCENT_EMERALD,
     "Problem: Java's native 16-bit char type splits supplementary Unicode characters (emojis, CJK, Indic glyphs) into surrogate pairs, corrupting frequency tables and tree structures.\n"
     "Solution: Migrated the entire backend engine to 32-bit integer code points using String.codePoints(). Serialized leaves store full 4-byte code points."),

    ("Challenge 2: Non-Deterministic Min-Heap Ordering", ACCENT_CYAN,
     "Problem: When multiple symbols share identical frequencies, PriorityQueue ordering varied across JVM implementations, producing divergent tree shapes for the same input.\n"
     "Solution: Engineered secondary deterministic tie-breaking in HuffmanNode.compareTo() using code-point integers for leaves and composite indices for internal branches."),

    ("Challenge 3: Bit Packing & Terminal Padding Bits", ACCENT_INDIGO,
     "Problem: Variable-length bitstreams rarely align to 8-bit byte boundaries. Zero-padding bits in the final byte could decode into phantom characters at EOF.\n"
     "Solution: Stored meaningfulEncodedBitCount and originalCodePointCount in the 29-byte fixed header. BitReader terminates decoding precisely when the count is satisfied."),

    ("Challenge 4: Disk Safety & Atomic File Operations", ACCENT_AMBER,
     "Problem: Server crashes or concurrent write failures during archive creation could leave corrupt, half-written files on disk.\n"
     "Solution: Implemented atomic temporary file creation via Files.createTempFile(), followed by atomic rename using Files.move(..., ATOMIC_MOVE) with cleanup in catch blocks.")
]

for idx, (title, accent, body) in enumerate(challenges):
    col = idx % 2
    row = idx // 2
    l = Inches(0.8 + col * 5.95)
    t = Inches(1.85 + row * 2.5)
    w = Inches(5.75)
    h = Inches(2.35)
    
    card = add_card(slide16, l, t, w, h, bg=CARD_BG, border=CARD_BORDER)
    tf = card.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = accent
    
    for line in body.split("\n"):
        lp = tf.add_paragraph()
        lp.text = line
        lp.font.size = Pt(9.2)
        lp.font.color.rgb = TEXT_SUB

set_speaker_notes(slide16, """
During the development of Huffman Studio, we encountered and solved four major engineering challenges.
First, Java's native 'char' type is 16-bit and cannot represent supplementary Unicode characters like emojis without splitting them into surrogate pairs. We solved this by rebuilding our frequency counters and tree nodes around 32-bit integer code points.
Second, when two characters had identical frequencies, Java's PriorityQueue produced unpredictable tree topologies across different JVMs. We resolved this by implementing deterministic tie-breakers in HuffmanNode.compareTo().
Third, because variable-length bitstreams rarely divide evenly by 8, the last byte contains zero-padding. To prevent the decompressor from reading those padding bits as extra characters, our header records the exact bit count and code-point count.
Finally, we ensured disk safety through atomic file moves, preventing partially written archives from corrupting the filesystem.
""")

# =========================================================================
# SLIDE 17 — FUTURE ENHANCEMENTS
# =========================================================================
slide17 = prs.slides.add_slide(blank_layout)
set_slide_background(slide17)
add_header(slide17, "PROJECT ROADMAP", "Future Enhancements & Roadmap", "Strategic extensions proposed for next-generation archive and compression capabilities", "17 / 18")

future_cards = [
    ("1. Multi-Algorithm Benchmark Suite", ACCENT_EMERALD, [
        "Extend the backend comparison suite to benchmark Huffman coding against LZW, Deflate (GZIP), and Brotli.",
        "Provide side-by-side comparative metrics: compression ratio, execution time, and memory footprint."
    ]),
    ("2. Adaptive / Dynamic Huffman Coding", ACCENT_CYAN, [
        "Implement the Faller-Gallager-Knuth (FGK) or Vitter dynamic Huffman tree update algorithm.",
        "Enables one-pass real-time streaming compression without requiring an initial full-file frequency scan."
    ]),
    ("3. Multi-File Directory Archiving", ACCENT_INDIGO, [
        "Introduce TAR-like file container bundling into the .huf format.",
        "Enables archiving of entire directories, preserving folder hierarchies and relative file paths."
    ]),
    ("4. WebAssembly (Wasm) Client Engine", ACCENT_AMBER, [
        "Compile a lightweight compression engine to WebAssembly.",
        "Allows instant client-side offline compression directly within the browser without uploading to a server."
    ]),
    ("5. Cloud Storage & S3 Connectors", ACCENT_EMERALD, [
        "Integrate native cloud connectors for AWS S3, Google Cloud Storage, and Azure Blob Storage.",
        "Allows direct batch compression and archive storage for enterprise cloud workloads."
    ]),
    ("6. Compression History & User Accounts", ACCENT_CYAN, [
        "Introduce database persistence (PostgreSQL / SQLite) for persistent user compression histories.",
        "Store historical savings analytics and generated archive download tokens."
    ])
]

for idx, (title, accent, bullets) in enumerate(future_cards):
    col = idx % 2
    row = idx // 2
    l = Inches(0.8 + col * 5.95)
    t = Inches(1.85 + row * 1.65)
    w = Inches(5.75)
    h = Inches(1.5)
    
    card = add_card(slide17, l, t, w, h, bg=CARD_BG, border=CARD_BORDER)
    tf = card.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = accent
    
    for b in bullets:
        bp = tf.add_paragraph()
        bp.text = f"• {b}"
        bp.font.size = Pt(9.2)
        bp.font.color.rgb = TEXT_SUB

set_speaker_notes(slide17, """
Looking ahead, there are several exciting directions for expanding Huffman Studio.
First, we plan to implement a multi-algorithm benchmark module comparing Huffman against LZW, Deflate, and Brotli.
Second, we envision implementing Adaptive or Dynamic Huffman coding, such as the Vitter algorithm, which updates the tree dynamically on the fly, allowing real-time network stream compression without requiring an initial frequency scan.
Third, we could introduce multi-file directory archiving similar to TAR.
Fourth, by compiling a client-side engine to WebAssembly, we could enable fully offline, client-side compression right inside the browser.
Finally, cloud storage integration with AWS S3 or Google Drive would make the platform ready for enterprise deployments.
""")

# =========================================================================
# SLIDE 18 — CONCLUSION & Q&A
# =========================================================================
slide18 = prs.slides.add_slide(blank_layout)
set_slide_background(slide18)

c18_bg = slide18.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.8), Inches(11.733), Inches(5.9))
c18_bg.fill.solid()
c18_bg.fill.fore_color.rgb = RGBColor(16, 22, 38)
c18_bg.line.color.rgb = RGBColor(30, 45, 75)
c18_bg.line.width = Pt(1.5)

c18_pill = slide18.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(5.1), Inches(1.2), Inches(3.1), Inches(0.35))
c18_pill.fill.solid()
c18_pill.fill.fore_color.rgb = ACCENT_EMERALD
c18_pill.line.color.rgb = ACCENT_EMERALD
p = c18_pill.text_frame.paragraphs[0]
p.text = "PROJECT SUMMARY & DEFENSE"
p.font.name = "Arial"
p.font.size = Pt(10)
p.font.bold = True
p.font.color.rgb = TEXT_DARK
p.alignment = PP_ALIGN.CENTER

c18_tbox = slide18.shapes.add_textbox(Inches(1.2), Inches(1.7), Inches(10.8), Inches(0.8))
tp = c18_tbox.text_frame.paragraphs[0]
tp.text = "Conclusion & Technical Defense"
tp.font.name = "Arial"
tp.font.size = Pt(28)
tp.font.bold = True
tp.font.color.rgb = TEXT_WHITE
tp.alignment = PP_ALIGN.CENTER

col18_1 = add_card(slide18, Inches(1.3), Inches(2.6), Inches(5.1), Inches(2.5), bg=CARD_BG, border=EMERALD_BORDER)
tf18_1 = col18_1.text_frame
tf18_1.word_wrap = True
p = tf18_1.paragraphs[0]
p.text = "WHAT HUFFMAN STUDIO ACHIEVED"
p.font.size = Pt(11.5)
p.font.bold = True
p.font.color.rgb = ACCENT_EMERALD

achievements = [
    "Production-grade, full-stack text compression platform.",
    "Authentic bit-level byte packing via BitWriter and BitReader.",
    "Proprietary, portable .huf container with 29-byte fixed header.",
    "100% lossless restoration verified via IEEE 802.3 CRC-32.",
    "Complete Unicode 15.0 multi-byte support & 188 JUnit tests.",
    "Interactive SVG tree visualizer with pan, zoom & inspector."
]
for a in achievements:
    ap = tf18_1.add_paragraph()
    ap.text = f"• {a}"
    ap.font.size = Pt(9.2)
    ap.font.color.rgb = TEXT_SUB

col18_2 = add_card(slide18, Inches(6.8), Inches(2.6), Inches(5.2), Inches(2.5), bg=CARD_BG, border=CYAN_BORDER)
tf18_2 = col18_2.text_frame
tf18_2.word_wrap = True
p = tf18_2.paragraphs[0]
p.text = "ACADEMIC & PRACTICAL LEARNINGS"
p.font.size = Pt(11.5)
p.font.bold = True
p.font.color.rgb = ACCENT_CYAN

learnings = [
    "Mastered greedy algorithm design & min-heap priority queues.",
    "Deepened understanding of binary file serialization & I/O.",
    "Eliminated padding ambiguity with header metadata counts.",
    "Engineered clean REST contracts connecting Java and React.",
    "Demonstrated defensive programming against bit corruption."
]
for l in learnings:
    lp = tf18_2.add_paragraph()
    lp.text = f"• {l}"
    lp.font.size = Pt(9.2)
    lp.font.color.rgb = TEXT_SUB

thx_box = slide18.shapes.add_textbox(Inches(1.2), Inches(5.3), Inches(10.8), Inches(1.1))
ttf = thx_box.text_frame
ttf.word_wrap = True
tp1 = ttf.paragraphs[0]
tp1.text = "THANK YOU!"
tp1.font.name = "Arial Black"
tp1.font.size = Pt(24)
tp1.font.bold = True
tp1.font.color.rgb = ACCENT_EMERALD
tp1.alignment = PP_ALIGN.CENTER

tp2 = ttf.add_paragraph()
tp2.text = "Questions & Technical Defense Welcome  |  GitHub: https://github.com/heemanshu-021/Huffman-Studio"
tp2.font.name = "Arial"
tp2.font.size = Pt(11)
tp2.font.color.rgb = ACCENT_CYAN
tp2.alignment = PP_ALIGN.CENTER

set_speaker_notes(slide18, """
In conclusion, Huffman Studio transforms a classical computer science algorithm into a modern, robust, full-stack software application.
We succeeded in building a genuine bit-level compression engine, creating an independent portable archive container, enforcing mathematical integrity through CRC-32 checksums, and delivering an engaging, interactive web visualizer.
This project bridged textbook data structures with production software engineering principles, covering binary protocol design, atomic file operations, and type-safe full-stack communication.
Thank you very much for your time and attention. I am now open to your questions and ready to demonstrate any aspect of the codebase or running system.
""")

# =========================================================================
# SAVE PRESENTATION
# =========================================================================
os.makedirs(OUTPUT_DIR, exist_ok=True)
prs.save(PPTX_PATH)
print(f"Successfully generated presentation with {len(prs.slides)} slides!")
print(f"Saved to: {PPTX_PATH}")
