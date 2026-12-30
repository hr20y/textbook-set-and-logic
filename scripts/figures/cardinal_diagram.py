"""Common figure layout and notation for Chapter 5 (standard library only)."""
from relation_diagram import (RelationDiagram, INK, GRAY, RULE, MUTED, PALE,
                              GREEN, GREEN_BG, BLUE, BLUE_BG, RED, PINK,
                              ORANGE, ORANGE_BG, PURPLE, LILAC)


class CardinalDiagram(RelationDiagram):
    def text(self, x, y, value, size=19, color=INK, weight=500, anchor="middle", angle=0):
        if value.count("$") % 2:
            raise ValueError(f"Unbalanced math delimiters: {value}")
        # Protect comparisons from the base class's italicization of Latin variables.
        # Nested indices are needed for f_{λ_x}; 2^(2^𝔠) needs two superscripts.
        value = (value.replace("<", "‹").replace(">", "›")
                 .replace("λ_{x}", "λ¶").replace("2^{2^{𝔠}}", "2^{2¤}"))
        super().text(x, y, value, size, color, weight, anchor, angle)
        self.items[-1] = (self.items[-1].replace("¶", '<tspan class="var" font-size="85%" baseline-shift="sub">x</tspan>')
                          .replace("‹", "&lt;").replace("›", "&gt;")
                          .replace("¤", '<tspan font-size="85%" baseline-shift="super">𝔠</tspan>'))

    def circle(self, x, y, value, color=BLUE, bg=BLUE_BG, r=17, size=19):
        self.ellipse(x, y, r, r, bg, color, 1.7)
        self.text(x, y+size*.33, f"${value}$", size, color)

    def grid(self, x, y, dx, dy, cols, rows, color=RULE):
        for i in range(cols):
            self.line(x+dx*i, y, x+dx*i, y+dy*(rows-1), color, 1)
        for i in range(rows):
            self.line(x, y+dy*i, x+dx*(cols-1), y+dy*i, color, 1)

    def step(self, y, name, formula, color, fill, size=19):
        self.box(504, y, 432, 47, "none", fill, 8)
        self.box(504, y+5, 5, 37, "none", color, 2)
        self.text(520, y+29, name, 15, color, 700, "start")
        self.text(754, y+30, formula, size, color)
