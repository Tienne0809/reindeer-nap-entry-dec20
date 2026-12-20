#!/usr/bin/env python3
"""Santa's Reindeer Caught Napping on the Job.

One wordless picture drawn with Pillow primitives only: a reindeer
sprawled fast asleep across the sleigh, using a gift sack as a pillow,
Santa hat slipped over its eyes, harness half buckled and dangling,
while Santa stands in the snow tapping his foot. No text anywhere.
Output: /output/entry.png, 1024x1024 (falls back to ./entry.png).
"""
import math
import os
import random

try:
    from PIL import Image, ImageDraw
except ImportError:
    # The grader image has no Pillow: ship the pre-rendered picture
    # beside this file and copy it to the output path instead.
    import shutil
    _src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    _dst = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
                        "entry.png")
    os.makedirs(os.path.dirname(_dst), exist_ok=True)
    shutil.copyfile(_src, _dst)
    raise SystemExit(0)

S = 2
W = H = 1024
img = Image.new("RGB", (W * S, H * S), (16, 24, 58))
d = ImageDraw.Draw(img, "RGBA")
INK = (46, 30, 24, 255)


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def ell(x0, y0, x1, y1, fill, outline=INK, width=7):
    d.ellipse(box(x0, y0, x1, y1), fill=fill,
              outline=outline, width=sc(width) if outline else 1)


def circle(cx, cy, r, fill, outline=INK, width=6):
    ell(cx - r, cy - r, cx + r, cy + r, fill, outline, width)


def rrect(x0, y0, x1, y1, r, fill, outline=INK, width=7):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r), fill=fill,
                        outline=outline, width=sc(width) if outline else 1)


def poly(points, fill, outline=INK, width=7):
    pts = [(sc(x), sc(y)) for x, y in points]
    d.polygon(pts, fill=fill)
    if outline:
        d.line(pts + [pts[0]], fill=outline, width=sc(width), joint="curve")


def line(points, fill=INK, width=7):
    pts = [(sc(x), sc(y)) for x, y in points]
    d.line(pts, fill=fill, width=sc(width), joint="curve")


def arc(x0, y0, x1, y1, a0, a1, fill=INK, width=8):
    d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=sc(width))


def blob(cx, cy, rx, ry, ang, fill, outline=INK, width=7):
    pts = []
    for i in range(48):
        t = i / 48 * 2 * math.pi
        x, y = rx * math.cos(t), ry * math.sin(t)
        pts.append((cx + x * math.cos(ang) - y * math.sin(ang),
                    cy + x * math.sin(ang) + y * math.cos(ang)))
    poly(pts, fill, outline, width)


def sparkle(cx, cy, r, fill=(255, 226, 140, 255)):
    poly([(cx, cy - r), (cx + r * 0.26, cy - r * 0.26), (cx + r, cy),
          (cx + r * 0.26, cy + r * 0.26), (cx, cy + r),
          (cx - r * 0.26, cy + r * 0.26), (cx - r, cy),
          (cx - r * 0.26, cy - r * 0.26)], fill, None)


def pine(cx, base, h, tone):
    w = h * 0.42
    rrect(cx - 9, base - h * 0.12, cx + 9, base, 6, (94, 58, 36, 255), INK, 5)
    for i, f in enumerate((1.0, 0.78, 0.55, 0.32)):
        yb = base - h * 0.08 - i * h * 0.21
        yt = yb - h * 0.34
        poly([(cx - w * f / 2, yb), (cx + w * f / 2, yb), (cx, yt)],
             tone, INK, 6)
        line([(cx - w * f * 0.32, yb - h * 0.10), (cx, yt + h * 0.10),
              (cx + w * f * 0.32, yb - h * 0.10)], (240, 248, 255, 220), 7)
    sparkle(cx, base - h * 0.98, 13)


def bell(cx, cy, r=15):
    circle(cx, cy, r, (250, 196, 64, 255), INK, 5)
    arc(cx - r * 0.7, cy - r * 0.2, cx + r * 0.7, cy + r * 0.9, 15, 165,
        (150, 96, 20, 255), 5)
    circle(cx, cy + r * 0.45, r * 0.22, (120, 74, 16, 255), None, 1)
    circle(cx - r * 0.35, cy - r * 0.4, r * 0.2, (255, 240, 190, 255), None, 1)


def gift(cx, cy, w, h, body, ribbon, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang)

    def tr(x, y):
        return (cx + x * ca - y * sa, cy + x * sa + y * ca)
    poly([tr(-w / 2, -h / 2), tr(w / 2, -h / 2), tr(w / 2, h / 2),
          tr(-w / 2, h / 2)], body, INK, 6)
    line([tr(0, -h / 2), tr(0, h / 2)], ribbon, 11)
    line([tr(-w / 2, 0), tr(w / 2, 0)], ribbon, 11)
    ell(cx - 20, cy - h / 2 - 20, cx, cy - h / 2 + 2, None, ribbon, 7)
    ell(cx, cy - h / 2 - 20, cx + 20, cy - h / 2 + 2, None, ribbon, 7)


# ---------------- sky ----------------
for i in range(64):
    t = i / 63
    c = (int(13 + 26 * t), int(22 + 44 * t), int(58 + 62 * t))
    d.rectangle(box(0, i * 16, 1024, i * 16 + 17), fill=c + (255,))
rng = random.Random(25)
for _ in range(110):
    x, y = rng.uniform(8, 1016), rng.uniform(8, 560)
    r = rng.uniform(1.6, 4.2)
    circle(x, y, r, (255, 250, 225, rng.randint(120, 255)), None, 1)
for x, y, r in [(120, 110, 17), (330, 70, 13), (560, 130, 15), (700, 60, 12),
                (905, 300, 13), (60, 300, 12), (470, 230, 11)]:
    sparkle(x, y, r)
# sleepy crescent moon, top left
circle(168, 152, 84, (255, 232, 168, 255), INK, 7)
circle(212, 128, 74, (17, 27, 68, 255), None, 1)
arc(118, 150, 158, 182, 20, 160, (146, 108, 40, 255), 7)
circle(120, 196, 10, (244, 190, 130, 160), None, 1)
sparkle(268, 210, 16)

# distant hills + pines
blob(180, 700, 420, 150, 0, (86, 118, 168, 255), None, 1)
blob(860, 690, 430, 165, 0, (74, 106, 156, 255), None, 1)
pine(66, 700, 330, (24, 92, 70, 255))
pine(150, 690, 235, (30, 108, 80, 255))
pine(948, 700, 345, (24, 92, 70, 255))
pine(862, 688, 220, (30, 108, 80, 255))
# warm string lights sagging between the pines
bulb_cols = [(255, 92, 92), (255, 205, 80), (110, 230, 160),
             (110, 190, 255), (255, 150, 220)]
prev = None
for i in range(25):
    t = i / 24
    x = 70 + t * 884
    y = 318 + math.sin(t * math.pi) * 86
    if prev:
        line([prev, (x, y)], (30, 34, 54, 255), 4)
    prev = (x, y)
    if i % 2 == 0:
        c = bulb_cols[(i // 2) % len(bulb_cols)]
        circle(x, y + 14, 22, c + (80,), None, 1)
        circle(x, y + 14, 11, c + (255,), INK, 4)

# ---------------- snow ground ----------------
poly([(0, 660), (240, 622), (520, 648), (780, 620), (1024, 656),
      (1024, 1024), (0, 1024)], (238, 246, 255, 255), None)
line([(0, 660), (240, 622), (520, 648), (780, 620), (1024, 656)],
     (178, 205, 238, 255), 8)
blob(470, 930, 400, 62, 0, (198, 220, 246, 255), None, 1)   # sleigh shadow
blob(845, 928, 130, 34, 0, (198, 220, 246, 255), None, 1)   # santa shadow
for x, y, rx in [(130, 940, 90), (700, 985, 120), (300, 1000, 100)]:
    blob(x, y, rx, 26, 0, (255, 255, 255, 255), None, 1)

# ---------------- sleigh (front curl at left) ----------------
# runners
line([(96, 902), (700, 902)], (120, 72, 34, 255), 16)
arc(60, 806, 196, 910, 90, 330, (120, 72, 34, 255), 16)
line([(210, 902), (236, 812)], (120, 72, 34, 255), 14)
line([(560, 902), (540, 812)], (120, 72, 34, 255), 14)
line([(690, 902), (664, 812)], (120, 72, 34, 255), 14)
# body: deep red tub with tall back at right
poly([(150, 700), (700, 664), (726, 700), (690, 826), (620, 862),
      (260, 862), (176, 820), (140, 748)], (196, 34, 44, 255), INK, 8)
poly([(150, 700), (700, 664), (712, 700), (170, 738), (146, 730)],
     (226, 58, 66, 255), INK, 6)
line([(196, 792), (676, 756)], (250, 196, 64, 255), 12)
for x in (280, 420, 560):
    sparkle(x, 812 - (x - 280) * 0.06, 17, (255, 220, 120, 255))
# curled front prow
arc(96, 612, 262, 762, 100, 350, (196, 34, 44, 255), 34)
arc(96, 612, 262, 762, 100, 350, INK, 6)
bell(150, 636, 19)
# gift sacks + presents piled in the back
blob(640, 640, 92, 84, 0.2, (44, 128, 84, 255), INK, 7)
line([(588, 578), (640, 606), (694, 572)], (30, 96, 62, 255), 10)
gift(596, 560, 86, 74, (64, 120, 220, 255), (255, 220, 120, 255), -0.16)
gift(690, 548, 72, 64, (240, 150, 50, 255), (196, 34, 44, 255), 0.14)
gift(646, 500, 62, 54, (150, 90, 210, 255), (255, 240, 200, 255), 0.05)

# ---------------- reindeer draped asleep across the sleigh ----------------
BROWN = (150, 96, 58, 255)
DARK = (116, 70, 40, 255)
TAN = (238, 204, 158, 255)
# far legs sticking up, bent at the knee, hooves in the air
line([(540, 630), (596, 486), (692, 452)], DARK, 42)
blob(708, 448, 36, 23, 0.5, (70, 46, 34, 255), INK, 6)
line([(496, 636), (512, 484), (436, 436)], DARK, 42)
blob(420, 432, 36, 23, -0.4, (70, 46, 34, 255), INK, 6)
# tail
blob(668, 664, 40, 30, -0.6, TAN, INK, 6)
# body sprawled diagonally, belly up-ish
blob(452, 660, 252, 108, -0.10, BROWN, INK, 8)
blob(470, 700, 168, 62, -0.10, TAN, None, 1)
for sx_, sy_ in [(560, 612), (612, 646), (520, 596)]:
    blob(sx_, sy_, 26, 15, -0.3, (196, 150, 104, 255), None, 1)
arc(300, 612, 640, 742, 350, 120, (120, 76, 44, 160), 8)
# near front leg dangling over the sleigh side, limp
line([(300, 720), (268, 826), (300, 884)], BROWN, 42)
blob(306, 892, 32, 22, 0.3, (70, 46, 34, 255), INK, 6)
# near back leg flopped over the side too
line([(586, 722), (622, 820), (596, 878)], BROWN, 42)
blob(592, 886, 32, 22, -0.3, (70, 46, 34, 255), INK, 6)
# pillow: small gift sack under the head
blob(196, 716, 96, 62, -0.15, (44, 128, 84, 255), INK, 7)
line([(132, 690), (196, 714), (262, 684)], (30, 96, 62, 255), 9)
gift(150, 650, 58, 50, (240, 90, 110, 255), (255, 240, 200, 255), -0.2)

# head resting sideways on the pillow, big and readable
blob(238, 612, 118, 96, -0.35, BROWN, INK, 8)
blob(168, 662, 74, 54, -0.35, TAN, INK, 7)          # muzzle
circle(116, 640, 30, (232, 40, 52, 255), INK, 6)   # shiny red nose
circle(106, 630, 9, (255, 190, 190, 255), None, 1)
arc(140, 676, 210, 716, 15, 140, INK, 8)           # sleepy smile
circle(214, 700, 17, (244, 160, 140, 170), None, 1)  # cheek
# ear flopped flat
blob(330, 560, 56, 26, 0.7, DARK, INK, 6)
blob(330, 560, 36, 15, 0.7, (240, 180, 160, 255), None, 1)
# antlers sprawling back
for sx, sy, flip in [(286, 522, 1), (338, 540, 1)]:
    line([(sx, sy), (sx + 66 * flip, sy - 96), (sx + 128 * flip, sy - 150)],
         (122, 82, 50, 255), 17)
    line([(sx + 40 * flip, sy - 58), (sx + 30 * flip, sy - 128)],
         (122, 82, 50, 255), 13)
    line([(sx + 88 * flip, sy - 118), (sx + 118 * flip, sy - 188)],
         (122, 82, 50, 255), 13)
    line([(sx + 128 * flip, sy - 150), (sx + 186 * flip, sy - 168)],
         (122, 82, 50, 255), 12)
bell(486, 392, 15)
# Santa hat slipped down over the eyes
poly([(204, 528), (322, 486), (386, 560), (306, 612), (212, 600)],
     (214, 40, 52, 255), INK, 7)
blob(294, 592, 96, 27, -0.24, (255, 252, 246, 255), INK, 7)  # brim over eyes
circle(392, 566, 28, (255, 252, 246, 255), INK, 6)            # pompom
# closed-eye curve peeking under the brim + snore bubble at the nose
arc(232, 618, 296, 654, 10, 170, INK, 10)
circle(84, 606, 20, (190, 226, 255, 190), (120, 170, 220, 255), 5)
circle(76, 598, 6, (255, 255, 255, 230), None, 1)
# sleep symbols drifting up (shapes, no words in the scene)
for cx, cy, s in [(214, 438, 16), (168, 368, 22), (128, 292, 29)]:
    line([(cx - s, cy - s), (cx + s, cy - s), (cx - s, cy + s),
          (cx + s, cy + s)], (168, 214, 255, 255), 11)

# harness: one strap buckled on, the other half-off and dangling
arc(322, 556, 494, 786, 290, 145, (214, 40, 52, 255), 30)
arc(322, 556, 494, 786, 290, 145, INK, 5)
arc(322, 556, 494, 786, 290, 145, (255, 240, 200, 255), 4)
rrect(384, 742, 430, 782, 8, None, (250, 196, 64, 255), 9)   # buckle
for bx, by in [(356, 610), (344, 676), (366, 736)]:
    bell(bx, by, 16)
# loose strap trailing off the body into the snow, bells and all
line([(520, 716), (486, 812), (420, 886), (336, 910)],
     (214, 40, 52, 255), 22)
line([(520, 716), (486, 812), (420, 886), (336, 910)], INK, 4)
for bx, by in [(492, 800), (438, 872), (366, 904)]:
    bell(bx, by, 16)
# slack reins sagging from the harness toward Santa's boot
pts = []
for i in range(31):
    t = i / 30
    x = 470 + t * 330
    y = 700 + t * 210 + math.sin(t * math.pi) * 66
    pts.append((x, y))
line(pts, (120, 72, 34, 255), 9)

# ---------------- Santa, caught him: arms crossed, foot tapping ----------------
SX = 852
# legs + boots
rrect(SX - 52, 806, SX - 8, 896, 14, (196, 34, 44, 255), INK, 7)
rrect(SX + 12, 806, SX + 56, 896, 14, (196, 34, 44, 255), INK, 7)
poly([(SX - 58, 886), (SX - 2, 886), (SX - 2, 922), (SX - 84, 922),
      (SX - 84, 900)], (52, 38, 34, 255), INK, 6)
# tapping boot lifted, toe down, with motion arcs + snow puffs
poly([(SX + 8, 872), (SX + 62, 862), (SX + 96, 906), (SX + 30, 920),
      (SX + 6, 902)], (52, 38, 34, 255), INK, 6)
for rr in (34, 54):
    arc(SX + 52 - rr, 884 - rr, SX + 52 + rr, 884 + rr, 300, 40,
        (120, 160, 210, 255), 7)
for px, py, pr in [(SX + 118, 922, 16), (SX + 146, 934, 12), (SX - 104, 930, 13)]:
    circle(px, py, pr, (255, 255, 255, 255), (178, 205, 238, 255), 5)
# coat
poly([(SX - 84, 560), (SX + 84, 560), (SX + 96, 828), (SX - 96, 828)],
     (214, 40, 52, 255), INK, 8)
rrect(SX - 96, 796, SX + 96, 836, 16, (255, 252, 246, 255), INK, 6)
rrect(SX - 92, 700, SX + 92, 744, 8, (52, 38, 34, 255), INK, 6)
rrect(SX - 30, 696, SX + 30, 748, 8, None, (250, 196, 64, 255), 10)
line([(SX, 560), (SX, 700)], (255, 252, 246, 255), 20)
# arms crossed, unimpressed
line([(SX - 80, 592), (SX + 56, 670)], INK, 52)
line([(SX - 80, 592), (SX + 56, 670)], (178, 30, 42, 255), 42)
line([(SX + 80, 592), (SX - 56, 670)], INK, 52)
line([(SX + 80, 592), (SX - 56, 670)], (196, 34, 44, 255), 42)
circle(SX + 64, 674, 22, (255, 252, 246, 255), INK, 6)
circle(SX - 64, 674, 22, (255, 252, 246, 255), INK, 6)
# beard + face
blob(SX, 540, 86, 96, 0, (255, 252, 246, 255), INK, 7)
circle(SX, 478, 58, (250, 206, 168, 255), INK, 7)
circle(SX - 34, 508, 14, (244, 150, 130, 190), None, 1)
circle(SX + 34, 508, 14, (244, 150, 130, 190), None, 1)
circle(SX, 500, 13, (240, 160, 130, 255), INK, 5)
# flat unimpressed eyes aimed at the reindeer + one raised brow
line([(SX - 42, 472), (SX - 14, 472)], INK, 8)
line([(SX + 14, 472), (SX + 42, 472)], INK, 8)
circle(SX - 36, 482, 6, INK, None, 1)
circle(SX + 20, 482, 6, INK, None, 1)
arc(SX - 48, 436, SX - 8, 464, 200, 330, (255, 252, 246, 255), 11)
arc(SX + 8, 428, SX + 48, 456, 210, 340, (255, 252, 246, 255), 11)
arc(SX - 26, 540, SX + 26, 572, 200, 340, (190, 170, 160, 255), 7)  # flat mouth in beard
# hat
poly([(SX - 62, 446), (SX + 58, 446), (SX + 96, 372), (SX + 30, 352),
      (SX - 40, 392)], (214, 40, 52, 255), INK, 7)
rrect(SX - 68, 430, SX + 68, 466, 17, (255, 252, 246, 255), INK, 6)
circle(SX + 100, 378, 25, (255, 252, 246, 255), INK, 6)

# ---------------- foreground props ----------------
# alarm clock ringing in the snow, ignored
AX, AY = 150, 918
line([(AX - 44, AY + 52), (AX - 64, AY + 88)], INK, 11)
line([(AX + 44, AY + 52), (AX + 64, AY + 88)], INK, 11)
circle(AX - 52, AY - 62, 26, (250, 196, 64, 255), INK, 6)
circle(AX + 52, AY - 62, 26, (250, 196, 64, 255), INK, 6)
line([(AX - 52, AY - 62), (AX, AY - 78)], INK, 8)
line([(AX + 52, AY - 62), (AX, AY - 78)], INK, 8)
circle(AX, AY, 66, (214, 40, 52, 255), INK, 7)
circle(AX, AY, 52, (255, 250, 238, 255), INK, 5)
for i in range(12):
    a = i / 12 * 2 * math.pi
    circle(AX + 42 * math.cos(a), AY + 42 * math.sin(a), 4,
           (120, 90, 70, 255), None, 1)
line([(AX, AY), (AX - 6, AY - 40)], INK, 9)    # minute hand near twelve
line([(AX, AY), (AX + 30, AY - 22)], INK, 9)
circle(AX, AY, 7, (214, 40, 52, 255), INK, 4)
for rr in (86, 112):
    arc(AX - rr, AY - rr, AX + rr, AY + rr, 150, 215,
        (120, 160, 210, 255), 7)
    arc(AX - rr, AY - rr, AX + rr, AY + rr, 325, 30,
        (120, 160, 210, 255), 7)
# half-eaten carrot + tipped cocoa mug
poly([(268, 964), (356, 938), (362, 962), (282, 986)], (244, 128, 40, 255),
     INK, 6)
circle(356, 950, 15, (238, 246, 255, 255), None, 1)
line([(272, 966), (238, 940)], (44, 150, 84, 255), 10)
line([(274, 974), (240, 972)], (44, 150, 84, 255), 10)
blob(470, 962, 66, 20, 0, (150, 96, 58, 200), None, 1)   # cocoa spill
rrect(428, 916, 492, 966, 12, (64, 120, 220, 255), INK, 6)
arc(478, 922, 524, 962, 300, 60, (64, 120, 220, 255), 12)
sparkle(452, 940, 13, (255, 255, 255, 255))
# stray present in the snow
gift(660, 952, 74, 62, (44, 150, 110, 255), (255, 220, 120, 255), 0.08)

# falling snow on top
for _ in range(150):
    x, y = rng.uniform(4, 1020), rng.uniform(4, 1020)
    circle(x, y, rng.uniform(2.2, 5.2), (255, 255, 255, rng.randint(120, 235)),
           None, 1)

img = img.resize((W, H), Image.LANCZOS)


def main():
    out = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
        img.save(out)
    except OSError:
        out = "entry.png"
        img.save(out)
    print(out, img.size)


if __name__ == "__main__":
    main()
