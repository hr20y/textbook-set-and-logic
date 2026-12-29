"""Shared SVG primitives for Chapter 3. Coordinates are in the FIGURE_SPEC viewBox."""
from diagram import Drawing, INK, GRAY, RULE, BLUE, BLUE_BG, GREEN, GREEN_BG

PURPLE, LILAC = "#67409d", "#f1eaff"
RED, PINK = "#b3283e", "#ffedf0"
MUTED, PALE = "#a4b4c6", "#f4f7fb"


class MapDiagram(Drawing):
    def panels(self, left, right, end=425, size=21):
        self.line(480, 12, 480, end)
        for x, title in [(240, left), (720, right)]:
            self.text(x, 32, title, size, INK, 700)

    def band(self, x, y, w, h, label, size=20, color=INK, fill=PALE):
        self.box(x, y, w, h, "none", fill, 8)
        self.text(x+w/2, y+h/2+size*.33, label, size, color, 600)

    def dot(self, x, y, color=INK, r=5):
        self.ellipse(x, y, r, r, color, "white", 1.2)

    def oval(self, x, y, rx, ry, label, color=GRAY, fill=PALE):
        self.ellipse(x, y, rx, ry, fill, color, 1.8)
        if label:
            self.text(x, y-ry-8, f"${label}$", 22, color)

    def path(self, data, color, width=2.5, dash="", arrow=False):
        if arrow:
            marker = "tip" + color[1:]
            if not hasattr(self, "markers"):
                self.markers = set()
            if marker not in self.markers:
                self.markers.add(marker)
                self.items.append(
                    f'<defs><marker id="{marker}" markerUnits="userSpaceOnUse" '
                    'markerWidth="12" markerHeight="12" refX="11" refY="6" orient="auto">'
                    f'<path d="M0 1 L12 6 L0 11 Z" fill="{color}"/></marker></defs>')
        tip = f' marker-end="url(#{marker})"' if arrow else ""
        pattern = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(f'<path d="{data}" stroke="{color}" stroke-width="{width}" '
                          f'stroke-linecap="round" fill="none"{pattern}{tip}/>')

    def pair(self, cx, cy, dx, dy, labels, targets, colors, rx=42, pad=31,
             missing=None, branch=None, names="XY"):
        """Two finite sets. targets contains zero-based (source, target) pairs."""
        rows = []
        for i, (name, values, color, bg) in enumerate(zip(
                names, labels, [BLUE, GREEN], [BLUE_BG, GREEN_BG])):
            x = cx + (2*i-1)*dx
            ys = [cy + (k-(len(values)-1)/2)*dy for k in range(len(values))]
            self.oval(x, cy, rx, dy+pad, name, color, bg)
            for k, (y, value) in enumerate(zip(ys, values)):
                alert = (i, k) in (missing, branch)
                if alert:
                    self.ellipse(x, y, 15, 15, PINK, RED, 1.8)
                self.text(x, y+7, f"${value}$", 22, RED if alert else INK)
            rows.append(ys)
        for (s, t), color in zip(targets, colors, strict=True):
            # Separate arrowheads at a shared target and tails at a branch.
            offset = (rows[0][s]-rows[1][t]) / dy * 9
            self.arrow(cx-dx+19, rows[0][s]-offset, cx+dx-19, rows[1][t]+offset, color, 2.6)
