#!/usr/bin/env python3
"""Educational motion-design video (no voice-over, French captions) explaining the
lab_review article "Finite Memory and Causal Simulation of a Labelled Source".

Pure local rendering: PIL draws each frame (2x supersampled), ffmpeg encodes.
Every number shown is taken from the article v0.2 or its exact examples; the
asymptotic plot in scene 6 is labelled as a schematic.

Usage:
  python3 edu_video.py still SCENE TIME OUT.png
  python3 edu_video.py storyboard OUTDIR
  python3 edu_video.py render OUT.mp4 [--workers 4]
"""
import math, os, subprocess, sys, tempfile
from fractions import Fraction
from PIL import Image, ImageDraw, ImageFont

W, H, S, FPS = 1920, 1080, 2, 30

# ---------------------------------------------------------------- palette
BG = (247, 244, 238)
INK = (30, 42, 58)
MUTED = (120, 128, 140)
TEAL = (42, 157, 143)
ORANGE = (233, 162, 59)
RED = (209, 73, 91)
PURPLE = (108, 91, 123)
GREEN = (76, 154, 82)
PANEL = (236, 231, 222)
WHITE = (255, 255, 255)
TOKENS = [(231, 111, 81), (69, 123, 157), (233, 196, 106), (138, 125, 190), (42, 157, 143), (244, 162, 97)]
DRAWER = {0: PURPLE, 1: TEAL}

FONTDIR = "/usr/share/fonts/truetype"
FONTS = {"R": f"{FONTDIR}/ubuntu/Ubuntu-R.ttf", "M": f"{FONTDIR}/ubuntu/Ubuntu-M.ttf",
         "B": f"{FONTDIR}/ubuntu/Ubuntu-B.ttf", "X": f"{FONTDIR}/dejavu/DejaVuSans.ttf",
         "XB": f"{FONTDIR}/dejavu/DejaVuSans-Bold.ttf"}
_font_cache = {}


def font(kind, size):
    key = (kind, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(FONTS[kind], int(size * S))
    return _font_cache[key]


# ---------------------------------------------------------------- timing helpers
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def prog(t, a, b):
    return ease((t - a) / (b - a)) if b > a else float(t >= a)


def win(t, a, b, f=0.45):
    """Opacity: fade in from a, fade out before b."""
    if t < a or t > b:
        return 0.0
    return min(ease((t - a) / f), ease((b - t) / f))


def lerp(a, b, u):
    return a + (b - a) * u


def mix(c1, c2, u):
    return tuple(int(round(lerp(x, y, u))) for x, y in zip(c1, c2))


# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self):
        self.img = Image.new("RGB", (W * S, H * S), BG)
        self.d = ImageDraw.Draw(self.img)

    @staticmethod
    def col(c, a):
        return mix(BG, c, clamp(a))

    def rect(self, x, y, w, h, fill=None, outline=None, width=3, r=18, a=1.0):
        if a <= 0:
            return
        self.d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S], radius=r * S,
                                 fill=self.col(fill, a) if fill else None,
                                 outline=self.col(outline, a) if outline else None,
                                 width=int(width * S) if outline else 0)

    def circle(self, cx, cy, r, fill=None, outline=None, width=3, a=1.0):
        if a <= 0:
            return
        self.d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S],
                       fill=self.col(fill, a) if fill else None,
                       outline=self.col(outline, a) if outline else None,
                       width=int(width * S) if outline else 0)

    def line(self, pts, color, width=4, a=1.0):
        if a <= 0:
            return
        self.d.line([(x * S, y * S) for x, y in pts], fill=self.col(color, a), width=int(width * S), joint="curve")

    def arrow(self, x0, y0, x1, y1, color, width=5, a=1.0, head=18, u=1.0):
        """Arrow drawn up to fraction u of its length."""
        if a <= 0 or u <= 0:
            return
        x1, y1 = lerp(x0, x1, u), lerp(y0, y1, u)
        ang = math.atan2(y1 - y0, x1 - x0)
        bx, by = x1 - head * math.cos(ang), y1 - head * math.sin(ang)
        self.line([(x0, y0), (bx, by)], color, width, a)
        p = [(x1, y1), (bx + head * 0.55 * math.sin(ang), by - head * 0.55 * math.cos(ang)),
             (bx - head * 0.55 * math.sin(ang), by + head * 0.55 * math.cos(ang))]
        self.d.polygon([(px * S, py * S) for px, py in p], fill=self.col(color, a))

    def text(self, x, y, s, size=40, color=INK, a=1.0, anchor="mm", kind="R"):
        if a <= 0 or not s:
            return
        self.d.text((x * S, y * S), s, font=font(kind, size), fill=self.col(color, a), anchor=anchor)

    def text_width(self, s, size, kind="R"):
        return self.d.textlength(s, font=font(kind, size)) / S

    def check(self, cx, cy, size, color=GREEN, a=1.0, u=1.0):
        pts = [(cx - size * 0.5, cy), (cx - size * 0.15, cy + size * 0.38), (cx + size * 0.55, cy - size * 0.4)]
        if u < 0.5:
            q = u / 0.5
            self.line([pts[0], (lerp(pts[0][0], pts[1][0], q), lerp(pts[0][1], pts[1][1], q))], color, size * 0.16, a)
        else:
            q = (u - 0.5) / 0.5
            self.line([pts[0], pts[1], (lerp(pts[1][0], pts[2][0], q), lerp(pts[1][1], pts[2][1], q))], color, size * 0.16, a)

    def cross(self, cx, cy, size, color=RED, a=1.0):
        h = size * 0.45
        self.line([(cx - h, cy - h), (cx + h, cy + h)], color, size * 0.15, a)
        self.line([(cx - h, cy + h), (cx + h, cy - h)], color, size * 0.15, a)

    def final(self):
        return self.img.resize((W, H), Image.LANCZOS)


# ---------------------------------------------------------------- reusable pictograms
def token(c, cx, cy, i, r=34, a=1.0, label=True):
    c.circle(cx, cy, r + 4, fill=WHITE, a=a)
    c.circle(cx, cy, r, fill=TOKENS[i % len(TOKENS)], a=a)
    if label:
        c.text(cx, cy + 1, str(i), size=r * 0.95, color=WHITE, a=a, kind="B")


def tester(c, cx, cy, a=1.0, scale=1.0, color=INK):
    s = scale
    c.circle(cx, cy - 58 * s, 30 * s, fill=color, a=a)
    c.d.pieslice([(cx - 62 * s) * S, (cy - 18 * s) * S, (cx + 62 * s) * S, (cy + 106 * s) * S], 180, 360,
                 fill=Canvas.col(color, a))
    c.circle(cx + 46 * s, cy - 70 * s, 16 * s, outline=ORANGE, width=6 * s, a=a)
    c.line([(cx + 57 * s, cy - 58 * s), (cx + 74 * s, cy - 40 * s)], ORANGE, 7 * s, a)


def source_box(c, cx, cy, a=1.0, title="source", secret=True):
    c.rect(cx - 170, cy - 120, 340, 240, fill=INK, r=28, a=a)
    c.rect(cx - 150, cy - 100, 300, 200, fill=(52, 66, 86), r=20, a=a)
    c.text(cx, cy + 150, title, size=34, color=MUTED, a=a, kind="M")
    if secret:
        c.text(cx, cy, "?", size=120, color=ORANGE, a=a, kind="B")


def machine(c, cx, cy, m=2, a=1.0, lit=None, title="machine", w=300, dh=78):
    h = m * dh + (m + 1) * 18 + 40
    c.rect(cx - w / 2, cy - h / 2, w, h, fill=PANEL, outline=INK, width=4, r=26, a=a)
    c.text(cx, cy + h / 2 + 34, title, size=34, color=MUTED, a=a, kind="M")
    pos = []
    for j in range(m):
        y = cy - h / 2 + 38 + j * (dh + 18)
        on = lit is not None and lit.get(j, 0) > 0
        glow = lit.get(j, 0) if lit else 0
        c.rect(cx - w / 2 + 24, y, w - 48, dh, fill=mix(WHITE, DRAWER[j % 2], 0.25 * glow) if on else WHITE,
               outline=DRAWER[j % 2], width=4, r=14, a=a)
        c.rect(cx + w / 2 - 24 - 80, y + dh - 22, 48, 10, fill=DRAWER[j % 2], r=5, a=a)
        c.text(cx - w / 2 + 46, y + 26, f"tiroir {j}", size=22, color=DRAWER[j % 2], a=a, anchor="lm", kind="M")
        pos.append((cx + 40, y + dh / 2 + 6))
    return pos


# ---------------------------------------------------------------- scenes
class Scene:
    title = ""
    dur = 10.0
    captions = []  # (start, end, text)

    def draw(self, c, t):
        raise NotImplementedError


class Title(Scene):
    dur = 6.0
    captions = []

    def draw(self, c, t):
        a = win(t, 0.2, self.dur - 0.2, 0.8)
        c.text(W / 2, 400, "Imiter un secret", size=96, a=a, kind="B")
        c.text(W / 2, 510, "avec une mémoire limitée", size=96, color=TEAL, a=a, kind="B")
        c.text(W / 2, 640, "Mémoire finie et simulation causale — en 3 minutes, sans paroles",
               size=38, color=MUTED, a=a * prog(t, 0.8, 1.8))
        for i in range(6):
            token(c, W / 2 - 250 + i * 100, 790 + 12 * math.sin(2 * t + i), i, r=26, a=a * prog(t, 1 + 0.15 * i, 1.6 + 0.15 * i))


class Secret(Scene):
    title = "Le secret"
    dur = 20.0
    captions = [(0.3, 9.6, "Une source garde un secret : une étiquette parmi n."),
                (10.0, 19.7, "À chaque question, elle répond toujours juste.")]

    def draw(self, c, t):
        bx, by, tx, ty = 620, 560, 1380, 580
        source_box(c, bx, by, a=prog(t, 0.2, 1.0), secret=t > 5.0)
        tester(c, tx, ty, a=prog(t, 0.8, 1.6), scale=1.3)
        c.text(tx, ty + 130, "testeur", size=34, color=MUTED, a=prog(t, 0.8, 1.6), kind="M")
        chosen = 3
        for i in range(6):
            x0, y0 = 370 + i * 100, 230
            a = prog(t, 0.5 + 0.15 * i, 1.1 + 0.15 * i)
            if i == chosen:
                u = prog(t, 3.0, 5.0)
                x, y = lerp(x0, bx, u), lerp(y0, by, u)
                token(c, x, y, i, a=a * (1 - prog(t, 4.6, 5.0)))
            else:
                token(c, x0, y0, i, a=a * (1 - 0.6 * prog(t, 3.0, 4.0)))
        c.text(620, 160, "n = 6 étiquettes possibles", size=32, color=MUTED, a=prog(t, 1.4, 2.2))
        for k in range(3):
            t0 = 10.4 + 3.0 * k
            q = prog(t, t0, t0 + 0.9)
            a = 1 - prog(t, t0 + 2.7, t0 + 3.0) if k < 2 else 1.0
            c.arrow(tx - 120, by - 60, bx + 190, by - 60, ORANGE, 6, a=a * (q > 0), u=q)
            c.text((tx + bx) / 2 + 35, by - 95, f"question {k + 1}", size=30, color=ORANGE, a=a * q, kind="M")
            r = prog(t, t0 + 1.0, t0 + 1.9)
            c.arrow(bx + 190, by + 50, tx - 120, by + 50, TEAL, 6, a=a * (r > 0), u=r)
            if r > 0:
                token(c, lerp(bx + 190, tx - 150, r), by + 50 + 2 * (1 - r), chosen, r=26, a=a)
            c.check(tx + 140, ty - 160 + 0, 70, a=a * prog(t, t0 + 1.9, t0 + 2.2), u=prog(t, t0 + 1.9, t0 + 2.4))


class Challenge(Scene):
    title = "Le défi"
    dur = 20.0
    captions = [(0.3, 6.6, "Peut-on l'imiter avec une machine à mémoire limitée ?"),
                (7.0, 13.1, "Elle lit l'étiquette une seule fois, puis n'a que m tiroirs."),
                (13.5, 19.7, "3 étiquettes pour 2 tiroirs : impossible de tout retenir.")]

    def draw(self, c, t):
        mx, my = 1180, 520
        a0 = prog(t, 0.3, 1.2)
        lit = {1: prog(t, 9.6, 10.2) * (1 - prog(t, 13.0, 13.5))}
        pos = machine(c, mx, my, 2, a=a0, lit=lit, w=460, dh=110)
        gx = 700
        c.rect(gx - 18, my - 150, 36, 300, fill=INK, r=10, a=a0)
        c.text(gx, my - 185, "lecture unique", size=30, color=INK, a=a0, kind="M")
        closed = prog(t, 10.4, 11.0)
        c.rect(gx - 50, my - 20, 100, 40, fill=mix(GREEN, RED, closed), r=12, a=a0 * prog(t, 7.0, 7.6))
        c.text(gx, my, "fermé" if closed > 0.5 else "ouvert", size=24, color=WHITE, a=a0 * prog(t, 7.0, 7.6), kind="B")
        u = prog(t, 7.6, 9.6)
        if 7.6 <= t < 10.4:
            token(c, lerp(380, pos[1][0], u), lerp(my, pos[1][1], u), 1, a=1 - prog(t, 9.8, 10.4))
        # pigeonhole: three tokens into two drawers
        if t >= 13.4:
            tgt = [(pos[0][0] - 60, pos[0][1]), (pos[1][0] - 60, pos[1][1]), (pos[1][0] + 60, pos[1][1])]
            for i in range(3):
                q = prog(t, 13.6 + 0.6 * i, 14.6 + 0.6 * i)
                sx, sy = 380, 300 + 140 * i
                wob = 8 * math.sin(14 * t) * prog(t, 16.0, 16.5) if i >= 1 else 0
                token(c, lerp(sx, tgt[i][0], q) + wob, lerp(sy, tgt[i][1], q), i, r=30)
            c.text(mx + 290, pos[1][1], "?", size=80, color=RED, a=prog(t, 16.0, 16.6), kind="B")
            c.text(mx, 860, "deux étiquettes partagent un tiroir", size=32, color=RED, a=prog(t, 16.4, 17.0), kind="M")


class Game(Scene):
    title = "Le jeu"
    dur = 20.0
    captions = [(0.3, 6.9, "Un testeur pose T questions et s'adapte à chaque réponse."),
                (7.3, 13.4, "Une seule machine, fixée d'avance, face à tous les testeurs."),
                (13.8, 19.7, "Erreur ε : l'écart entre les réponses imitées et les vraies.")]

    def draw(self, c, t):
        a1 = 1 - prog(t, 6.6, 7.1)
        if a1 > 0:
            for k in range(3):
                x = 420 + k * 380
                q = prog(t, 0.8 + 1.6 * k, 2.2 + 1.6 * k)
                c.text(x, 250, f"tour {k + 1}", size=36, a=a1 * q, kind="B")
                c.rect(x - 140, 300, 280, 380, fill=PANEL, r=24, a=a1 * q)
                c.arrow(x - 50, 340, x - 50, 600, ORANGE, 7, a=a1 * q, u=prog(t, 1.0 + 1.6 * k, 1.6 + 1.6 * k))
                c.text(x - 50, 640, "action", size=28, color=ORANGE, a=a1 * q, kind="M")
                c.arrow(x + 55, 600, x + 55, 340, TEAL, 7, a=a1 * q, u=prog(t, 1.6 + 1.6 * k, 2.2 + 1.6 * k))
                c.text(x + 55, 640, "réponse", size=28, color=TEAL, a=a1 * q, kind="M")
            c.text(W / 2 - 80, 760, "l'action vient toujours avant la réponse", size=32, color=MUTED, a=a1 * prog(t, 5.0, 5.6))
            # adaptive tree
            rx, ry = 1560, 300
            for lvl in range(3):
                n = 2 ** lvl
                for j in range(n):
                    x = rx + (j - (n - 1) / 2) * (220 / (lvl + 1))
                    y = ry + lvl * 150
                    qa = prog(t, 1.2 + 1.5 * lvl, 2.0 + 1.5 * lvl)
                    c.circle(x, y, 16, fill=INK, a=a1 * qa)
                    if lvl < 2:
                        for d in (-1, 1):
                            x2 = rx + (2 * j + (d + 1) / 2 - (2 * n - 1) / 2) * (220 / (lvl + 2))
                            c.line([(x, y), (x2, y + 150)], TEAL if d < 0 else ORANGE, 4,
                                   a=a1 * prog(t, 2.0 + 1.5 * lvl, 2.8 + 1.5 * lvl))
            c.text(rx, 760, "stratégie adaptative", size=30, color=MUTED, a=a1 * prog(t, 2.0, 2.6), kind="M")
        a2 = win(t, 7.0, 13.6)
        if a2 > 0:
            machine(c, W / 2, 520, 2, a=a2)
            for k in range(8):
                x = W / 2 + (-1) ** k * (480 + 90 * (k // 2 % 2))
                y = 250 + (k // 2) * 150
                tester(c, x, y + 30, a=a2 * prog(t, 7.6 + 0.3 * k, 8.2 + 0.3 * k), scale=0.7)
            c.text(W / 2, 860, "même machine pour toutes les étiquettes et tous les testeurs", size=32, color=MUTED,
                   a=a2 * prog(t, 10, 10.6), kind="M")
        a3 = win(t, 13.6, self.dur + 1)
        if a3 > 0:
            vals = [0.25, 0.25, 0.25, 0.25, 0, 0]
            imit = [0.30, 0.18, 0.22, 0.12, 0.10, 0.08]
            base, x0 = 720, 470
            c.text(x0 + 240, 280, "vraies réponses", size=34, color=TEAL, a=a3, kind="M")
            c.text(x0 + 840, 280, "réponses imitées", size=34, color=ORANGE, a=a3, kind="M")
            for i in range(6):
                u = prog(t, 14.0 + 0.1 * i, 15.0 + 0.1 * i)
                h1, h2 = 1100 * vals[i] * u, 1100 * imit[i] * u
                c.rect(x0 + i * 80, base - h1, 60, h1, fill=TEAL, r=6, a=a3)
                c.rect(x0 + 600 + i * 80, base - h2, 60, h2, fill=ORANGE, r=6, a=a3)
            c.line([(x0 - 20, base), (x0 + 480, base)], INK, 3, a3)
            c.line([(x0 + 580, base), (x0 + 1080, base)], INK, 3, a3)
            c.text(W / 2, 820, "ε = distance de variation totale  (0 = indiscernable, 1 = tout faux)",
                   size=34, color=INK, a=a3 * prog(t, 15.5, 16.2), kind="X")


class KeyIdea(Scene):
    title = "L'idée clé"
    dur = 28.0
    captions = [(0.3, 8.0, "L'astuce : à chaque étiquette, un « mot » de tiroirs dans le temps."),
                (8.4, 15.1, "À chaque tour, un tiroir contient un groupe d'étiquettes possibles."),
                (15.5, 22.1, "Suivons l'étiquette 0 : ½ × ½ × 1 = 1/4."),
                (22.5, 27.7, "Chaque étiquette a 1/4 de chances : c'est optimal, l'erreur vaut 3/4.")]
    words = {0: (1, 1, 0), 1: (1, 0, 1), 2: (0, 1, 1)}

    def groups(self, k):
        g = {0: [], 1: []}
        for i, w in self.words.items():
            g[w[k]].append(i)
        return g

    def draw(self, c, t):
        # word table (left)
        tx, ty = 230, 290
        c.text(tx + 170, ty - 70, "mots de tiroirs", size=34, color=MUTED, a=prog(t, 0.5, 1.2), kind="M")
        for k in range(3):
            c.text(tx + 150 + k * 110, ty - 20, f"t={k + 1}", size=30, color=MUTED, a=prog(t, 0.6, 1.2), kind="M")
        for i in range(3):
            y = ty + 50 + i * 120
            a = prog(t, 1.0 + 0.8 * i, 1.6 + 0.8 * i)
            hi = 1.0 if i == 0 else 1 - 0.65 * prog(t, 15.5, 16.2) * (1 - prog(t, 22.4, 23.0))
            token(c, tx, y, i, a=a * hi)
            for k, d in enumerate(self.words[i]):
                c.rect(tx + 105 + k * 110, y - 40, 90, 80, fill=DRAWER[d], r=14, a=a * hi)
                c.text(tx + 150 + k * 110, y, str(d), size=42, color=WHITE, a=a * hi, kind="B")
        # groups per round (right)
        gx = 900
        for k in range(3):
            a = prog(t, 8.8 + 1.6 * k, 9.6 + 1.6 * k)
            x = gx + k * 320
            c.text(x + 130, 230, f"tour {k + 1}", size=34, a=a, kind="B")
            g = self.groups(k)
            for d in (1, 0):
                y = 280 if d == 1 else 500
                follow = prog(t, 16.0 + 2.0 * k, 16.6 + 2.0 * k) * (1 - prog(t, 22.4, 23.0))
                has0 = 0 in g[d]
                c.rect(x, y, 260, 190, fill=WHITE, outline=DRAWER[d], width=6 if (follow and has0) else 4, r=20, a=a)
                if follow and has0:
                    c.rect(x - 8, y - 8, 276, 206, outline=ORANGE, width=6, r=26, a=a * follow)
                c.text(x + 20, y + 28, f"tiroir {d}", size=26, color=DRAWER[d], a=a, anchor="lm", kind="M")
                for j, i in enumerate(g[d]):
                    token(c, x + 130 + (j - (len(g[d]) - 1) / 2) * 80, y + 110, i, r=30, a=a)
                if follow and has0:
                    frac = "½" if len(g[d]) == 2 else "1"
                    c.circle(x + 222, y + 36, 34, fill=ORANGE, a=follow)
                    c.text(x + 222, y + 38, frac, size=40, color=WHITE, a=follow, kind="XB")
        # product
        pa = prog(t, 21.0, 21.8) * (1 - prog(t, 22.4, 23.0))
        c.text(1380, 820, "½ × ½ × 1 = 1/4", size=60, color=ORANGE, a=pa, kind="B")
        fa = prog(t, 22.8, 23.6)
        if fa > 0:
            c.rect(860, 740, 1040, 170, fill=INK, r=26, a=fa)
            c.text(1380, 795, "succès = 1/4    →    erreur ε = 1 − 1/4 = 3/4", size=44, color=WHITE, a=fa, kind="X")
            c.text(1380, 860, "en général :  ε = 1 − M^(−T),  M calculé sur des tableaux d'entiers",
                   size=30, color=(200, 210, 220), a=fa * prog(t, 24.0, 24.6), kind="X")


class Rounding(Scene):
    title = "Quand ça tombe juste"
    dur = 26.0
    captions = [(0.3, 7.1, "Si n est un multiple de m, le partage est parfait."),
                (7.5, 13.1, "Sinon il faut arrondir, et l'arrondi peut coûter."),
                (13.5, 25.7, "Un test de divisibilité dit exactement quand on atteint l'idéal.")]

    def draw(self, c, t):
        a1 = 1 - prog(t, 6.8, 7.3)
        if a1 > 0:
            pos = machine(c, 1250, 500, 3, a=a1, title="m = 3 tiroirs", dh=88)
            for i in range(6):
                q = prog(t, 1.0 + 0.4 * i, 2.0 + 0.4 * i)
                tx, ty = pos[i // 2][0] + (-55 if i % 2 == 0 else 55), pos[i // 2][1]
                token(c, lerp(420, tx, q), lerp(250 + 100 * i, ty, q), i, r=28, a=a1)
            c.text(560, 860, "n = 6 = 3 × 2   →   succès = (1/2)^T", size=44, color=GREEN, a=a1 * prog(t, 4.0, 4.8), kind="X")
        a2 = win(t, 7.1, 13.4)
        if a2 > 0:
            base = 760
            hl, hm = 360, 360 + 70 * prog(t, 9.0, 10.5)
            c.rect(560, base - hl, 220, hl, fill=TEAL, r=10, a=a2)
            c.rect(1140, base - hm, 220, hm, fill=ORANGE, r=10, a=a2)
            c.text(670, base + 50, "idéal (fractions permises)", size=32, color=TEAL, a=a2, kind="M")
            c.text(1250, base + 50, "réel (nombres entiers)", size=32, color=ORANGE, a=a2, kind="M")
            c.text(670, base - hl - 40, "λ", size=50, color=TEAL, a=a2, kind="X")
            c.text(1250, base - hm - 40, "M", size=50, color=ORANGE, a=a2, kind="B")
            c.line([(800, base - hl), (1120, base - hl)], MUTED, 3, a2 * prog(t, 10.5, 11.0))
            c.text(960, base - (hl + hm) / 2, "écart", size=36, color=RED, a=a2 * prog(t, 10.8, 11.4), kind="M")
        a3 = prog(t, 13.4, 14.2)
        if a3 > 0:
            for k, (n, ok) in enumerate([(9, True), (11, False)]):
                x = 300 + k * 700
                q = prog(t, 14.0 + 3.0 * k, 15.0 + 3.0 * k)
                c.rect(x, 230, 620, 560, fill=WHITE, outline=GREEN if ok else RED, width=5, r=26, a=q)
                c.text(x + 310, 300, f"n = {n} étiquettes", size=48, a=q, kind="B")
                c.text(x + 310, 365, "m = 2 tiroirs, T = 3 tours", size=32, color=MUTED, a=q, kind="M")
                if ok:
                    c.text(x + 310, 470, "3 | 3   et   3 | 6", size=46, a=q, kind="X")
                    c.check(x + 310, 590, 110, a=q, u=prog(t, 15.2, 16.0))
                    c.text(x + 310, 710, "l'idéal est atteint : M = λ", size=36, color=GREEN, a=prog(t, 15.6, 16.4), kind="X")
                else:
                    c.text(x + 310, 470, "3 ∤ 4   et   3 ∤ 8", size=46, a=q, kind="X")
                    c.cross(x + 310, 590, 110, a=prog(t, 18.2, 18.8))
                    c.text(x + 310, 690, "λ ≈ 5,5254  <  M ≈ 5,5256", size=36, color=RED, a=prog(t, 19.0, 19.8), kind="X")
                    c.text(x + 310, 740, "un petit écart reste", size=30, color=RED, a=prog(t, 19.4, 20.2), kind="M")
            c.text(W / 2, 860, "le test vaut pour tous les tableaux d'entiers, sans calcul approché",
                   size=32, color=MUTED, a=prog(t, 21.0, 21.8), kind="M")


class Theory(Scene):
    title = "Ce que dit la théorie"
    dur = 26.0
    captions = [(0.3, 8.0, "Quand le nombre d'étiquettes grandit, l'écart fond comme 1/q³."),
                (8.4, 15.6, "Sa valeur exacte vient d'une énergie de ressorts sur un graphe."),
                (16.0, 21.6, "Exemple : 16 tiroirs, 3 tours, constante = (2025/524288) × E*."),
                (22.0, 25.7, "E* ≈ 3,0081 : solution d'une équation de degré 6, pas moins.")]

    def draw(self, c, t):
        a1 = 1 - prog(t, 8.0, 8.5)
        if a1 > 0:
            ox, oy, pw, ph = 420, 760, 1100, 480
            c.line([(ox, oy), (ox + pw, oy)], INK, 4, a1)
            c.line([(ox, oy), (ox, oy - ph)], INK, 4, a1)
            c.text(ox + pw, oy + 40, "q (taille)", size=30, color=MUTED, a=a1, anchor="rm", kind="M")
            c.text(ox - 20, oy - ph - 30, "écart M − λ", size=30, color=MUTED, a=a1, anchor="lm", kind="M")
            u = prog(t, 1.0, 5.0)
            pts = []
            for i in range(int(200 * u) + 1):
                x = 1 + 9 * i / 200
                pts.append((ox + (x - 1) / 9 * pw, oy - ph * 0.9 / x ** 3))
            if len(pts) > 1:
                c.line(pts, ORANGE, 6, a1)
            c.text(ox + pw * 0.55, oy - ph * 0.55, "≈ C / q³", size=60, color=ORANGE, a=a1 * prog(t, 4.5, 5.2), kind="X")
            c.text(ox + pw - 10, oy - ph + 10, "schéma", size=26, color=MUTED, a=a1, anchor="rm", kind="R")
        a2 = win(t, 8.2, 16.0)
        if a2 > 0:
            nodes = [(760, 340), (980, 270), (1200, 360), (700, 580), (950, 520), (1180, 600), (1380, 470)]
            edges = [(0, 1), (1, 2), (0, 3), (1, 4), (2, 5), (3, 4), (4, 5), (2, 6), (5, 6), (0, 4), (4, 2)]
            damp = math.exp(-0.6 * max(0, t - 9.0))
            P = [(x + 30 * damp * math.sin(3 * t + i), y + 30 * damp * math.cos(2.5 * t + 2 * i)) for i, (x, y) in enumerate(nodes)]
            for i, j in edges:
                (x1, y1), (x2, y2) = P[i], P[j]
                n = 10
                pts = []
                for s in range(n + 1):
                    u = s / n
                    off = 10 * (1 if s % 2 else -1) if 0 < s < n else 0
                    dx, dy = x2 - x1, y2 - y1
                    L = math.hypot(dx, dy) or 1
                    pts.append((x1 + u * dx - off * dy / L, y1 + u * dy + off * dx / L))
                c.line(pts, MUTED, 3, a2)
            for i, (x, y) in enumerate(P):
                c.circle(x, y, 26, fill=TOKENS[i % 6], a=a2)
            c.text(W / 2 + 60, 790, "énergie minimale du réseau  →  constante C", size=36, color=INK,
                   a=a2 * prog(t, 11.0, 11.8), kind="M")
        a3 = prog(t, 16.0, 16.8)
        if a3 > 0:
            c.rect(360, 300, 1200, 220, fill=INK, r=26, a=a3)
            c.text(W / 2, 370, "m = 16 tiroirs, T = 3 tours, r = 10", size=40, color=WHITE, a=a3, kind="M")
            c.text(W / 2, 450, "q³ (M − λ)  →  C = (2025 / 524288) × E*", size=50, color=WHITE, a=a3, kind="X")
            a4 = prog(t, 22.0, 22.8)
            c.text(W / 2, 640, "E* ≈ 3,008137596…", size=64, color=ORANGE, a=a4, kind="X")
            c.text(W / 2, 740, "racine d'un polynôme irréductible de degré 6", size=40, color=INK, a=prog(t, 22.6, 23.4), kind="M")


class Practice(Scene):
    title = "À quoi ça sert"
    dur = 22.0
    captions = [(0.3, 7.1, "Exemple : 12 étiquettes, 3 tours, erreur au plus 1/2."),
                (7.5, 14.1, "Il faut 10 tiroirs, et une mémoire qui se met à jour."),
                (14.5, 21.7, "Une mémoire figée n'atteindrait qu'un succès de 1/8.")]

    def draw(self, c, t):
        ox, oy, ph = 520, 780, 900
        a = prog(t, 0.6, 1.4)
        c.line([(ox - 40, oy), (ox + 1000, oy)], INK, 4, a)
        c.text(ox - 60, oy - ph / 2 - 30, "succès", size=30, color=MUTED, a=a, anchor="rm", kind="M")
        thr = oy - ph / 2
        c.line([(ox - 40, thr), (ox + 1000, thr)], GREEN, 3, a * prog(t, 2.0, 3.0))
        c.text(ox + 1010, thr, "objectif ≥ 1/2", size=30, color=GREEN, a=a * prog(t, 2.5, 3.2), anchor="lm", kind="X")
        bars = [("9 tiroirs", "mémoire mobile", Fraction(1, 3), RED, 4.0),
                ("10 tiroirs", "mémoire mobile", Fraction(1, 2), GREEN, 7.6),
                ("10 tiroirs", "mémoire figée", Fraction(1, 8), MUTED, 14.6)]
        for k, (lab, kind, val, col, t0) in enumerate(bars):
            x = ox + 60 + k * 320
            u = prog(t, t0, t0 + 1.2)
            h = ph * float(val) * u
            c.rect(x, oy - h, 200, h, fill=col, r=10, a=prog(t, t0, t0 + 0.3))
            c.text(x + 100, oy - h - 40, f"{val.numerator}/{val.denominator}", size=48, color=col,
                   a=prog(t, t0 + 1.0, t0 + 1.5), kind="B")
            c.text(x + 100, oy + 40, lab, size=32, a=prog(t, t0, t0 + 0.6), kind="B")
            c.text(x + 100, oy + 80, kind, size=26, color=MUTED, a=prog(t, t0, t0 + 0.6), kind="M")


class Trust(Scene):
    title = "Comment on sait"
    dur = 20.0
    captions = [(0.3, 5.3, "Comment sait-on que c'est vrai ?"),
                (5.7, 12.1, "Une revue indépendante n'a trouvé aucune erreur mathématique."),
                (12.5, 19.7, "La nouveauté, elle, reste à établir par les pairs.")]

    def draw(self, c, t):
        badges = [("Preuve écrite", "raisonnement pas à pas", TEAL),
                  ("Calcul exact", "fractions, sans arrondi", ORANGE),
                  ("Vérifié par ordinateur", "assistant de preuve Lean", PURPLE)]
        for k, (h, sub, col) in enumerate(badges):
            q = prog(t, 1.0 + 1.0 * k, 1.8 + 1.0 * k)
            x = 330 + k * 440
            c.circle(x + 130, 400, 110, fill=col, a=q)
            c.check(x + 130, 405, 110, color=WHITE, a=q, u=prog(t, 1.4 + 1.0 * k, 2.2 + 1.0 * k))
            c.text(x + 130, 570, h, size=38, a=q, kind="B")
            c.text(x + 130, 620, sub, size=28, color=MUTED, a=q, kind="M")
        c.text(W / 2, 730, "3 144 énoncés vérifiés par Lean · 262 affirmations cataloguées",
               size=34, color=INK, a=prog(t, 5.0, 5.8), kind="M")
        c.text(W / 2, 800, "revue locale, octobre 2026 · travail non publié", size=30, color=MUTED, a=prog(t, 12.6, 13.4), kind="M")


class End(Scene):
    dur = 8.0
    captions = []

    def draw(self, c, t):
        a = win(t, 0.2, self.dur - 0.1, 0.8)
        c.text(W / 2, 360, "À retenir", size=70, color=TEAL, a=a, kind="B")
        lines = ["Imiter un secret coûte de la mémoire.",
                 "Le coût exact se lit sur des tableaux d'entiers.",
                 "L'arrondi laisse un écart minuscule… mais exact."]
        for i, s in enumerate(lines):
            c.text(W / 2, 480 + 80 * i, s, size=44, a=a * prog(t, 0.6 + 0.5 * i, 1.2 + 0.5 * i), kind="M")
        c.text(W / 2, 820, "« Finite Memory and Causal Simulation of a Labelled Source », version 0.2 locale",
               size=28, color=MUTED, a=a * prog(t, 2.5, 3.2))


SCENES = [Title(), Secret(), Challenge(), Game(), KeyIdea(), Rounding(), Theory(), Practice(), Trust(), End()]
TOTAL = sum(s.dur for s in SCENES)


def locate(T):
    acc = 0.0
    for idx, sc in enumerate(SCENES):
        if T < acc + sc.dur or idx == len(SCENES) - 1:
            return idx, sc, T - acc
        acc += sc.dur


def render_frame(T):
    idx, sc, t = locate(T)
    c = Canvas()
    # global fade between scenes
    sc.draw(c, t)
    if sc.title:
        a = prog(t, 0.0, 0.6)
        label = f"{idx} · {sc.title}"
        w = c.text_width(label, 30, "B") + 48
        c.rect(60, 50, w, 58, fill=INK, r=29, a=a)
        c.text(60 + w / 2, 79, label, size=30, color=WHITE, a=a, kind="B")
    for a0, b0, txt in sc.captions:
        a = win(t, a0, b0, 0.4)
        if a > 0:
            tw = c.text_width(txt, 44, "M")
            c.rect(W / 2 - tw / 2 - 36, 935, tw + 72, 84, fill=WHITE, r=42, a=a)
            c.text(W / 2, 977, txt, size=44, color=INK, a=a, kind="M")
    # progress bar
    c.rect(0, H - 8, W * T / TOTAL, 8, fill=TEAL, r=0, a=1)
    img = c.final()
    # cross-fade to background at scene boundaries
    edge = min(t, sc.dur - t)
    if edge < 0.25:
        img = Image.blend(Image.new("RGB", (W, H), BG), img, clamp(edge / 0.25) * 0.85 + 0.15)
    return img


def render_range(args):
    f0, f1, path = args
    cmd = ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
           "-pix_fmt", "yuv420p", path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(render_frame(f / FPS).tobytes())
    p.stdin.close()
    return p.wait()


def main():
    mode = sys.argv[1]
    if mode == "still":
        idx, t, out = int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        T = sum(s.dur for s in SCENES[:idx]) + t
        render_frame(T).save(out)
    elif mode == "storyboard":
        out = sys.argv[2]
        os.makedirs(out, exist_ok=True)
        picks = [(0, 3.0), (1, 15.2), (2, 17.5), (3, 18.0), (4, 21.6), (5, 21.0), (6, 24.5), (7, 20.0), (8, 15.0), (9, 5.0)]
        thumbs = []
        for idx, t in picks:
            T = sum(s.dur for s in SCENES[:idx]) + t
            im = render_frame(T)
            path = os.path.join(out, f"scene_{idx:02d}.png")
            im.save(path)
            thumbs.append(im.resize((640, 360), Image.LANCZOS))
        sheet = Image.new("RGB", (2 * 640 + 30, 5 * 360 + 60), (200, 200, 200))
        for k, th in enumerate(thumbs):
            sheet.paste(th, (10 + (k % 2) * 650, 10 + (k // 2) * 370))
        sheet.save(os.path.join(out, "contact_sheet.png"))
        print(f"total duration {TOTAL:.1f} s")
    elif mode == "render":
        from multiprocessing import Pool
        out = sys.argv[2]
        workers = int(sys.argv[sys.argv.index("--workers") + 1]) if "--workers" in sys.argv else 4
        workers = min(workers, 4)
        nf = int(round(TOTAL * FPS))
        tmp = tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(out)))
        bounds = [round(nf * k / workers) for k in range(workers + 1)]
        parts = [(bounds[k], bounds[k + 1], os.path.join(tmp, f"part{k}.mp4")) for k in range(workers)]
        with Pool(workers) as pool:
            codes = pool.map(render_range, parts)
        assert all(c == 0 for c in codes), codes
        lst = os.path.join(tmp, "list.txt")
        with open(lst, "w") as fh:
            fh.writelines(f"file '{p[2]}'\n" for p in parts)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                        "-c", "copy", "-movflags", "+faststart", out], check=True)
        for p in parts:
            os.remove(p[2])
        os.remove(lst)
        os.rmdir(tmp)
        print(f"wrote {out}: {nf} frames, {TOTAL:.1f} s")


if __name__ == "__main__":
    main()
