"""Shared notation and proof steps for the diagrams in Chapter 6."""

from cardinal_diagram import (CardinalDiagram, BLUE, BLUE_BG, GRAY, GREEN, GREEN_BG,
                              INK, LILAC, MUTED, ORANGE, ORANGE_BG, PALE, PINK,
                              PURPLE, RED, RULE)


class ChoiceDiagram(CardinalDiagram):
    def text(self, x, y, value, size=18, color=INK, weight=500, anchor="middle", angle=0):
        # Keep operator names upright inside the base drawing's italic math spans.
        operators = ("min", "sup", "Im", "id", "fin", "AC")
        parts = value.split("$")
        for i in range(1, len(parts), 2):
            for j, op in enumerate(operators):
                parts[i] = parts[i].replace(op, chr(0xE000+j))
        super().text(x, y, "$".join(parts), size, color, weight, anchor, angle)
        for j, op in enumerate(operators):
            self.items[-1] = self.items[-1].replace(chr(0xE000+j), op)
        # Hartogs' proof uses a superscript inside a subscript.
        self.items[-1] = self.items[-1].replace(
            "α⁎", 'α<tspan font-size="85%" baseline-shift="super">∗</tspan>')

    def card(self, x, y, w, h, title, detail, color=BLUE, fill=BLUE_BG,
             title_size=17, size=18):
        """Two lines, centered at (x, y)."""
        self.box(x-w/2, y-h/2, w, h, color, fill, 10, 1.7)
        self.text(x, y-6, title, title_size, color, 700)
        self.text(x, y+19, detail, size, color)

    def flow(self, steps):
        """Four connected steps in the right panel, with one optional third line."""
        for i, (stroke, fill, title, *lines) in enumerate(steps):
            y = 50+103*i
            if i:
                self.arrow(720, y-18, 720, y-2, GRAY, 2.6)
            self.box(500, y, 440, 84, stroke, fill, 10, 2 if stroke == RED else 1.5)
            color = INK if stroke == RULE else stroke
            self.ellipse(525, y+20, 13, 13, color)
            self.text(525, y+26, str(i+1), 16, "white", 700)
            self.text(730, y+26, title, 17, color, 700)
            for n, line in enumerate(lines):
                self.text(720, y+(48 if len(lines) == 2 else 61)+24*n, line, 17, INK)
