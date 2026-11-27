#!/usr/bin/env python3
"""One picture that sums up the world's news on Friday 27 November 2026.

A single-page broadsheet drawn entirely by this program: a big dated
masthead, a strip of key numbers, three large feature cards, eight
smaller cards, a world map dotted with the places the news happened,
and a two-column digest. Thirty-five stories in all, from every region.

Everything here is built from the Python standard library alone --
os, struct, zlib and math -- so it runs anywhere with no installs, no
network and no files besides this one. The picture is deterministic:
run it twice and the bytes come out identical.

Usage:  python3 -P -s main.py

The PNG lands in $MAKEFUN_OUTPUT_DIR/entry.png when that variable is
set, otherwise in /output/entry.png when /output exists, otherwise in
./output/entry.png. It never writes next to the script itself.
"""
import math
import os
import struct
import zlib

PAGE_W, PAGE_H = 1024, 1024

# --- Palette (an ivory broadsheet with navy and gold) ---
paper = (250, 247, 240)
navy = (16, 30, 51)
navy2 = (28, 48, 78)
gold = (198, 158, 54)
sea = (220, 232, 240)
land = (216, 205, 178)
coast = (120, 110, 85)
ink = (24, 28, 38)
grey = (90, 92, 98)
white = (255, 255, 255)
red = (176, 58, 44)       # Americas
blue = (31, 78, 121)      # Europe
orange = (200, 110, 30)   # Middle East
purple = (110, 70, 140)   # Asia-Pacific
green = (40, 130, 70)     # Africa
teal = (0, 120, 110)      # Oceania
slate = (90, 92, 98)      # World
sky = (90, 110, 180)
amber = (180, 120, 30)

REGION_FILL = {
    "WORLD": slate, "EUROPE": blue, "AMERICAS": red,
    "MIDDLE EAST": orange, "ASIA-PACIFIC": purple,
    "AFRICA": green, "OCEANIA": teal,
}

# --- Hand-built 5x7 pixel typeface ---
# Each letter is seven rows of five dots; "1" means ink, "0" means blank.
# Rows run top to bottom, dots run left to right.
GLYPHS = {
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    "a": ("00000", "00000", "01110", "00001", "01111", "10001", "01111"),
    "b": ("10000", "10000", "11110", "10001", "10001", "10001", "11110"),
    "c": ("00000", "00000", "01110", "10000", "10000", "10001", "01110"),
    "d": ("00001", "00001", "01111", "10001", "10001", "10001", "01111"),
    "e": ("00000", "00000", "01110", "10001", "11111", "10000", "01110"),
    "f": ("00110", "01001", "01000", "11110", "01000", "01000", "01000"),
    "g": ("00000", "01111", "10001", "10001", "01111", "00001", "01110"),
    "h": ("10000", "10000", "11110", "10001", "10001", "10001", "10001"),
    "i": ("00100", "00000", "01100", "00100", "00100", "00100", "01110"),
    "j": ("00010", "00000", "00110", "00010", "00010", "00010", "10010"),
    "k": ("10000", "10000", "10010", "10100", "11000", "10100", "10010"),
    "l": ("01100", "00100", "00100", "00100", "00100", "00100", "01110"),
    "m": ("00000", "00000", "11010", "10101", "10101", "10101", "10101"),
    "n": ("00000", "00000", "11110", "10001", "10001", "10001", "10001"),
    "o": ("00000", "00000", "01110", "10001", "10001", "10001", "01110"),
    "p": ("00000", "00000", "11110", "10001", "10001", "11110", "10000"),
    "q": ("00000", "00000", "01111", "10001", "10001", "01111", "00001"),
    "r": ("00000", "00000", "10110", "11001", "10000", "10000", "10000"),
    "s": ("00000", "00000", "01111", "10000", "01110", "00001", "11110"),
    "t": ("01000", "01000", "11100", "01000", "01000", "01000", "00110"),
    "u": ("00000", "00000", "10001", "10001", "10001", "10011", "01101"),
    "v": ("00000", "00000", "10001", "10001", "10001", "01010", "00100"),
    "w": ("00000", "00000", "10001", "10001", "10101", "10101", "01010"),
    "x": ("00000", "00000", "10001", "01010", "00100", "01010", "10001"),
    "y": ("00000", "00000", "10001", "10001", "01111", "00001", "01110"),
    "z": ("00000", "00000", "11111", "00010", "00100", "01000", "11111"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ";": ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '"': ("01010", "01010", "00000", "00000", "00000", "00000", "00000"),
    "-": ("00000", "00000", "00000", "11111", "00000", "00000", "00000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "#": ("01010", "01010", "11111", "01010", "11111", "01010", "01010"),
    "@": ("01110", "10001", "10111", "10101", "10110", "10000", "01110"),
    "$": ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    "*": ("00000", "00100", "10101", "01110", "10101", "00100", "00000"),
    "\u2022": ("00000", "00000", "01100", "01100", "01100", "00000", "00000"),
    "\u00b7": ("00000", "00000", "00000", "01100", "01100", "00000", "00000"),
    "[": ("01110", "01000", "01000", "01000", "01000", "01000", "01110"),
    "]": ("01110", "00010", "00010", "00010", "00010", "00010", "01110"),
    "_": ("00000", "00000", "00000", "00000", "00000", "00000", "11111"),
}

# Anything not in the table prints as a question mark.
FALLBACK = GLYPHS["?"]


class Sheet:
    """A flat RGB picture held in memory, with the few shapes this
    broadsheet needs: rectangles, lines, discs, polygons and text."""

    def __init__(self, width, height, background):
        self.width = width
        self.height = height
        # One long byte string: three bytes per dot, row after row.
        self.pixels = bytearray(bytes(background) * (width * height))

    def paint(self, x, y, w, h, colour):
        """Fill a solid rectangle, clipped to the sheet."""
        if w <= 0 or h <= 0:
            return
        left = max(0, x)
        top = max(0, y)
        right = min(self.width, x + w)
        bottom = min(self.height, y + h)
        if right <= left or bottom <= top:
            return
        stripe = bytes(colour) * (right - left)
        buf = self.pixels
        span = self.width
        for yy in range(top, bottom):
            start = (yy * span + left) * 3
            buf[start:start + len(stripe)] = stripe

    def dot(self, x, y, colour):
        """Colour a single dot, ignoring it when it falls outside."""
        if 0 <= x < self.width and 0 <= y < self.height:
            at = (y * self.width + x) * 3
            self.pixels[at] = colour[0]
            self.pixels[at + 1] = colour[1]
            self.pixels[at + 2] = colour[2]

    def stroke(self, x0, y0, x1, y1, colour, weight=1):
        """A straight line, walked one step at a time (Bresenham)."""
        across = abs(x1 - x0)
        down = -abs(y1 - y0)
        step_x = 1 if x0 < x1 else -1
        step_y = 1 if y0 < y1 else -1
        drift = across + down
        while True:
            if weight <= 1:
                self.dot(x0, y0, colour)
            else:
                half = weight // 2
                self.paint(x0 - half, y0 - half, weight, weight, colour)
            if x0 == x1 and y0 == y1:
                break
            twice = 2 * drift
            if twice >= down:
                drift += down
                x0 += step_x
            if twice <= across:
                drift += across
                y0 += step_y

    def frame(self, x, y, w, h, colour, weight=1):
        """Only the border of a rectangle."""
        self.paint(x, y, w, weight, colour)
        self.paint(x, y + h - weight, w, weight, colour)
        self.paint(x, y, weight, h, colour)
        self.paint(x + w - weight, y, weight, h, colour)

    def disc(self, cx, cy, radius, colour):
        """A filled circle, built row by row."""
        for dy in range(-radius, radius + 1):
            half = int(math.sqrt(radius * radius - dy * dy))
            self.paint(cx - half, cy + dy, 2 * half + 1, 1, colour)

    def ring(self, cx, cy, radius, colour):
        """Only the outline of a circle, dotted around in 3-degree steps."""
        for deg in range(0, 360, 3):
            rad = math.radians(deg)
            self.dot(int(cx + radius * math.cos(rad)),
                     int(cy + radius * math.sin(rad)), colour)

    def shape(self, corners, colour):
        """Fill a polygon by sweeping each row and pairing the edges
        the sweep line crosses."""
        if len(corners) < 3:
            return
        heights = [p[1] for p in corners]
        top = max(0, min(heights))
        bottom = min(self.height - 1, max(heights))
        count = len(corners)
        for y in range(top, bottom + 1):
            crossings = []
            for i in range(count):
                ax, ay = corners[i]
                bx, by = corners[(i + 1) % count]
                if (ay <= y < by) or (by <= y < ay):
                    if by != ay:
                        crossings.append(ax + (y - ay) * (bx - ax) / (by - ay))
            crossings.sort()
            for k in range(0, len(crossings) - 1, 2):
                left = int(crossings[k])
                right = int(crossings[k + 1])
                self.paint(left, y, right - left + 1, 1, colour)

    def edge(self, corners, colour):
        """Trace the outline of a polygon."""
        count = len(corners)
        for i in range(count):
            ax, ay = corners[i]
            bx, by = corners[(i + 1) % count]
            self.stroke(ax, ay, bx, by, colour)

    def measure(self, text, size):
        """How wide a string prints at a given scale."""
        if not text:
            return 0
        return len(text) * 6 * size - size

    def write(self, x, y, text, size, colour, align="left"):
        """Stamp a string with the pixel typeface. Returns the x where
        the next character would land."""
        if align == "center":
            x = x - self.measure(text, size) // 2
        elif align == "right":
            x = x - self.measure(text, size)
        pen = x
        for ch in text:
            glyph = GLYPHS.get(ch, FALLBACK)
            for row in range(7):
                bits = glyph[row]
                for col in range(5):
                    if bits[col] == "1":
                        if size == 1:
                            self.dot(pen + col, y + row, colour)
                        else:
                            self.paint(pen + col * size, y + row * size,
                                       size, size, colour)
            pen += 6 * size
        return pen


def fold(sheet, text, max_width, size):
    """Greedy word wrap: pack words onto lines that fit max_width."""
    words = text.split(" ")
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if sheet.measure(trial, size) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def save_png(sheet, path):
    """Encode the sheet as a plain PNG: no filtering, zlib level 9."""

    def blob(kind, payload):
        piece = struct.pack(">I", len(payload)) + kind + payload
        piece += struct.pack(">I", zlib.crc32(kind + payload) & 0xffffffff)
        return piece

    raw = bytearray()
    row_len = PAGE_W * 3
    for y in range(PAGE_H):
        raw.append(0)
        raw += sheet.pixels[y * row_len:(y + 1) * row_len]
    packed = zlib.compress(bytes(raw), 9)
    header = struct.pack(">IIBBBBB", PAGE_W, PAGE_H, 8, 2, 0, 0, 0)
    png = (b"\x89PNG\r\n\x1a\n" + blob(b"IHDR", header)
           + blob(b"IDAT", packed) + blob(b"IEND", b""))
    with open(path, "wb") as handle:
        handle.write(png)
    return len(png)


# --- World map (bottom-left panel) ---
MAP_X, MAP_Y, MAP_W, MAP_H = 16, 662, 340, 274


def project(lon, lat):
    """Turn a longitude/latitude into a dot inside the map panel."""
    px = MAP_X + (lon + 180.0) / 360.0 * MAP_W
    py = MAP_Y + (83.0 - lat) / 143.0 * MAP_H
    return (int(px), int(py))


# Rough outlines of the continents, as (longitude, latitude) corners.
LAND_MASSES = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80),
     (-80, 73), (-75, 72), (-65, 60), (-55, 52), (-60, 47), (-70, 42),
     (-75, 35), (-80, 32), (-81, 26), (-84, 30), (-90, 21), (-97, 26),
     (-105, 23), (-110, 24), (-115, 30), (-125, 40), (-125, 49),
     (-140, 60), (-155, 58), (-165, 60)],
    [(-58, 64), (-45, 60), (-30, 68), (-20, 70), (-30, 76), (-55, 76),
     (-60, 74)],
    [(-80, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-70, -52),
     (-65, -55), (-68, -50), (-62, -41), (-57, -38), (-48, -28),
     (-40, -22), (-35, -9), (-35, -6), (-43, -3), (-50, 0), (-55, 5),
     (-60, 8), (-70, 11), (-75, 10)],
    [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 50),
     (0, 51), (3, 53), (8, 57), (10, 59), (5, 60), (5, 62), (12, 65),
     (18, 69), (25, 71), (30, 70), (35, 68), (40, 67), (45, 68),
     (55, 68), (65, 69), (68, 66), (60, 66), (50, 64), (40, 60),
     (30, 60), (24, 59), (20, 55), (15, 55), (12, 55), (8, 57)],
    [(-17, 15), (-16, 20), (-10, 30), (-5, 35), (0, 36), (10, 37),
     (11, 34), (20, 32), (30, 31), (32, 31), (35, 28), (37, 22),
     (39, 20), (43, 12), (48, 11), (51, 11), (51, 2), (48, -2),
     (42, -5), (40, -10), (39, -15), (36, -20), (32, -26), (28, -33),
     (20, -35), (17, -32), (15, -27), (12, -18), (13, -12), (12, -6),
     (9, 4), (4, 6), (-8, 5), (-13, 8), (-17, 12)],
    [(30, 36), (36, 36), (40, 32), (43, 30), (48, 30), (50, 29),
     (54, 26), (57, 26), (60, 25), (66, 25), (70, 22), (72, 20),
     (75, 15), (77, 8), (80, 7), (80, 13), (85, 19), (88, 22),
     (91, 22), (93, 16), (95, 16), (98, 10), (100, 8), (103, 2),
     (105, 9), (108, 12), (109, 15), (106, 20), (108, 22), (110, 20),
     (114, 22), (118, 25), (120, 28), (122, 32), (120, 35), (122, 38),
     (126, 40), (128, 38), (130, 42), (135, 44), (138, 46), (141, 50),
     (142, 53), (140, 55), (138, 58), (140, 62), (145, 60), (150, 60),
     (155, 60), (158, 55), (162, 58), (165, 60), (170, 66), (178, 65),
     (180, 65), (170, 70), (160, 70), (150, 70), (140, 72), (130, 72),
     (120, 73), (110, 74), (100, 76), (90, 75), (80, 73), (70, 72),
     (60, 68), (50, 68), (40, 67), (35, 68)],
    [(113, -22), (114, -30), (115, -33), (118, -35), (124, -33),
     (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
     (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
     (146, -19), (142, -11), (141, -13), (136, -12), (132, -11),
     (130, -13), (126, -14), (122, -17), (118, -20)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37), (141, 39),
     (142, 42), (144, 44), (142, 45), (140, 42), (138, 38), (136, 35),
     (133, 34)],
    [(44, -16), (47, -15), (50, -16), (49, -20), (45, -25), (43, -22)],
    [(131, -1), (136, -2), (141, -3), (146, -6), (150, -8), (147, -9),
     (142, -8), (138, -7), (134, -4)],
    [(167, -45), (170, -43), (174, -41), (176, -38), (178, -37),
     (174, -39), (172, -42), (168, -46)],
    [(109, 1), (113, 4), (117, 6), (119, 1), (117, -3), (113, -3),
     (110, -2)],
    [(95, 5), (98, 3), (101, 0), (104, -3), (106, -6), (103, -5),
     (100, 0), (97, 4)],
]

# Eleven pins for the eleven featured stories. The last two numbers nudge
# a pin's label away from its true spot so neighbours never overlap.
MARKERS = [
    (1, 47.98, 29.38, 0, 0),       # Kuwait City
    (2, 4.35, 50.85, 0, 0),        # Brussels (EU summit)
    (3, 116.4, 39.9, 0, 0),        # Beijing (China markets)
    (4, 8.68, 50.11, 16, -12),     # Frankfurt (ECB)
    (5, -74.01, 40.71, 0, 0),      # New York (Thanksgiving storms)
    (6, 29.22, -1.66, 0, 0),       # Goma, DR Congo (Ebola)
    (7, 174.78, -41.29, 0, 0),     # Wellington (NZ coalition)
    (8, 34.47, 31.5, 18, 10),      # Gaza
    (9, -77.04, 38.9, -16, 10),    # Washington (US tariffs)
    (10, 90.41, 23.81, 0, 0),      # Dhaka (Bangladesh)
    (11, 6.14, 46.2, -16, 12),     # Geneva (UNCTAD)
]
MARKER_REGIONS = ["MIDDLE EAST", "EUROPE", "ASIA-PACIFIC", "EUROPE",
                  "AMERICAS", "AFRICA", "OCEANIA", "MIDDLE EAST",
                  "AMERICAS", "ASIA-PACIFIC", "WORLD"]


# --- Small illustrations for the eight medium cards ---
# Every scene paints the same sandy backdrop first, then its own sketch.
# (x, y) is the scene's top-left corner; mid is its horizontal centre.

def small_summit(sheet, x, y, w, h):
    sheet.paint(x, y, w, h, (232, 228, 216))
    mid = x + w // 2
    sheet.paint(x, y + 22, w, 12, (200, 190, 160))
    sheet.paint(mid - 52, y + 8, 104, 16, navy)
    sheet.shape([(mid - 58, y + 8), (mid + 58, y + 8), (mid, y + 1)], gold)
    for dx in (-36, -12, 12, 36):
        sheet.paint(mid + dx - 3, y + 12, 6, 10, white)
    for dx, colour in ((-78, red), (78, blue)):
        sheet.stroke(mid + dx, y + 4, mid + dx, y + 22, navy, 2)
        sheet.paint(mid + dx + 1, y + 4, 14, 8, colour)


def small_naval(sheet, x, y, w, h):
    sheet.paint(x, y, w, h, (232, 228, 216))
    mid = x + w // 2
    sheet.paint(x, y + 20, w, 14, blue)
    sheet.stroke(x + 8, y + 24, x + w - 8, y + 24, white, 1)
    sheet.shape([(mid - 70, y + 8), (mid + 70, y + 8),
                 (mid + 55, y + 20), (mid - 55, y + 20)], navy)
    sheet.paint(mid - 8, y + 1, 4, 8, navy)
    sheet.paint(mid + 4, y + 3, 12, 5, red)
    for dx in (-95, 95):
        sheet.disc(mid + dx, y + 7, 3, gold)
        sheet.stroke(mid + dx, y + 10, mid + dx, y + 13, navy, 1)


def small_tech(sheet, x, y, w, h):
    sheet.paint(x, y, w, h, (232, 228, 216))
    mid = x + w // 2
    sheet.paint(x, y, w, h, navy)
    sheet.paint(mid - 22, y + 7, 44, 20, (40, 70, 110))
    sheet.frame(mid - 22, y + 7, 44, 20, gold, 2)
    sheet.paint(mid - 7, y + 14, 14, 6, gold)
    for dx in (-38, -28, 28, 38):
        edge = mid - 22 if dx < 0 else mid + 22
        sheet.stroke(mid + dx, y + 17, edge, y + 17, gold, 1)
        sheet.disc(mid + dx, y + 17, 3, gold)


def small_health(sheet, x, y, w, h):
    sheet.paint(x, y, w, h, (232, 228, 216))
    mid = x + w // 2
    sheet.paint(x, y + 24, w, 10, (190, 200, 170))
    sheet.shape([(mid - 60, y + 24), (mid + 60, y + 24), (mid, y + 6)], white)
    sheet.edge([(mid - 60, y + 24), (mid + 60, y + 24), (mid, y + 6)], navy)
    sheet.paint(mid - 42, y + 12, 20, 20, white)
    sheet.frame(mid - 42, y + 12, 20, 20, red, 1)
    sheet.paint(mid - 36, y + 19, 8, 6, red)
    sheet.paint(mid - 39, y + 16, 14, 6, red)
    sheet.disc(mid + 55, y + 8, 5, gold)


def small_hospital(sheet, x, y, w, h):
    sheet.paint(x, y, w, h, (232, 228, 216))
    mid = x + w // 2
    sheet.paint(x, y + 26, w, 8, (190, 200, 170))
    sheet.paint(mid - 55, y + 8, 110, 18, white)
    sheet.frame(mid - 55, y + 8, 110, 18, navy, 1)
    sheet.paint(mid - 14, y + 1, 28, 12, white)
    sheet.frame(mid - 14, y + 1, 28, 12, red, 1)
    sheet.paint(mid - 3, y + 3, 6, 8, red)
    sheet.paint(mid - 6, y + 5, 12, 4, red)
    for dx in (-40, -12, 16, 44):
        sheet.paint(mid + dx, y + 16, 8, 10, (180, 210, 235))
        sheet.frame(mid + dx, y + 16, 8, 10, navy, 1)
    sheet.disc(mid + 78, y + 7, 5, gold)


def small_protest(sheet, x, y, w, h):
    sheet.paint(x, y, w, h, (232, 228, 216))
    mid = x + w // 2
    sheet.paint(x, y + 26, w, 8, (200, 190, 160))
    for dx, colour in ((-70, red), (0, blue), (70, teal)):
        sheet.stroke(mid + dx, y + 10, mid + dx, y + 28, navy, 2)
        sheet.paint(mid + dx - 22, y + 2, 44, 12, colour)
        sheet.frame(mid + dx - 22, y + 2, 44, 12, navy, 1)
        sheet.paint(mid + dx - 14, y + 6, 28, 2, white)
        sheet.paint(mid + dx - 14, y + 10, 18, 2, white)


def small_finance(sheet, x, y, w, h):
    sheet.paint(x, y, w, h, (232, 228, 216))
    mid = x + w // 2
    sheet.stroke(x + 18, y + 4, x + 18, y + 30, navy, 2)
    sheet.stroke(x + 18, y + 30, x + w - 10, y + 30, navy, 2)
    for bx, bh in [(40, 10), (80, 16), (120, 12), (160, 22), (200, 26)]:
        sheet.paint(x + bx, y + 30 - bh, 22, bh, teal if bh < 20 else gold)
    sheet.stroke(x + 40, y + 18, x + 90, y + 12, red, 2)
    sheet.stroke(x + 90, y + 12, x + 150, y + 16, red, 2)
    sheet.stroke(x + 150, y + 16, x + 210, y + 6, red, 2)


def small_energy(sheet, x, y, w, h):
    sheet.paint(x, y, w, h, (232, 228, 216))
    mid = x + w // 2
    sheet.paint(x, y + 26, w, 8, (200, 190, 160))
    sheet.shape([(mid - 34, y + 26), (mid + 34, y + 26),
                 (mid + 12, y + 4), (mid - 12, y + 4)], navy)
    sheet.shape([(mid + 2, y + 8), (mid + 10, y + 2), (mid + 14, y + 10)],
                (230, 120, 30))
    sheet.paint(mid - 70, y + 18, 18, 12, red)
    sheet.paint(mid + 52, y + 18, 18, 12, amber)


def small_elections(sheet, x, y, w, h):
    sheet.paint(x, y, w, h, (232, 228, 216))
    mid = x + w // 2
    sheet.paint(x, y + 26, w, 8, (200, 190, 160))
    sheet.paint(mid - 52, y + 14, 104, 12, white)
    sheet.frame(mid - 52, y + 14, 104, 12, navy, 1)
    dome = [(int(mid + 20 * math.cos(math.radians(a))),
             int((y + 14) - 20 * math.sin(math.radians(a))))
            for a in range(0, 181, 15)]
    sheet.shape(dome + [(mid + 20, y + 14), (mid - 20, y + 14)], navy)
    sheet.paint(mid - 20, y + 14, 40, 3, gold)
    for dx in (-40, -14, 14, 40):
        sheet.paint(mid + dx - 3, y + 16, 6, 10, navy)
    sheet.paint(mid + 62, y + 10, 26, 18, gold)
    sheet.frame(mid + 62, y + 10, 26, 18, navy, 1)
    sheet.stroke(mid + 66, y + 20, mid + 72, y + 25, navy, 2)
    sheet.stroke(mid + 72, y + 25, mid + 84, y + 13, navy, 2)


def small_sports(sheet, x, y, w, h):
    sheet.paint(x, y, w, h, (232, 228, 216))
    mid = x + w // 2
    sheet.paint(x, y + 20, w, 14, (60, 140, 70))
    sheet.stroke(x, y + 20, x + w, y + 20, white, 1)
    sheet.disc(mid - 30, y + 15, 11, white)
    sheet.ring(mid - 30, y + 15, 11, navy)
    sheet.shape([(mid - 30, y + 9), (mid - 24, y + 13), (mid - 26, y + 20),
                 (mid - 34, y + 20), (mid - 36, y + 13)], navy)
    sheet.shape([(mid + 28, y + 4), (mid + 52, y + 4),
                 (mid + 48, y + 18), (mid + 32, y + 18)], gold)
    sheet.paint(mid + 36, y + 18, 8, 8, gold)
    sheet.paint(mid + 30, y + 26, 20, 3, gold)


def small_climate(sheet, x, y, w, h):
    sheet.paint(x, y, w, h, (232, 228, 216))
    mid = x + w // 2
    sheet.paint(x, y + 22, w, 12, blue)
    sheet.stroke(x + 8, y + 26, x + w - 8, y + 26, white, 1)
    sheet.shape([(mid - 70, y + 22), (mid + 70, y + 22), (mid, y + 10)],
                (190, 170, 120))
    sheet.stroke(mid + 18, y + 10, mid + 18, y - 2, (90, 70, 40), 2)
    for dx, dy in ((-8, -4), (8, -4), (0, -6)):
        sheet.stroke(mid + 18, y + 0, mid + 18 + dx, y + dy, teal, 2)
    sheet.disc(mid - 80, y + 7, 5, gold)
    sheet.disc(mid + 85, y + 28, 3, white)


SMALL_SCENES = {
    "summit": small_summit, "naval": small_naval, "tech": small_tech,
    "health": small_health, "hospital": small_hospital,
    "protest": small_protest, "finance": small_finance,
    "energy": small_energy, "elections": small_elections,
    "sports": small_sports, "climate": small_climate,
}


# --- Large hero illustrations (the three feature cards up top) ---

def big_summit(sheet, x, y, w, h):
    mid = x + w // 2
    sheet.paint(x, y, w, h, (214, 232, 238))
    sheet.paint(x, y + h - 18, w, 18, (200, 190, 160))
    # Globe on the left.
    gx, gy, gr = x + 78, y + 52, 38
    sheet.disc(gx, gy, gr, (90, 160, 170))
    sheet.ring(gx, gy, gr, navy)
    sheet.shape([(gx - 20, gy - 10), (gx + 5, gy - 22),
                 (gx + 18, gy - 5), (gx - 5, gy + 8)], green)
    sheet.shape([(gx - 25, gy + 18), (gx - 5, gy + 12),
                 (gx + 10, gy + 28), (gx - 18, gy + 30)], green)
    # Thermometer on the right.
    sheet.paint(x + w - 62, y + 18, 16, 62, white)
    sheet.frame(x + w - 62, y + 18, 16, 62, navy, 2)
    sheet.disc(x + w - 54, y + 86, 11, red)
    sheet.paint(x + w - 58, y + 48, 8, 38, red)
    sheet.paint(x + w - 66, y + 40, 24, 3, navy)
    # Summit table with two flags.
    sheet.paint(mid - 52, y + h - 34, 104, 10, navy)
    sheet.paint(mid - 52, y + h - 44, 104, 10, gold)
    for dx, colour in ((-70, red), (70, blue)):
        sheet.stroke(mid + dx, y + 22, mid + dx, y + h - 44, navy, 2)
        sheet.paint(mid + dx + 1, y + 22, 26, 14, colour)
    sheet.write(mid, y + h - 14, "BRUSSELS", 1, navy, align="center")


def big_naval(sheet, x, y, w, h):
    mid = x + w // 2
    sheet.paint(x, y, w, h, (200, 220, 235))
    sheet.paint(x, y + 72, w, h - 72, blue)
    sheet.stroke(x + 10, y + 80, x + w - 10, y + 80, white, 1)
    sheet.stroke(x + 30, y + 92, x + w - 30, y + 92, (180, 210, 235), 1)
    sheet.stroke(x + 50, y + 102, x + w - 50, y + 102, white, 1)
    sheet.shape([(mid - 110, y + 38), (mid + 110, y + 38),
                 (mid + 88, y + 72), (mid - 88, y + 72)], navy)
    sheet.paint(mid - 14, y + 12, 8, 26, navy)
    sheet.paint(mid + 8, y + 18, 26, 12, red)
    sheet.disc(mid - 90, y + 20, 6, gold)
    sheet.disc(mid + 95, y + 14, 6, gold)
    sheet.stroke(mid - 90, y + 26, mid - 90, y + 32, navy, 1)
    sheet.stroke(mid + 95, y + 20, mid + 95, y + 26, navy, 1)
    sheet.disc(mid + 40, y + 52, 4, white)
    sheet.disc(mid + 60, y + 52, 4, white)
    sheet.disc(mid + 80, y + 52, 4, white)
    sheet.write(x + 10, y + h - 14, "KUWAIT", 1, white)


def big_tech(sheet, x, y, w, h):
    sheet.paint(x, y, w, h, navy)
    # Rising bars on the left.
    for i, bh in enumerate((22, 34, 28, 46, 62)):
        bx = x + 18 + i * 26
        sheet.paint(bx, y + h - 24 - bh, 18, bh, teal if i < 3 else gold)
    sheet.stroke(x + 18, y + h - 62, x + 140, y + h - 84, gold, 2)
    sheet.stroke(x + 140, y + h - 84, x + 150, y + h - 66, gold, 2)
    # A big chip on the right.
    chip_x, chip_y = x + w - 118, y + 22
    sheet.paint(chip_x, chip_y, 92, 62, (40, 70, 110))
    sheet.frame(chip_x, chip_y, 92, 62, gold, 3)
    sheet.paint(chip_x + 32, chip_y + 22, 28, 18, gold)
    for dx in (-14, 0, 14):
        sheet.stroke(chip_x + 46 + dx, chip_y,
                     chip_x + 46 + dx, chip_y - 12, gold, 2)
        sheet.stroke(chip_x + 46 + dx, chip_y + 62,
                     chip_x + 46 + dx, chip_y + 74, gold, 2)


BIG_SCENES = {"summit": big_summit, "naval": big_naval, "tech": big_tech}


# --- The news: 35 stories, all first reported or happened Friday 27 Nov 2026 ---
# Sources: Reuters, AP, AFP, IANS, FT, Guardian, UNCTAD, Xinhua, ANSA, CNN.
# Date-check notes: the Kuwait drone attack itself was Thursday, but the
# Nov 27 news is Iran's denial and the false-flag row, so #1 is the denial.
# The Nvidia/Huang reinstatement is NOT used: it belongs to an earlier day.
# Senegal's CAS ruling was Tue 24 Nov, so it is NOT used here either.
# The Cairo tanker fire was Wed 25 Nov; the Nov 27 item is the detention.
# COP31 opened earlier in November, so #34 is now the Marquez retirement,
# announced Fri 27 Nov (Reuters: Ducati said Valencia is his final race).
FEATURES = [
    {"num": 1, "region": "MIDDLE EAST", "outlet": "Reuters",
     "scene": "naval",
     "headline": "IRAN DENIES KUWAIT DRONE DEATHS",
     "summary": "Tehran denies role as Italy mourns two technicians killed in Kuwait."},
    {"num": 2, "region": "EUROPE", "outlet": "Reuters", "scene": "summit",
     "headline": "EU SUMMIT ENDS EARLY, LOAN STALLS",
     "summary": "Leaders fail to agree budget; 24 states back 45bn euro Ukraine loan."},
    {"num": 3, "region": "ASIA-PACIFIC", "outlet": "Reuters", "scene": "tech",
     "headline": "CHINA VOWS SUPPORT, CHIPS SOAR",
     "summary": "Beijing pledges market backing; chip shares surge as stocks rally."},
    {"num": 4, "region": "EUROPE", "outlet": "Reuters", "scene": "finance",
     "headline": "ECB PICKS DE COS AS NEXT CHIEF",
     "summary": "Eurozone governments choose Spaniard to succeed Lagarde at ECB."},
    {"num": 5, "region": "AMERICAS", "outlet": "AP", "scene": "energy",
     "headline": "THANKSGIVING STORMS CUT POWER",
     "summary": "Storms flood US states, cut power and postpone Macy's 100th parade."},
    {"num": 6, "region": "AFRICA", "outlet": "AP", "scene": "hospital",
     "headline": "EBOLA PASSES 12,000 CASES",
     "summary": "Congo outbreak hits 12,021 cases and 5,904 deaths; fighting disrupts aid."},
    {"num": 7, "region": "OCEANIA", "outlet": "AP", "scene": "elections",
     "headline": "NZ COALITION ONE SEAT SHORT",
     "summary": "Final count leaves ruling bloc on 65 of 130 seats; Opportunity Party decides."},
    {"num": 8, "region": "MIDDLE EAST", "outlet": "AP", "scene": "health",
     "headline": "HAMAS WEIGHS GAZA RESPONSE",
     "summary": "Group consults factions as Katz threatens to displace one million Gazans."},
    {"num": 9, "region": "AMERICAS", "outlet": "AP", "scene": "finance",
     "headline": "US PARTNERS REJECT TARIFF PLAN",
     "summary": "China, Japan and others reject US case for tariffs on 14 economies."},
    {"num": 10, "region": "ASIA-PACIFIC", "outlet": "MULTIMEDIANEWS",
     "scene": "protest",
     "headline": "BANGLADESH FACTORIES SHUT OVER PAY",
     "summary": "400 plants shut as workers reject 17,000 taka monthly minimum wage."},
    {"num": 11, "region": "WORLD", "outlet": "UNCTAD", "scene": "naval",
     "headline": "UN SEES ZERO SEA-TRADE GROWTH",
     "summary": "UNCTAD projects no growth in maritime trade in 2026; it carries 80% of goods."},
]

DIGEST = [
    {"num": 12, "headline": "HOUTHI DRONE HITS SAUDI REFINERY",
     "detail": "One Nepali worker killed at Jazan; output halted."},
    {"num": 13, "headline": "SAUDI HITS 50 HOUTHI TARGETS",
     "detail": "Riyadh says jets hit sites in Sanaa and Saada."},
    {"num": 14, "headline": "RUSSIA FIRES 155 DRONES AT UKRAINE",
     "detail": "Kyiv says Russia fired 155 drones; one killed."},
    {"num": 15, "headline": "ZELENSKYY WARNS OF MASS STRIKE",
     "detail": "Kyiv says Russia readies strike on energy sites."},
    {"num": 16, "headline": "TRUMP URGES PUTIN TO END WAR",
     "detail": "Trump says he pressed Putin to stop aggression."},
    {"num": 17, "headline": "NORTH KOREA HALTS AID TO RUSSIA",
     "detail": "Pyongyang reportedly suspends military aid."},
    {"num": 18, "headline": "BRITAIN CALLS 100,000 VETERANS",
     "detail": "UK contacts veterans over military readiness."},
    {"num": 19, "headline": "SERBIA SETS DEC 27 ELECTION",
     "detail": "Vote set after Vucic resigned in September."},
    {"num": 20, "headline": "UK COURT CONVICTS TRAIN STABBER",
     "detail": "Williams guilty of attempted murder of 14."},
    {"num": 21, "headline": "TURKEY RATIFIES MECCA DEFENCE PACT",
     "detail": "Attack on one member counts as attack on all."},
    {"num": 22, "headline": "SAUDI STRIKE KILLS 11 IN TAIZ",
     "detail": "Houthis say homes hit; most dead are children."},
    {"num": 23, "headline": "KURDS PROTEST BAGHDAD TAKEOVER",
     "detail": "Thousands rally in Irbil over oil and borders."},
    {"num": 24, "headline": "PAKISTAN CONVOY BLAST KILLS 4",
     "detail": "Bomb hits army convoy in Balochistan; 7 hurt."},
    {"num": 25, "headline": "KARACHI COLLAPSE TOLL HITS 7",
     "detail": "More bodies found; 14 still missing in rubble."},
    {"num": 26, "headline": "BANGKOK OIL BLAST HURTS 7",
     "detail": "Blast and fire at depot force residents to flee."},
    {"num": 27, "headline": "CHINA WARNS ON US TARIFFS",
     "detail": "Beijing reserves right to act over tariff plans."},
    {"num": 28, "headline": "INDIA-US TRADE DEAL NEARS DONE",
     "detail": "Goyal says agreement is close to completion."},
    {"num": 29, "headline": "NVIDIA HALTS SE ASIA SHIPMENTS",
     "detail": "Firm stops server shipments, FT reports."},
    {"num": 30, "headline": "HUNGARY OPENS SECRET POLICE FILES",
     "detail": "Budapest opens files; finger-pointing begins."},
    {"num": 31, "headline": "NIGER GUNMEN KILL 30",
     "detail": "Gunmen kill 30 and burn homes in Niger State."},
    {"num": 32, "headline": "CAIRO TANKER DRIVER DETAINED",
     "detail": "Prosecutors hold driver after fire killed 31."},
    {"num": 33, "headline": "UK NET MIGRATION FALLS TO 77,000",
     "detail": "Net migration drops to 77,000, figures show."},
    {"num": 34, "headline": "MARC MARQUEZ TO RETIRE",
     "detail": "MotoGP great to quit after 2026 season."},
    {"num": 35, "headline": "BLACK FRIDAY SHOPPERS HUNT DEALS",
     "detail": "US shoppers hunt bargains as budgets bite."},
]

KPI_TEXT = ("BRENT $97.71 \u2022 GOLD $3,565 \u2022 NIKKEI +2.1% \u2022 "
            "EBOLA 12,021 CASES \u2022 NZ 1 SEAT SHORT \u2022 KUWAIT 2 KILLED")


def compose():
    """Lay out the whole broadsheet and return the finished sheet."""
    sheet = Sheet(PAGE_W, PAGE_H, paper)

    # Masthead: kicker lines, the big dated title, the KPI strip.
    sheet.write(16, 10, "THE WORLD'S NEWS IN ONE PICTURE - ALL 7 REGIONS",
                1, red)
    sheet.write(1008, 10, "35 STORIES - 7 REGIONS - ALL FROM FRIDAY",
                1, ink, align="right")
    sheet.paint(16, 24, 992, 2, navy)
    sheet.write(512, 32, "Friday 27 November 2026", 6, navy, align="center")
    sheet.write(512, 82, KPI_TEXT, 1, navy, align="center")
    sheet.paint(16, 94, 992, 2, gold)

    # Three feature cards across the top.
    hero_x = [16, 349, 682]
    for idx, story in enumerate(FEATURES[:3]):
        x, y, w, h = hero_x[idx], 100, 325, 240
        colour = REGION_FILL[story["region"]]
        sheet.paint(x, y, w, h, white)
        sheet.frame(x, y, w, h, navy, 1)
        BIG_SCENES[story["scene"]](sheet, x + 1, y + 1, w - 2, 110)
        sheet.disc(x + 20, y + 122, 9, colour)
        sheet.write(x + 20, y + 119, str(story["num"]), 1, white,
                    align="center")
        sheet.paint(x + 34, y + 114, 120, 13, colour)
        sheet.write(x + 38, y + 116, story["region"], 1, white)
        sheet.write(x + w - 8, y + 116, story["outlet"].upper(), 1, navy,
                    align="right")
        head_lines = fold(sheet, story["headline"], w - 16, 3)
        hy = y + 134
        for li, line in enumerate(head_lines[:3]):
            sheet.write(x + 8, hy + li * 24, line, 3, navy)
        sy = hy + len(head_lines[:3]) * 24 + 3
        for li, line in enumerate(fold(sheet, story["summary"], w - 16, 1)[:2]):
            sheet.write(x + 8, sy + li * 11, line, 1, ink)

    # Eight medium cards in two rows of four.
    med_x = [16, 266, 516, 766]
    med_y = [348, 496]
    for idx, story in enumerate(FEATURES[3:]):
        row, col = divmod(idx, 4)
        x, y, w, h = med_x[col], med_y[row], 242, 140
        colour = REGION_FILL[story["region"]]
        sheet.paint(x, y, w, h, white)
        sheet.frame(x, y, w, h, navy, 1)
        SMALL_SCENES[story["scene"]](sheet, x + 1, y + 8, w - 2, 34)
        sheet.disc(x + 16, y + 56, 8, colour)
        sheet.write(x + 16, y + 53, str(story["num"]), 1, white,
                    align="center")
        sheet.paint(x + 28, y + 49, 96, 12, colour)
        sheet.write(x + 32, y + 51, story["region"], 1, white)
        sheet.write(x + w - 6, y + 51, story["outlet"].upper(), 1, navy,
                    align="right")
        head_lines = fold(sheet, story["headline"], w - 16, 2)
        hy = y + 66
        for li, line in enumerate(head_lines[:3]):
            sheet.write(x + 8, hy + li * 17, line, 2, navy)
        sy = hy + len(head_lines[:3]) * 17 + 2
        for li, line in enumerate(fold(sheet, story["summary"], w - 16, 1)[:3]):
            sheet.write(x + 8, sy + li * 10, line, 1, ink)

    # Bottom half: the map on the left, the digest on the right.
    sheet.write(16, 644, "WHERE IT HAPPENED", 2, navy)
    sheet.write(368, 644, "ALSO ON FRIDAY 27 NOVEMBER", 2, navy)
    sheet.paint(16, 662, 2, 2, navy)
    sheet.paint(MAP_X, MAP_Y, MAP_W, MAP_H, sea)
    for lon in range(-150, 181, 30):
        gx = MAP_X + (lon + 180) / 360.0 * MAP_W
        sheet.stroke(int(gx), MAP_Y, int(gx), MAP_Y + MAP_H,
                     (200, 215, 228), 1)
    for lat in (-30, 0, 30, 60):
        gy = MAP_Y + (83 - lat) / 143.0 * MAP_H
        sheet.stroke(MAP_X, int(gy), MAP_X + MAP_W, int(gy),
                     (200, 215, 228), 1)
    for mass in LAND_MASSES:
        corners = [project(lon, lat) for lon, lat in mass]
        sheet.shape(corners, land)
        sheet.edge(corners, coast)
    sheet.frame(MAP_X, MAP_Y, MAP_W, MAP_H, navy, 2)
    for num, lon, lat, dx, dy in MARKERS:
        tx, ty = project(lon, lat)
        px, py = tx + dx, ty + dy
        sheet.disc(tx, ty, 2, navy)
        if dx or dy:
            sheet.stroke(tx, ty, px, py, navy, 1)
        colour = REGION_FILL[MARKER_REGIONS[num - 1]]
        sheet.disc(px, py, 8, colour)
        sheet.ring(px, py, 8, navy)
        sheet.write(px, py - 3, str(num), 1, white, align="center")

    # Legend: how many stories each region contributed.
    legend = [("Americas 5", red), ("Europe 9", blue),
              ("Mid East 7", orange), ("Asia 8", purple),
              ("Africa 3", green), ("Oceania 1", teal), ("World 2", slate)]
    for i, (label, colour) in enumerate(legend):
        yy = 944 if i < 4 else 958
        xx = 16 + i * 88 if i < 4 else 16 + (i - 4) * 110
        sheet.disc(xx + 5, yy + 4, 4, colour)
        sheet.write(xx + 12, yy + 1, label, 1, ink)

    # Digest: stories 12-35 in two columns of twelve.
    dig_x = [368, 692]
    for i, item in enumerate(DIGEST):
        col, row = divmod(i, 12)
        x = dig_x[col]
        yy = 668 + row * 25
        sheet.disc(x + 7, yy + 3, 7, navy)
        sheet.write(x + 7, yy, str(item["num"]), 1, white, align="center")
        sheet.write(x + 18, yy, item["headline"], 1, navy)
        sheet.write(x + 18, yy + 9, item["detail"], 1, grey)
        sheet.stroke(x, yy + 20, x + 308, yy + 20, (225, 220, 210), 1)

    # Footer bar.
    sheet.paint(8, 984, 1008, 32, navy)
    sheet.paint(8, 984, 1008, 3, gold)
    sheet.write(512, 992,
                "Every story here happened or was first reported on Friday "
                "27 November 2026. Contested claims are marked as claims.",
                1, white, align="center")
    sheet.write(512, 1004,
                "Sources: Reuters, AP, AFP, IANS, FT, Guardian, UNCTAD, "
                "Xinhua. Original drawings.",
                1, gold, align="center")
    return sheet


def main():
    sheet = compose()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.exists("/output") else "./output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.png")
    size = save_png(sheet, path)
    print("wrote %s (%d bytes, %dx%d)" % (path, size, PAGE_W, PAGE_H))


if __name__ == "__main__":
    main()
