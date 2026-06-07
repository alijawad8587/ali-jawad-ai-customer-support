#!/usr/bin/env python3
"""Generate the AI Customer Support marketing brochure without external packages."""

from pathlib import Path
import textwrap

PAGE_W, PAGE_H = 612, 792  # US Letter, points
OUT = Path(__file__).resolve().parents[1] / "assets" / "ai-customer-support-brochure.pdf"

INK = (0.090, 0.125, 0.149)
MUTED = (0.365, 0.408, 0.447)
TEAL = (0.059, 0.463, 0.431)
TEAL_DARK = (0.067, 0.369, 0.349)
MINT = (0.902, 0.965, 0.957)
SOFT = (0.961, 0.969, 0.973)
WHITE = (1, 1, 1)
GOLD = (0.773, 0.545, 0.110)


def esc(value):
    return value.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def color(rgb, stroke=False):
    return f"{' '.join(f'{v:.3f}' for v in rgb)} {'RG' if stroke else 'rg'}"


class Canvas:
    def __init__(self):
        self.ops = []

    def rect(self, x, y, w, h, fill, radius=0, stroke=None):
        # Radius intentionally approximated by a normal rectangle for broad PDF compatibility.
        self.ops.append(color(fill))
        if stroke:
            self.ops.append(color(stroke, True))
            self.ops.append(f"{x} {y} {w} {h} re B")
        else:
            self.ops.append(f"{x} {y} {w} {h} re f")

    def line(self, x1, y1, x2, y2, stroke, width=1):
        self.ops.extend([color(stroke, True), f"{width} w", f"{x1} {y1} m {x2} {y2} l S"])

    def circle(self, x, y, r, fill):
        k = 0.5522848 * r
        self.ops.extend([
            color(fill),
            f"{x+r} {y} m {x+r} {y+k} {x+k} {y+r} {x} {y+r} c",
            f"{x-k} {y+r} {x-r} {y+k} {x-r} {y} c",
            f"{x-r} {y-k} {x-k} {y-r} {x} {y-r} c",
            f"{x+k} {y-r} {x+r} {y-k} {x+r} {y} c f",
        ])

    def text(self, x, y, value, size=10, font="F1", fill=INK):
        self.ops.extend(["BT", color(fill), f"/{font} {size} Tf", f"1 0 0 1 {x} {y} Tm", f"({esc(value)}) Tj", "ET"])

    def wrapped(self, x, y, value, width_chars, size=10, leading=15, font="F1", fill=MUTED):
        for i, line in enumerate(textwrap.wrap(value, width=width_chars, break_long_words=False)):
            self.text(x, y - i * leading, line, size, font, fill)
        return y - len(textwrap.wrap(value, width=width_chars, break_long_words=False)) * leading

    def stream(self):
        return "\n".join(self.ops).encode("latin-1")


def brand(c, light=False):
    fill = WHITE if light else INK
    c.circle(48, 747, 10, TEAL if not light else WHITE)
    c.circle(48, 747, 4, TEAL_DARK if not light else TEAL)
    c.text(66, 742, "AI CUSTOMER SUPPORT", 9, "F2", fill)


def footer(c, page, light=False):
    fill = (0.75, 0.82, 0.82) if light else MUTED
    c.text(42, 30, "Built for fast support teams.", 8, "F1", fill)
    c.text(548, 30, f"0{page}", 8, "F2", fill)


def cover():
    c = Canvas()
    c.rect(0, 0, PAGE_W, PAGE_H, INK)
    # Abstract conversation motif.
    c.circle(540, 680, 118, TEAL_DARK)
    c.circle(562, 710, 62, TEAL)
    c.rect(382, 182, 230, 150, TEAL_DARK)
    c.rect(420, 222, 192, 70, TEAL)
    brand(c, light=True)
    c.rect(42, 628, 112, 24, GOLD)
    c.text(54, 636, "SERVICE, ELEVATED", 7, "F2", WHITE)
    c.text(42, 545, "Support that", 45, "F2", WHITE)
    c.text(42, 492, "never sleeps.", 45, "F2", WHITE)
    c.wrapped(45, 440, "Resolve common questions instantly, route complex requests cleanly, and give every customer a faster path to a human when it matters.", 54, 13, 20, "F1", (0.86, 0.90, 0.91))
    c.line(45, 340, 565, 340, (0.30, 0.39, 0.41), 1)
    metrics = [("24/7", "always-on coverage"), ("3x", "faster first replies"), ("100%", "human handoff")]
    for i, (n, label) in enumerate(metrics):
        x = 45 + i * 176
        c.text(x, 298, n, 23, "F2", WHITE)
        c.text(x, 278, label, 8, "F1", (0.72, 0.79, 0.80))
    footer(c, 1, light=True)
    return c


def overview():
    c = Canvas()
    c.rect(0, 0, PAGE_W, PAGE_H, WHITE)
    c.rect(0, 630, PAGE_W, 162, MINT)
    brand(c)
    c.text(42, 674, "A better first response", 31, "F2", INK)
    c.wrapped(42, 644, "Fast, consistent support for routine questions - with clear escalation when the conversation needs a person.", 75, 11, 16, "F1", MUTED)
    cards = [
        ("01", "Understand", "Capture intent and the details needed to move the request forward."),
        ("02", "Resolve", "Answer common questions with approved, consistent information."),
        ("03", "Escalate", "Route sensitive or low-confidence cases to the right human."),
    ]
    for i, (num, title, body) in enumerate(cards):
        x = 42 + i * 178
        c.rect(x, 395, 158, 190, SOFT)
        c.circle(x + 26, 550, 14, TEAL)
        c.text(x + 18, 546, num, 8, "F2", WHITE)
        c.text(x + 16, 505, title, 16, "F2", INK)
        c.wrapped(x + 16, 474, body, 24, 9, 14, "F1", MUTED)
    c.text(42, 338, "Designed around the customer journey", 19, "F2", INK)
    c.wrapped(42, 309, "The assistant handles the repetitive work while your team stays focused on conversations that require judgment, empathy, and action.", 78, 10, 15, "F1", MUTED)
    # Simple workflow rail.
    c.line(66, 206, 546, 206, TEAL, 3)
    stages = [(66, "Question"), (226, "Knowledge"), (386, "Answer"), (546, "Handoff")]
    for x, label in stages:
        c.circle(x, 206, 9, TEAL)
        c.circle(x, 206, 3, WHITE)
        c.text(x - 22, 178, label, 8, "F2", INK)
    footer(c, 2)
    return c


def capabilities():
    c = Canvas()
    c.rect(0, 0, PAGE_W, PAGE_H, SOFT)
    brand(c)
    c.text(42, 674, "Built for clear,", 31, "F2", INK)
    c.text(42, 638, "confident support.", 31, "F2", TEAL)
    c.wrapped(42, 604, "A practical support layer that improves speed without compromising the customer experience.", 66, 11, 16, "F1", MUTED)
    items = [
        ("FAQ answers", "Give instant responses to high-volume, repeatable questions."),
        ("Order-status guidance", "Help customers find the next step without waiting in a queue."),
        ("Agent-ready summaries", "Pass concise context so customers do not need to repeat themselves."),
        ("Clean escalation rules", "Define exactly when and where a conversation needs human attention."),
    ]
    for i, (title, body) in enumerate(items):
        row, col = divmod(i, 2)
        x, y = 42 + col * 270, 398 - row * 175
        c.rect(x, y, 248, 148, WHITE)
        c.circle(x + 28, y + 112, 12, MINT)
        c.text(x + 23, y + 108, "+", 10, "F2", TEAL)
        c.text(x + 52, y + 107, title, 13, "F2", INK)
        c.wrapped(x + 18, y + 72, body, 37, 9, 14, "F1", MUTED)
    footer(c, 3)
    return c


def close():
    c = Canvas()
    c.rect(0, 0, PAGE_W, PAGE_H, TEAL_DARK)
    c.circle(550, 710, 110, TEAL)
    c.circle(72, 110, 90, (0.055, 0.305, 0.294))
    brand(c, light=True)
    c.text(42, 536, "Give customers", 38, "F2", WHITE)
    c.text(42, 490, "a faster path", 38, "F2", WHITE)
    c.text(42, 444, "to an answer.", 38, "F2", WHITE)
    c.wrapped(45, 388, "Always available for routine questions. Always ready to involve a human when it matters.", 50, 12, 19, "F1", (0.85, 0.93, 0.92))
    c.rect(42, 268, 220, 48, WHITE)
    c.text(68, 286, "START THE CONVERSATION", 9, "F2", TEAL_DARK)
    c.text(42, 224, "support@example.com", 10, "F1", WHITE)
    footer(c, 4, light=True)
    return c


def build_pdf(pages):
    objects = []
    def add(data):
        objects.append(data if isinstance(data, bytes) else data.encode("latin-1"))
        return len(objects)

    catalog_id = add(b"")
    pages_id = add(b"")
    font_regular = add("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")
    font_bold = add("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>")
    page_ids = []
    for canvas in pages:
        stream = canvas.stream()
        content_id = add(b"<< /Length " + str(len(stream)).encode() + b" >>\nstream\n" + stream + b"\nendstream")
        page_id = add(f"<< /Type /Page /Parent {pages_id} 0 R /MediaBox [0 0 {PAGE_W} {PAGE_H}] /Resources << /Font << /F1 {font_regular} 0 R /F2 {font_bold} 0 R >> >> /Contents {content_id} 0 R >>")
        page_ids.append(page_id)
    objects[catalog_id - 1] = f"<< /Type /Catalog /Pages {pages_id} 0 R >>".encode()
    objects[pages_id - 1] = f"<< /Type /Pages /Count {len(page_ids)} /Kids [{' '.join(f'{i} 0 R' for i in page_ids)}] >>".encode()

    out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = [0]
    for i, obj in enumerate(objects, 1):
        offsets.append(len(out))
        out.extend(f"{i} 0 obj\n".encode() + obj + b"\nendobj\n")
    xref = len(out)
    out.extend(f"xref\n0 {len(objects)+1}\n0000000000 65535 f \n".encode())
    for offset in offsets[1:]:
        out.extend(f"{offset:010d} 00000 n \n".encode())
    out.extend(f"trailer\n<< /Size {len(objects)+1} /Root {catalog_id} 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode())
    return bytes(out)


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_bytes(build_pdf([cover(), overview(), capabilities(), close()]))
    print(f"Created {OUT.relative_to(OUT.parents[1])} ({OUT.stat().st_size:,} bytes)")
