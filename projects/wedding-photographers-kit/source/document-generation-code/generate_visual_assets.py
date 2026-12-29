# -*- coding: utf-8 -*-
"""Generate Gumroad Cover Image and 4 Promotional Preview Images using Pillow."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
COVER_DIR = os.path.join(ROOT, "design", "cover-assets")
PREVIEW_DIR = os.path.join(ROOT, "design", "preview-assets")
os.makedirs(COVER_DIR, exist_ok=True)
os.makedirs(PREVIEW_DIR, exist_ok=True)

# DigiNest Palette
INK = (31, 36, 33)
ESPRESSO = (74, 66, 59)
GOLD = (176, 141, 87)
GOLD_DIM = (118, 97, 65)
LINEN = (250, 248, 245)
LINEN_ALT = (244, 239, 232)
STONE = (223, 216, 206)
MUTED = (107, 101, 94)
WHITE = (255, 255, 255)


def load_font(size, serif=False, bold=False):
    candidates = []
    if serif and bold:
        candidates = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
        ]
    elif serif:
        candidates = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
        ]
    elif bold:
        candidates = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        ]
    else:
        candidates = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        ]
    for p in candidates:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def draw_centered(draw, y, text, font, fill, width):
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    draw.text(((width - tw) / 2, y), text, font=font, fill=fill)


def make_cover():
    W, H = 1280, 720
    img = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(img)

    # Outer & inner gold frames
    d.rectangle([34, 34, W - 34, H - 34], outline=GOLD, width=2)
    d.rectangle([46, 46, W - 46, H - 46], outline=GOLD_DIM, width=1)

    draw_centered(d, 105, "D I G I N E S T   ·   C L I E N T   C O M M U N I C A T I O N   S E R I E S",
                  load_font(16, bold=True), GOLD, W)
    d.line([W / 2 - 110, 145, W / 2 + 110, 145], fill=GOLD, width=2)

    draw_centered(d, 195, "The Wedding Photographer’s", load_font(56, serif=True, bold=True), WHITE, W)
    draw_centered(d, 270, "Difficult Conversations Kit", load_font(52, serif=True), GOLD, W)
    draw_centered(d, 360, "53 Ready-to-Send Client Communication Templates",
                  load_font(26), (232, 226, 218), W)

    # Stat pill
    px1, py1, px2, py2 = 250, 445, W - 250, 525
    d.rounded_rectangle([px1, py1, px2, py2], radius=8, outline=GOLD, width=2)
    draw_centered(d, 463, "15 CATEGORIES   ·   53 TEMPLATES   ·   PDF & EDITABLE DOCX",
                  load_font(19, bold=True), WHITE, W)
    draw_centered(d, 493, "Includes Quick-Start Guide, Warm & Firm Alternatives & Situation Index",
                  load_font(15), GOLD, W)

    draw_centered(d, 590, "One-Time Payment  ·  [Launch Price]  ·  Instant Digital Download",
                  load_font(18), (195, 187, 176), W)

    out = os.path.join(COVER_DIR, "gumroad-cover.png")
    img.save(out, quality=95)
    print(f"Wrote {out}")


def make_preview_1_categories():
    W, H = 1280, 720
    img = Image.new("RGB", (W, H), LINEN)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=GOLD)

    d.text((70, 50), "WHAT'S INSIDE  ·  15 FOCUSED CATEGORIES", font=load_font(15, bold=True), fill=GOLD)
    d.text((70, 82), "53 Common Difficult Wedding-Client Situations", font=load_font(36, serif=True, bold=True), fill=INK)
    d.line([70, 140, 260, 140], fill=GOLD, width=3)

    cats = [
        ("01", "Late Payments & Overdue Invoices", "5"),
        ("02", "Discounts & Price Negotiations", "4"),
        ("03", "Requests for Free Extra Work", "4"),
        ("04", "Raw Image Requests", "3"),
        ("05", "Unrealistic Client Expectations", "4"),
        ("06", "Complaints About Photographs", "4"),
        ("07", "Cancellation & Postponement", "4"),
        ("08", "Refund Requests", "3"),
        ("09", "Delayed Client Responses", "3"),
        ("10", "Additional Hours & Overtime", "3"),
        ("11", "Album & Print Disagreements", "3"),
        ("12", "Guest Behaviour & Interference", "3"),
        ("13", "Contract & Policy Boundaries", "3"),
        ("14", "Delivery Delays & Misunderstandings", "3"),
        ("15", "After-the-Wedding Conversations", "4"),
    ]

    col_w = 540
    row_h = 62
    for i, (num, name, cnt) in enumerate(cats):
        col = i // 8
        row = i % 8
        x = 70 + col * (col_w + 60)
        y = 175 + row * row_h
        d.rounded_rectangle([x, y, x + col_w, y + 50], radius=6, fill=WHITE, outline=STONE, width=1)
        d.text((x + 18, y + 14), num, font=load_font(17, bold=True), fill=GOLD)
        d.text((x + 60, y + 15), name, font=load_font(17), fill=INK)
        d.text((x + col_w - 42, y + 15), f"{cnt}", font=load_font(16, bold=True), fill=MUTED)

    d.text((70, 675), "DigiNest  ·  The Wedding Photographer’s Difficult Conversations Kit  ·  53 Total Templates",
           font=load_font(14), fill=MUTED)
    out = os.path.join(PREVIEW_DIR, "preview-01-categories.png")
    img.save(out, quality=95)
    print(f"Wrote {out}")


def make_preview_2_sample_template():
    W, H = 1280, 720
    img = Image.new("RGB", (W, H), LINEN)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=INK)

    d.text((70, 48), "SAMPLE TEMPLATE PREVIEW", font=load_font(15, bold=True), fill=GOLD)
    d.text((70, 80), "TEMPLATE 01  ·  Friendly First Reminder (1–3 Days Past Due)",
           font=load_font(28, serif=True, bold=True), fill=INK)

    # Metadata box
    d.rounded_rectangle([70, 140, W - 70, 245], radius=6, fill=LINEN_ALT, outline=STONE, width=1)
    d.text((95, 158), "Situation: A client has missed a scheduled payment due date by a few days.", font=load_font(17), fill=ESPRESSO)
    d.text((95, 188), "When to use: Send 1 to 3 business days after the due date listed on your invoice.", font=load_font(17), fill=ESPRESSO)
    d.text((95, 218), "Subject line: Quick reminder: Invoice #[Invoice Number] for your [Wedding Date] wedding", font=load_font(16, bold=True), fill=INK)

    # Message box
    d.rectangle([70, 268, W - 70, 560], fill=WHITE, outline=STONE, width=1)
    d.rectangle([70, 268, 78, 560], fill=GOLD)
    lines = [
        "Hi [Client Name],",
        "",
        "I hope wedding planning is going smoothly this week! I'm reaching out with a quick",
        "note that Invoice #[Invoice Number] for [Amount], originally due on [Due Date],",
        "is still showing as open on our end.",
        "",
        "Things get busy fast leading up to a wedding, so I wanted to make sure the reminder",
        "didn't get buried in your inbox. You can view and settle the balance directly here:",
        "[Payment Link]",
        "",
        "Warmly, [Your Name]",
    ]
    ty = 290
    for ln in lines:
        d.text((105, ty), ln, font=load_font(18), fill=INK)
        ty += 23

    # Bottom note
    d.rounded_rectangle([70, 582, W - 70, 650], radius=6, fill=INK)
    d.text((98, 604), "Every template includes: Situation  ·  When to Use  ·  Subject Line  ·  Placeholders  ·  Customization Note",
           font=load_font(17, bold=True), fill=WHITE)

    out = os.path.join(PREVIEW_DIR, "preview-02-sample-template.png")
    img.save(out, quality=95)
    print(f"Wrote {out}")


def make_preview_3_why_not_ai():
    W, H = 1280, 720
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=GOLD)

    d.text((70, 50), "WHY THIS KIT", font=load_font(15, bold=True), fill=GOLD)
    d.text((70, 82), "Structured Templates vs. Drafting From Scratch", font=load_font(36, serif=True, bold=True), fill=INK)

    # Left card
    d.rounded_rectangle([70, 165, 610, 595], radius=10, fill=LINEN, outline=STONE, width=1)
    d.text((105, 200), "Writing From Scratch / Generic AI", font=load_font(24, serif=True, bold=True), fill=ESPRESSO)
    left_pts = [
        "•  Staring at a blank screen when stressed",
        "•  Over-apologizing weakens your boundary",
        "•  Risk of robotic or corporate phrasing",
        "•  Easy to forget contract reminders",
        "•  Requires extra editing & second-guessing",
    ]
    ly = 275
    for pt in left_pts:
        d.text((105, ly), pt, font=load_font(19), fill=MUTED)
        ly += 56

    # Right card
    d.rounded_rectangle([670, 165, 1210, 595], radius=10, fill=INK)
    d.text((705, 200), "DigiNest Difficult Conversations Kit", font=load_font(24, serif=True, bold=True), fill=GOLD)
    right_pts = [
        "•  53 wedding-specific scenarios ready now",
        "•  Calm, human, non-defensive language",
        "•  Warm & Firm tone alternatives included",
        "•  Prompts you to verify your own contract",
        "•  One-time payment  ·  Editable DOCX + PDF",
    ]
    ry = 275
    for pt in right_pts:
        d.text((705, ry), pt, font=load_font(19), fill=WHITE)
        ry += 56

    out = os.path.join(PREVIEW_DIR, "preview-03-benefits.png")
    img.save(out, quality=95)
    print(f"Wrote {out}")


def make_preview_4_formats():
    W, H = 1280, 720
    img = Image.new("RGB", (W, H), LINEN)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=INK)

    draw_centered(d, 70, "INSTANT DIGITAL DOWNLOAD  ·  GUMROAD DELIVERY", load_font(15, bold=True), GOLD, W)
    draw_centered(d, 108, "Everything Included in Your Download", load_font(40, serif=True, bold=True), INK, W)

    cards = [
        ("PDF EDITION", "Polished & Print-Ready", "Editorial layout with cover page,\nTOC, category dividers, page\nnumbers & quick-reference index."),
        ("DOCX EDITION", "Fully Editable Word File", "100% matching content ready to\ncopy into Gmail, HoneyBook,\nDubsado, or Studio Ninja."),
        ("BONUS GUIDE", "Quick-Start & README", "Tone selection guide, emotional\npause tips, contract reminders,\nand disclaimer included."),
    ]
    cw = 340
    gap = 45
    start_x = (W - (3 * cw + 2 * gap)) / 2
    for i, (badge, title, desc) in enumerate(cards):
        x = start_x + i * (cw + gap)
        y = 220
        d.rounded_rectangle([x, y, x + cw, y + 320], radius=10, fill=WHITE, outline=STONE, width=1)
        d.rectangle([x, y, x + cw, y + 8], fill=GOLD)
        d.text((x + 30, y + 40), badge, font=load_font(15, bold=True), fill=GOLD)
        d.text((x + 30, y + 78), title, font=load_font(23, serif=True, bold=True), fill=INK)
        ty = y + 145
        for ln in desc.split("\n"):
            d.text((x + 30, ty), ln, font=load_font(17), fill=MUTED)
            ty += 29

    draw_centered(d, 600, "One-Time Payment  ·  [Launch Price]  ·  No Subscription",
                  load_font(22, bold=True), INK, W)
    out = os.path.join(PREVIEW_DIR, "preview-04-formats.png")
    img.save(out, quality=95)
    print(f"Wrote {out}")


if __name__ == "__main__":
    make_cover()
    make_preview_1_categories()
    make_preview_2_sample_template()
    make_preview_3_why_not_ai()
    make_preview_4_formats()
