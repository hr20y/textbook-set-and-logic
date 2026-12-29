"""Chapter diagrams, generated with Python 3.10+ and the standard library only."""
from math import atan2, cos, sin
from pathlib import Path
import re
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[2]
SPEC = re.compile(r"<!--\s*FIGURE_SPEC\b(.*?)-->", re.S)
IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)(?:\{#([\w-]+)\})?")
INK, GRAY, RULE = "#162c45", "#51657a", "#cfdae6"
BLUE, BLUE_BG = "#165ca6", "#edf5ff"
GREEN, GREEN_BG = "#096d58", "#e6f7f1"
ORANGE, ORANGE_BG = "#ad470f", "#fff2e6"


def specifications(path, text):
    """Only extract the four unindented scalar fields used by the SVG scripts."""
    for block in SPEC.finditer(text):
        fields = dict(re.findall(r"^(id|type|output|size):[ \t]*(\S+)", block[1], re.M))
        location = f"{path}:{text.count(chr(10), 0, block.start()) + 1}"
        if len(fields) != 4:
            raise ValueError(f"{location}: incomplete FIGURE_SPEC")
        yield block.start(), fields


def source(figure_id):
    for path in sorted((ROOT / "chapters").rglob("*.md")):
        text = path.read_text(encoding="utf-8-sig")
        for offset, spec in specifications(path, text):
            if spec["id"] == figure_id:
                image = IMAGE.fullmatch(text[:offset].rstrip().splitlines()[-1])
                output = ROOT / "assets" / "figures" / f"{figure_id}.svg"
                if (spec["type"] != "svg" or spec["output"] != output.relative_to(ROOT).as_posix()
                        or not image or image[3] != figure_id
                        or (path.parent / image[2]).resolve() != output):
                    raise ValueError(f"{path}: inconsistent image and FIGURE_SPEC for {figure_id}")
                return image[1], spec["size"], output
    raise ValueError(f"Missing FIGURE_SPEC for {figure_id}")


class Drawing:
    def __init__(self, script, width, height, description):
        title, size, self.output = source(Path(script).stem)
        if size != f"{width}x{height}":
            raise ValueError(f"{self.output.name}: adjust layout for {size}")
        self.items = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc" xml:lang="ja">',
            f'<title id="title">{escape(title)}</title>',
            f'<desc id="desc">{escape(description)}</desc>',
            """<style>
text { font-family: "Noto Sans JP", "Yu Gothic", "Meiryo", "Hiragino Sans", sans-serif; }
.math { font-family: "Cambria Math", "STIX Two Math", "DejaVu Serif", "Times New Roman", serif; }
.var { font-family: "Times New Roman", "Liberation Serif", serif; font-style: italic; }
</style>""",
            '<rect width="100%" height="100%" fill="white"/>',
        ]

    def text(self, x, y, value, size, color=INK, weight=500, anchor="middle", angle=0):
        """Use $...$ for Unicode math, e.g. $A_{λ₁}$ or $A^{c}$. y is the baseline."""
        spans = []
        for i, part in enumerate(escape(value).split("$")):
            if i % 2:
                part = re.sub(r"[a-zA-Z]", r'<tspan class="var">\g<0></tspan>', part)
                for marker, shift in [("_", "sub"), (r"\^", "super")]:
                    part = re.sub(marker + r"\{([^{}]+)\}",
                                  rf'<tspan font-size="74%" baseline-shift="{shift}">\1</tspan>', part)
                part = f'<tspan class="math" font-weight="400">{part}</tspan>'
            spans.append(part)
        transform = f' transform="rotate({angle} {x} {y})"' if angle else ""
        self.items.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" '
                          f'font-size="{size}" font-weight="{weight}"{transform}>{"".join(spans)}</text>')

    def box(self, x, y, w, h, stroke, fill, radius=12, width=1.8, dashed=False):
        dash = ' stroke-dasharray="7 5"' if dashed else ''
        self.items.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" '
                          f'fill="{fill}" stroke="{stroke}" stroke-width="{width}"{dash}/>')

    def ellipse(self, x, y, rx, ry, fill, stroke="none", width=1.6):
        self.items.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" '
                          f'stroke="{stroke}" stroke-width="{width}"/>')

    def line(self, x, y, u, v, color=RULE, width=1.5):
        self.items.append(f'<path d="M{x} {y} L{u} {v}" stroke="{color}" stroke-width="{width}"/>')

    def arrow(self, x, y, u, v, color=GRAY, width=2.2, both=False):
        angle = atan2(v - y, u - x)
        dx, dy = cos(angle), sin(angle)
        length = 8 + 1.65 * width

        def head(a, b, direction):
            p, q = length * dx * direction, length * dy * direction
            left = f"{a-p-0.46*q:.2f} {b-q+0.46*p:.2f}"
            right = f"{a-p+0.46*q:.2f} {b-q-0.46*p:.2f}"
            self.items.append(f'<path d="M{a} {b} L{left} L{right} Z" fill="{color}"/>')

        inset = length - 1
        self.line(round(x + both * inset * dx, 2), round(y + both * inset * dy, 2),
                  round(u - inset * dx, 2), round(v - inset * dy, 2), color, width)
        head(u, v, 1)
        if both:
            head(x, y, -1)

    def hatch(self, name, color, rising=True, step=12):
        """Define a seamless diagonal fill, referenced as url(#name)."""
        self.items.append(
            f'<defs><pattern id="{name}" patternUnits="userSpaceOnUse" '
            f'width="{step}" height="{step}" patternTransform="rotate({45 if rising else -45})">'
            f'<path d="M{step/2} 0 v{step}" stroke="{color}" stroke-width="1.5"/>'
            '</pattern></defs>')

    def save(self):
        svg = "\n".join(self.items + ["</svg>", ""]).encode("utf-8")
        self.output.parent.mkdir(parents=True, exist_ok=True)
        if self.output.exists() and self.output.read_bytes() == svg:
            print("unchanged", self.output.name)
        else:
            self.output.write_bytes(svg)
            print("generated", self.output.name)
