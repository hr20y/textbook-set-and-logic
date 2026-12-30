"""Shared geometry for relations, equivalence classes and partially ordered sets."""
from itertools import combinations
from math import hypot
import re

from diagram import BLUE, BLUE_BG, GRAY, GREEN, GREEN_BG, INK, ORANGE, ORANGE_BG, RULE
from map_diagram import LILAC, MUTED, PALE, PINK, PURPLE, RED, MapDiagram

GROUPS = [(BLUE, BLUE_BG), (GREEN, GREEN_BG), (ORANGE, ORANGE_BG)]
NEUTRAL = (GRAY, PALE)


class RelationDiagram(MapDiagram):
    def __init__(self, script, height, description):
        super().__init__(script, 960, height, description)
        self.height = height

    def text(self, x, y, value, size=19, color=INK, weight=500, anchor="middle", angle=0):
        # Drawing handles one script level. Reserve a placeholder for nested R_f.
        value = value.replace("_{R_{f}}", "_{R§}")
        super().text(x, y, value, size, color, weight, anchor, angle)
        self.items[-1] = self.items[-1].replace(
            "§", '<tspan class="var" font-size="80%" baseline-shift="sub">f</tspan>')
        # Keep combining marks in the same font run as the base letter.
        self.items[-1] = re.sub(r"f</tspan>([̃̄])", r"f\1</tspan>", self.items[-1])

    def columns(self, titles, y=32, end=None, size=19):
        for x in (320, 640):
            self.line(x, y-21, x, end or self.height-14)
        for i, title in enumerate(titles):
            self.text(160+320*i, y, title, size, INK, 700)

    def node(self, x, y, name, palette=NEUTRAL, w=50, h=36, size=21, stroke=1.8):
        color, fill = palette
        self.box(x-w/2, y-h/2, w, h, color, fill, 9, stroke)
        self.text(x, y+size*.32, f"${name}$", size, color if color != GRAY else INK)

    def vertex(self, x, y, name, palette=GROUPS[0], r=16, loop=None):
        color, fill = palette
        if loop is not None:
            # Local coordinates, loop points upward before rotation.
            self.items.append(f'<g transform="translate({x} {y}) rotate({loop})">')
            self.path(f"M-9 {-r+3} C-44 {-r-37} 44 {-r-37} 9 {-r+3}", color, 2.3, arrow=True)
            self.items.append("</g>")
        self.ellipse(x, y, r, r, fill, color, 2)
        self.text(x, y+6, f"${name}$", 19, color)

    def edge(self, p, q, color=BLUE, both=False, gap=18):
        x, y = p
        u, v = q
        k = gap/hypot(u-x, v-y)
        dx, dy = (u-x)*k, (v-y)*k
        self.arrow(x+dx, y+dy, u-dx, v-dy, color, 2.4, both)

    def triangle(self, x, y, side, labels, pairs, accent=None):
        """Use the same zero-based ordered pairs as lattice()."""
        pts = [(x, y-side*.58), (x-side/2, y+side*.29), (x+side/2, y+side*.29)]
        for i, j in combinations(range(3), 2):
            if (i, j) not in pairs:
                if (j, i) not in pairs:
                    continue
                i, j = j, i
            self.edge(pts[i], pts[j], GREEN if (i, j) == accent else BLUE, (j, i) in pairs)
        for i, (p, label, angle) in enumerate(zip(pts, labels, [360, 235, 125])):
            self.vertex(*p, label, GROUPS[1] if (i, i) == accent else GROUPS[0],
                        loop=angle if (i, i) in pairs else None)

    def lattice(self, x, y, step, labels, pairs, accent=None, mirror=False):
        for i, label in enumerate(labels):
            u, v = x+(i-1)*step, y-(i-1)*step
            self.line(u, y-step, u, y+step)
            self.line(x-step, v, x+step, v)
            self.text(u, y+step+24, f"${label}$", 16, GRAY)
            self.text(x-step-21, v+5, f"${label}$", 16, GRAY)
        self.path(f"M{x-step-7} {y+step+7} l{step*2+14} {-step*2-14}", MUTED, 1.5, "4 4")
        for i, j in sorted(pairs):
            u, v = x+(i-1)*step, y-(j-1)*step
            if mirror and i < j:
                self.path(f"M{u} {v} L{x+(j-1)*step} {y-(i-1)*step}", BLUE, 1.7, "3 5")
            self.dot(u, v, GREEN if (i, j) == accent else BLUE, 7)

    def cross(self, x, y, r=7):
        for sign in (-1, 1):
            self.line(x-r, y+sign*r, x+r, y-sign*r, RED, 3)

    def number_line(self, x, y, step, values):
        self.arrow(x-22, y, x+step*(len(values)-1)+29, y, GRAY, 1.8)
        for i, a in enumerate(values):
            u = x+i*step
            self.line(u, y-5, u, y+6, GRAY)
            self.text(u, y+27, f"${str(a).replace('-', '−')}$", 16, GRAY)
