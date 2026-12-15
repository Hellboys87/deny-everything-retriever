#!/usr/bin/env python3
"""Pre-render the entry cartoon: a golden retriever denying everything.

The make.fun grader image has no system fonts and no PIL guarantee, so
the artwork is drawn here, locally, and bundled as entry.png. main.ts
only copies that file into the output directory.

Everything is drawn at 3x (3072x3072) and downscaled with LANCZOS so
the bold editorial-cartoon shapes come out smooth at 1024x1024.
No text anywhere: the denial is all in the face.
"""

import math
import os

from PIL import Image, ImageDraw

SCALE = 3
SIZE = 1024
W = SIZE * SCALE

# Limited palette: cream wall, teal sofa, golden dog, white fluff.
WALL = (250, 238, 205)
WALL_SHADE = (243, 222, 178)
FLOOR = (211, 154, 96)
FLOOR_DARK = (183, 124, 70)
RUG = (196, 84, 72)
RUG_RING = (222, 140, 108)
TEAL = (18, 128, 122)
TEAL_LIGHT = (35, 160, 150)
TEAL_DARK = (10, 86, 84)
TEAL_DEEP = (7, 58, 58)
GOLD = (233, 166, 63)
GOLD_LIGHT = (247, 199, 106)
GOLD_DARK = (198, 122, 31)
CREAM = (255, 242, 214)
FLUFF = (255, 255, 255)
FLUFF_SHADE = (232, 222, 205)
OUTLINE = (59, 35, 20)
HOLE = (46, 30, 22)
NOSE = (40, 26, 20)
PINK = (240, 150, 140)

img = Image.new("RGB", (W, W), WALL)
d = ImageDraw.Draw(img)


def s(v):
    return v * SCALE


def box(x0, y0, x1, y1):
    return [s(x0), s(y0), s(x1), s(y1)]


def pts(points):
    return [(s(x), s(y)) for x, y in points]


def ellipse(x0, y0, x1, y1, fill, outline=OUTLINE, width=6):
    d.ellipse(box(x0, y0, x1, y1), fill=fill,
              outline=outline, width=s(width) if outline else 1)


def rrect(x0, y0, x1, y1, radius, fill, outline=OUTLINE, width=7):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=s(radius), fill=fill,
                        outline=outline, width=s(width) if outline else 1)


def poly(points, fill, outline=OUTLINE, width=6):
    d.polygon(pts(points), fill=fill)
    if outline:
        d.line(pts(points + [points[0]]), fill=outline,
               width=s(width), joint="curve")


def line(points, fill=OUTLINE, width=6):
    d.line(pts(points), fill=fill, width=s(width), joint="curve")


def arc(x0, y0, x1, y1, start, end, fill=OUTLINE, width=6):
    d.arc(box(x0, y0, x1, y1), start=start, end=end,
          fill=fill, width=s(width))


def circle(cx, cy, r, fill, outline=OUTLINE, width=5):
    ellipse(cx - r, cy - r, cx + r, cy + r, fill, outline, width)


def fluff(cx, cy, r, seed=0):
    """A cloud of stuffing: overlapping white lobes, soft shading."""
    lobes = [(0, 0, 1.0), (-0.75, 0.25, 0.68), (0.75, 0.22, 0.72),
             (-0.4, -0.45, 0.62), (0.42, -0.42, 0.66), (0, 0.45, 0.7)]
    for i, (dx, dy, k) in enumerate(lobes):
        wobble = math.sin(seed * 1.7 + i * 2.3) * 0.08
        circle(cx + dx * r, cy + (dy + wobble) * r, r * k, FLUFF,
               outline=(150, 128, 105), width=3)
    # One clean white core hides the inner lobe outlines.
    circle(cx, cy, r * 0.78, FLUFF, outline=None)
    # A single soft shading curve, placed differently per tuft so the
    # clouds do not all wear the same little smile.
    shift = math.sin(seed * 2.1) * r * 0.3
    arc(cx - r * 0.5 + shift, cy - r * 0.05, cx + r * 0.15 + shift,
        cy + r * 0.6, 25, 155, fill=FLUFF_SHADE, width=4)


def rotated_rect(cx, cy, w, h, degrees):
    a = math.radians(degrees)
    corners = []
    for dx, dy in [(-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2, h/2)]:
        corners.append((cx + dx * math.cos(a) - dy * math.sin(a),
                        cy + dx * math.sin(a) + dy * math.cos(a)))
    return corners


# ---------------------------------------------------------------- room
d.rectangle(box(0, 0, SIZE, 712), fill=WALL)
# A gentle warm glow behind the sofa so the cream is not dead flat.
ellipse(180, 60, 844, 640, (251, 240, 212), outline=None)
d.rectangle(box(0, 712, SIZE, SIZE), fill=FLOOR)
line([(0, 712), (SIZE, 712)], fill=OUTLINE, width=6)
for i, y in enumerate((782, 862, 948)):
    line([(0, y), (SIZE, y + 8)], fill=FLOOR_DARK, width=4)
for x in (150, 430, 720, 940):
    line([(x, 716), (x - 46, SIZE)], fill=FLOOR_DARK, width=3)

# Crooked framed picture: something in this room has been disturbed.
poly(rotated_rect(838, 168, 252, 196, -9), (146, 96, 58), width=7)
poly(rotated_rect(838, 168, 208, 152, -9), (188, 222, 224), width=4)
# Little landscape inside it, also tilted with the frame.
sun = rotated_rect(790, 128, 4, 4, -9)[0]
circle(sun[0], sun[1], 26, (250, 196, 84), width=4)
poly([(742, 238), (812, 168), (862, 238)], (96, 160, 110), width=4)
poly([(822, 240), (888, 180), (940, 232)], (74, 138, 96), width=4)

# Small round clock on the left, hanging straight. For now.
circle(168, 176, 72, CREAM, width=8)
circle(168, 176, 8, OUTLINE, outline=None)
line([(168, 176), (168, 128)], width=7)
line([(168, 176), (204, 192)], width=7)
for ang in range(0, 360, 90):
    x = 168 + 54 * math.cos(math.radians(ang))
    y = 176 + 54 * math.sin(math.radians(ang))
    circle(x, y, 6, OUTLINE, outline=None)

# Rug under the sofa.
ellipse(96, 856, 928, 1010, RUG, width=7)
ellipse(150, 880, 874, 990, RUG_RING, outline=None)
ellipse(214, 900, 810, 972, RUG, outline=None)

# ---------------------------------------------------------------- sofa
# Shadow the sofa casts on the floor.
ellipse(70, 852, 954, 946, (168, 110, 62), outline=None)

# Backrest with three back cushions.
rrect(128, 372, 896, 700, 64, TEAL, width=8)
for x0, x1 in ((152, 382), (398, 626), (642, 872)):
    rrect(x0, 398, x1, 668, 44, TEAL_LIGHT, width=5)
    # Tufting buttons.
    for bx in (x0 + 62, (x0 + x1) // 2, x1 - 62):
        for by in (478, 578):
            circle(bx, by, 9, TEAL_DARK, outline=None)
# Highlight along the top of the backrest.
arc(160, 386, 864, 520, 180, 330, fill=(110, 205, 195), width=10)

# Seat base.
rrect(118, 664, 906, 884, 40, TEAL_DARK, width=8)

# Intact left and right seat cushions.
rrect(196, 648, 398, 796, 36, TEAL_LIGHT, width=7)
rrect(626, 648, 828, 796, 36, TEAL_LIGHT, width=7)
line([(222, 760), (372, 760)], fill=TEAL_DARK, width=5)
line([(652, 760), (802, 760)], fill=TEAL_DARK, width=5)

# The centre cushion: what is left of it. It is drawn wider than the
# dog so the torn dark crater stays visible all around his body --
# he is sitting IN the explosion, and that has to read at a glance.
rrect(344, 618, 680, 820, 36, TEAL, width=7)
# Torn jagged hole, dark inside, wider than the dog's haunches so a
# dark crater rim stays visible around him.
hole_pts = []
for i in range(26):
    ang = i / 26 * 2 * math.pi
    wob = 1 + 0.13 * math.sin(i * 2.7) + 0.09 * math.cos(i * 5.1)
    hole_pts.append((512 + 186 * wob * math.cos(ang),
                     720 + 112 * wob * math.sin(ang)))
poly(hole_pts, HOLE, width=6)
ellipse(412, 658, 612, 788, (30, 19, 14), outline=None)
# The split halves of the cushion are drawn later, in front of the
# dog's haunches, so he reads as bursting up between them.

# Stuffing erupting out of the hole, behind where the dog will sit.
fluff(392, 648, 52, seed=1)
fluff(632, 644, 56, seed=2)
fluff(452, 606, 46, seed=3)
fluff(578, 602, 48, seed=4)
fluff(512, 628, 42, seed=5)

# ----------------------------------------------------------------- dog
# Tail curled out to his left (viewer right), fluffy tip, fluff on it.
poly([(612, 726), (712, 668), (800, 700), (812, 788), (726, 844),
      (630, 812)], GOLD, width=7)
poly([(700, 696), (792, 716), (800, 788), (716, 826)], GOLD_LIGHT,
     outline=None)
arc(648, 706, 790, 830, 300, 80, fill=GOLD_DARK, width=6)
arc(676, 688, 806, 800, 310, 60, fill=GOLD_DARK, width=5)

# Haunches: two rounded thighs either side of the body, narrow
# enough that the torn crater shows around them.
ellipse(376, 612, 514, 842, GOLD, width=7)
ellipse(510, 612, 648, 842, GOLD, width=7)
arc(402, 668, 502, 822, 60, 210, fill=GOLD_DARK, width=6)
arc(524, 668, 624, 822, 330, 120, fill=GOLD_DARK, width=6)

# Chest-out torso.
ellipse(406, 430, 618, 800, GOLD, width=7)
ellipse(406, 430, 500, 800, GOLD_DARK, outline=None)   # side shade
ellipse(430, 430, 618, 800, GOLD, outline=None)
# Cream chest bib: wide and fluffy, not a necktie. A broad patch
# whose lower edge dissolves into scalloped fur lobes between and
# behind the front legs.
ellipse(436, 458, 588, 700, CREAM, outline=None)
for cx, cy, r in ((456, 668, 26), (486, 692, 28), (512, 700, 27),
                  (538, 692, 28), (568, 668, 26), (444, 622, 22),
                  (580, 622, 22)):
    circle(cx, cy, r, CREAM, outline=None)
# Soft feather ticks where cream meets gold, so the edge reads as fur.
for x0, y0, x1, y1 in ((448, 560, 462, 584), (576, 560, 562, 584),
                       (452, 616, 468, 636), (572, 616, 556, 636)):
    line([(x0, y0), (x1, y1)], fill=(236, 214, 178), width=5)
line([(512, 516), (512, 664)], fill=(236, 214, 178), width=5)

# Front legs planted neatly, paws side by side like a good boy.
for x0 in (442, 526):
    rrect(x0, 648, x0 + 56, 806, 26, GOLD, width=6)
    ellipse(x0 - 10, 782, x0 + 66, 844, GOLD_LIGHT, width=6)
    line([(x0 + 14, 810), (x0 + 14, 834)], width=5)
    line([(x0 + 36, 810), (x0 + 36, 834)], width=5)

# Broad retriever ears, darker gold: wide at the skull, hanging
# well past the jaw, with a feathered wavy hem instead of the
# narrow pointed spaniel shape.
poly([(434, 292), (358, 326), (324, 408), (330, 486), (352, 532),
      (372, 510), (390, 552), (410, 516), (434, 548), (452, 500),
      (458, 410), (456, 340)], GOLD_DARK, width=7)
poly([(590, 292), (666, 326), (700, 408), (694, 486), (672, 532),
      (652, 510), (634, 552), (614, 516), (590, 548), (572, 500),
      (566, 410), (568, 340)], GOLD_DARK, width=7)
arc(362, 380, 446, 530, 90, 260, fill=(166, 96, 24), width=7)
arc(578, 380, 662, 530, 280, 90, fill=(166, 96, 24), width=7)
# Feather strands along each ear's outer edge.
for x0, y0, x1, y1 in ((348, 420, 366, 492), (372, 448, 386, 512),
                       (676, 420, 658, 492), (652, 448, 638, 512)):
    line([(x0, y0), (x1, y1)], fill=(166, 96, 24), width=5)

# Head held high, broad retriever skull.
ellipse(382, 234, 642, 504, GOLD, width=8)
ellipse(420, 250, 604, 358, GOLD_LIGHT, outline=None)  # forehead light
ellipse(382, 234, 642, 504, None, width=8)             # redraw outline

# Cream muzzle.
ellipse(440, 392, 584, 506, CREAM, width=6)
ellipse(472, 404, 552, 452, (255, 250, 238), outline=None)
# Nose, with a highlight.
ellipse(478, 398, 546, 446, NOSE, width=5)
ellipse(494, 406, 520, 422, (120, 96, 84), outline=None)
# Tiny smug closed-mouth smile, pulled to one side. Denial, perfected.
line([(512, 446), (512, 462)], width=6)
arc(478, 438, 548, 494, 15, 130, width=7)
arc(512, 438, 566, 486, 300, 55, width=6)
# One rosy cheek: butter would not melt.
ellipse(420, 430, 468, 462, PINK, outline=None)
ellipse(556, 430, 604, 462, PINK, outline=None)

# Half-lidded eyes glancing sideways, away from the evidence.
for cx in (462, 562):
    ellipse(cx - 30, 338, cx + 30, 386, (255, 255, 255), width=5)
    circle(cx - 14, 364, 13, NOSE, outline=None)       # pupil, far left
    circle(cx - 18, 358, 4, (255, 255, 255), outline=None)
    # Heavy upper lid line straight across: supremely unbothered.
    line([(cx - 32, 350), (cx + 32, 346)], width=9)
    arc(cx - 30, 330, cx + 30, 378, 180, 355, width=6)
# Raised innocent brows, high and hopeful.
arc(424, 292, 502, 344, 195, 340, width=8)
arc(522, 292, 600, 344, 200, 345, width=8)
# Forehead wrinkle of pure innocence.
arc(472, 282, 552, 322, 205, 335, fill=GOLD_DARK, width=5)

# ------------------------------------------- torn flaps over the dog
# The centre cushion, split in two: both halves shoved apart either
# side of the dog, jagged torn edges facing him, dark lining along
# the rip. He is sitting in the gap. He knows nothing about it.
# Each half sags and bulges like real upholstery, and the torn
# edge is a ragged run of uneven teeth, not a tidy zigzag.
poly([(424, 638), (398, 664), (428, 686), (396, 710), (434, 734),
      (398, 760), (428, 788), (404, 818), (348, 832), (308, 820),
      (288, 786), (282, 724), (290, 672), (322, 648), (372, 636)],
     TEAL_LIGHT, width=7)
poly([(424, 638), (398, 664), (428, 686), (396, 710), (434, 734),
      (398, 760), (428, 788), (404, 818), (380, 806), (374, 762),
      (408, 732), (372, 708), (402, 684), (374, 660), (400, 648)],
     TEAL_DARK, outline=None)
poly([(600, 638), (626, 664), (596, 686), (628, 710), (590, 734),
      (626, 760), (596, 788), (620, 818), (676, 832), (716, 820),
      (736, 786), (742, 724), (734, 672), (702, 648), (652, 636)],
     TEAL_LIGHT, width=7)
poly([(600, 638), (626, 664), (596, 686), (628, 710), (590, 734),
      (626, 760), (596, 788), (620, 818), (644, 806), (650, 762),
      (616, 732), (652, 708), (622, 684), (650, 660), (624, 648)],
     TEAL_DARK, outline=None)
# Curling fabric flaps where the rip peeled back at the bottom
# corners, lighter underside showing.
poly([(428, 788), (466, 798), (444, 832), (404, 818)], TEAL, width=6)
poly([(596, 788), (558, 798), (580, 832), (620, 818)], TEAL, width=6)
line([(428, 788), (444, 832)], fill=TEAL_DEEP, width=5)
line([(596, 788), (580, 832)], fill=TEAL_DEEP, width=5)
# Burst seam stitching: cream dashes marching along each half's
# surviving outer seam, plus a few popped stitches near the rip.
for x, y in ((314, 678), (306, 716), (308, 754), (322, 788)):
    line([(x, y), (x + 5, y + 15)], fill=CREAM, width=4)
for x, y in ((710, 678), (718, 716), (716, 754), (702, 788)):
    line([(x, y), (x - 5, y + 15)], fill=CREAM, width=4)
for x, y in ((378, 668), (384, 722), (622, 668), (616, 722)):
    line([(x, y), (x + 13, y + 9)], fill=CREAM, width=4)
# Soft sheen and a wrinkle crease on each surviving half.
arc(300, 664, 384, 780, 110, 250, fill=(110, 205, 195), width=7)
arc(640, 664, 724, 780, 290, 70, fill=(110, 205, 195), width=7)
arc(316, 700, 392, 806, 100, 215, fill=TEAL_DARK, width=5)
arc(632, 700, 708, 806, 325, 80, fill=TEAL_DARK, width=5)

# His tail, draped in front over the right cushion half and the
# fluff pile: a feathered golden plume he is pointedly not
# wagging. Drawn here so it is no longer lost behind the cushion.
poly([(632, 812), (660, 792), (692, 772), (720, 752), (748, 730),
      (782, 724), (778, 750), (790, 772), (798, 786), (776, 800),
      (764, 806), (772, 824), (748, 834), (728, 836), (716, 854),
      (692, 846), (676, 842), (656, 844), (646, 838)], GOLD, width=7)
poly([(682, 788), (738, 750), (766, 746), (742, 788), (694, 808)],
     GOLD_LIGHT, outline=None)
arc(656, 758, 790, 856, 300, 75, fill=GOLD_DARK, width=6)
arc(690, 744, 792, 838, 305, 65, fill=GOLD_DARK, width=5)

# Sofa arms in front, with stuffing piled on top of both.
for x0, x1 in ((76, 238), (786, 948)):
    rrect(x0, 536, x1, 880, 58, TEAL, width=8)
    ellipse(x0 + 14, 536, x1 - 14, 646, TEAL_LIGHT, width=6)
    line([(x0 + 34, 800), (x1 - 34, 800)], fill=TEAL_DEEP, width=5)
# Wooden sofa legs.
for x in (150, 836):
    poly([(x, 876), (x + 38, 876), (x + 30, 932), (x + 8, 932)],
         (120, 76, 42), width=6)

# ------------------------------------------------------ fluff, everywhere
fluff(158, 548, 44, seed=6)      # piled on the left arm
fluff(866, 544, 48, seed=7)      # piled on the right arm
fluff(344, 730, 34, seed=8)      # spilling over the left cushion half
fluff(680, 726, 34, seed=9)      # spilling over the right cushion half
fluff(512, 232, 40, seed=10)     # a hat. He has no idea how it got there
fluff(566, 420, 17, seed=11)     # one tuft stuck beside his nose
fluff(438, 824, 15, seed=12)     # and one stuck to his paw
fluff(706, 824, 24, seed=13)     # on the tail, clear of its tip
fluff(404, 596, 36, seed=14)     # bursting at his left side
fluff(626, 592, 36, seed=15)     # bursting at his right side

# Drifts on the floor and rug: irregular piles, not a neat border.
fluff(188, 924, 46, seed=16)
fluff(322, 958, 34, seed=17)
fluff(612, 950, 30, seed=20)
fluff(716, 934, 42, seed=18)
fluff(856, 916, 48, seed=19)
fluff(96, 842, 34, seed=21)
fluff(932, 846, 34, seed=22)
fluff(452, 916, 24, seed=29)

# A few puffs still floating mid-air, each trailing one swoosh line.
for cx, cy, r, seed in ((252, 452, 34, 23), (778, 430, 38, 24),
                        (318, 300, 26, 25), (706, 286, 28, 26),
                        (160, 640, 28, 27), (872, 648, 26, 28)):
    arc(cx - r - 52, cy - 8, cx - r + 26, cy + r + 30, 95, 185,
        fill=(170, 140, 105), width=5)
    fluff(cx, cy, r, seed=seed)

# ----------------------------------------------------------------- save
final = img.resize((SIZE, SIZE), Image.LANCZOS)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
final.save(out, optimize=True)
print(f"wrote {out}: {final.size[0]}x{final.size[1]}, "
      f"{os.path.getsize(out)} bytes")
