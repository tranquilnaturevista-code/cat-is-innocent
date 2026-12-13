#!/usr/bin/env python3
"""Render entry.png: a serenely innocent white cat, halo tilted, one paw
raised as if swearing an oath -- the raised paw is coated in strawberry
jam, a trail of huge red pawprints leads from a tipped jam jar straight
to her, and there is jam on her nose. No words; the clue is the joke.

Drawn with Pillow at 2x and downscaled to 1024x1024. Deterministic.
"""
from PIL import Image, ImageDraw
import math

S = 2  # supersample
W = 1024 * S
img = Image.new("RGB", (W, W), (23, 63, 74))          # deep teal wall
d = ImageDraw.Draw(img, "RGBA")

def sc(v): return v * S
def box(x0, y0, x1, y1): return [sc(x0), sc(y0), sc(x1), sc(y1)]
def ell(x, y, rx, ry, **kw): d.ellipse(box(x-rx, y-ry, x+rx, y+ry), **kw)
def line(pts, **kw): d.line([(sc(x), sc(y)) for x, y in pts], **kw)
def poly(pts, **kw): d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)

WALL = (23, 63, 74); FLOOR = (238, 226, 196); RUG = (44, 96, 110)
CAT = (250, 248, 243); SHADE = (222, 218, 210); GREY = (120, 128, 138)
INK = (38, 42, 48); PINK = (244, 150, 160); JAM = (196, 22, 42)
JAM_D = (150, 12, 32); GOLD = (250, 196, 64)

# --- room: floor, rug, a soft spotlight of innocence behind the cat ---
d.rectangle(box(0, 700, 1024, 1024), fill=FLOOR)
line([(0, 700), (1024, 700)], fill=(200, 186, 152), width=sc(6))
ell(640, 430, 380, 380, fill=(34, 84, 96))            # halo-glow backdrop disc
ell(640, 430, 380, 380, outline=(52, 108, 120), width=sc(8))
ell(640, 912, 370, 108, fill=RUG)                      # rug under cat
ell(640, 912, 370, 108, outline=(32, 74, 86), width=sc(8))
ell(640, 912, 308, 82, outline=(84, 140, 152), width=sc(6))

# --- the evidence, part 1: tipped strawberry-jam jar, bottom left ---
# jam pool spilling out
for (x, y, rx, ry) in [(300, 880, 150, 44), (390, 900, 110, 34), (215, 905, 90, 30)]:
    ell(x, y, rx, ry, fill=JAM)
ell(330, 868, 90, 24, fill=(216, 44, 64))
# jar body on its side (rotated layer)
jar = Image.new("RGBA", (sc(340), sc(300)), (0, 0, 0, 0))
jd = ImageDraw.Draw(jar)
jd.rounded_rectangle([sc(30), sc(60), sc(270), sc(250)], radius=sc(36),
                     fill=(214, 236, 238, 235), outline=(150, 190, 196), width=sc(9))
jd.rounded_rectangle([sc(55), sc(88), sc(245), sc(222)], radius=sc(26), fill=JAM)
jd.ellipse([sc(80), sc(105), sc(150), sc(160)], fill=(226, 70, 88))   # jam sheen / berry
jd.ellipse([sc(160), sc(150), sc(215), sc(200)], fill=JAM_D)
jd.rectangle([sc(255), sc(78), sc(305), sc(232)], fill=(196, 226, 230, 255),
             outline=(150, 190, 196), width=sc(8))                     # jar mouth
jd.ellipse([sc(278), sc(78), sc(330), sc(232)], fill=JAM, outline=(150, 190, 196), width=sc(8))
jd.rounded_rectangle([sc(85), sc(105), sc(215), sc(215)], radius=sc(18), fill=(252, 246, 226))
jd.polygon([(sc(150), sc(200)), (sc(118), sc(150)), (sc(132), sc(128)), (sc(168), sc(128)), (sc(182), sc(150))], fill=JAM)
jd.polygon([(sc(150), sc(138)), (sc(128), sc(118)), (sc(172), sc(118))], fill=(62, 150, 74))
jar = jar.rotate(24, resample=Image.BICUBIC, expand=True)
img.paste(jar, (sc(28), sc(640)), jar)
d = ImageDraw.Draw(img, "RGBA")
# lid, flung aside
ell(150, 952, 58, 20, fill=GOLD, outline=(196, 140, 30), width=sc(6))
ell(150, 946, 44, 13, fill=(252, 214, 110))

# --- the evidence, part 2: huge red pawprints, jar -> cat ---
def pawprint(x, y, size, angle, colour=JAM):
    layer = Image.new("RGBA", (sc(size*2), sc(size*2)), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    c = size
    ld.ellipse([sc(c-size*0.40), sc(c-size*0.12), sc(c+size*0.40), sc(c+size*0.52)], fill=colour+(255,))
    for dx, dy, r in [(-0.48, -0.30, 0.19), (-0.17, -0.44, 0.21), (0.17, -0.44, 0.21), (0.48, -0.30, 0.19)]:
        ld.ellipse([sc(c+dx*size-r*size), sc(c+dy*size-r*size),
                    sc(c+dx*size+r*size), sc(c+dy*size+r*size)], fill=colour+(255,))
    layer = layer.rotate(angle, resample=Image.BICUBIC, expand=True)
    img.paste(layer, (sc(x)-layer.width//2, sc(y)-layer.height//2), layer)

# --- the cat: sitting primly, far too calm ---
CX = 655
# tail curling round the side, tip neat
line([(CX+190, 880), (CX+300, 905), (CX+330, 845)],
     fill=CAT, width=sc(58), joint="curve")
ell(CX+330, 838, 30, 30, fill=GREY)                   # grey tail tip
# body
ell(CX, 745, 225, 215, fill=CAT)
ell(CX, 790, 150, 150, fill=(255, 255, 252))          # chest
# haunches
ell(CX-195, 855, 92, 78, fill=CAT)
ell(CX+195, 855, 92, 78, fill=CAT)
# front legs straight down, paws together like a statue
for dx in (-58, 58):
    d.rounded_rectangle(box(CX+dx-42, 720, CX+dx+42, 918), radius=sc(40), fill=CAT,
                        outline=SHADE, width=sc(5))
    ell(CX+dx, 918, 52, 30, fill=CAT, outline=SHADE, width=sc(5))
    for t in (-18, 0, 18):
        line([(CX+dx+t, 906), (CX+dx+t, 928)], fill=SHADE, width=sc(5))
# grey saddle patch

# ears
poly([(CX-205, 330), (CX-235, 120), (CX-60, 215)], fill=CAT)
poly([(CX+205, 330), (CX+235, 120), (CX+60, 215)], fill=CAT)
poly([(CX-188, 300), (CX-205, 165), (CX-95, 228)], fill=PINK)
poly([(CX+188, 300), (CX+205, 165), (CX+95, 228)], fill=PINK)
# head
ell(CX, 400, 238, 208, fill=CAT)
ell(CX-128, 242, 54, 36, fill=GREY)                   # forehead patch

# face: eyes shut in saintly serenity, tiny composed smile
for dx in (-105, 105):
    d.arc(box(CX+dx-58, 360, CX+dx+58, 440), start=15, end=165, fill=INK, width=sc(13))
for dx in (-105, 105):                                # raised innocent brows
    d.arc(box(CX+dx-52, 318, CX+dx+52, 378), start=200, end=340, fill=GREY, width=sc(9))
# muzzle + jam all over the nose (the giveaway on her face)
ell(CX, 512, 86, 56, fill=(255, 255, 252))
poly([(CX-26, 478), (CX+26, 478), (CX, 512)], fill=PINK)
for (x, y, rx, ry) in [(CX+34, 500, 30, 22), (CX+62, 522, 20, 15)]:
    ell(x, y, rx, ry, fill=JAM)
ell(CX+42, 490, 11, 8, fill=(226, 70, 88))
d.arc(box(CX-52, 500, CX+2, 552), start=20, end=150, fill=INK, width=sc(9))   # smile L
d.arc(box(CX-2, 500, CX+52, 552), start=30, end=160, fill=INK, width=sc(9))   # smile R
ell(CX-168, 492, 40, 24, fill=(250, 196, 196))        # blush
ell(CX+168, 492, 40, 24, fill=(250, 196, 196))
# whiskers; one on the jam side droops with a red drop on its tip
for sgn, droop in [(-1, 0), (1, 0)]:
    for i, dy in enumerate((-26, 2, 30)):
        end_y = 500 + dy + (46 if (sgn > 0 and i == 2) else 0)
        line([(CX+sgn*70, 498+dy//2), (CX+sgn*252, end_y)], fill=(170, 176, 184), width=sc(6))
ell(CX+252, 578, 15, 21, fill=JAM)                    # jam drop on whisker tip

# pawprints in the foreground, over the rug: jar -> cat, unmissable
pawprint(408, 948, 46, -16)
pawprint(532, 978, 48, 12)
pawprint(660, 952, 48, -10)
pawprint(788, 980, 46, 14)
d = ImageDraw.Draw(img, "RGBA")

# --- raised paw, swearing innocence; its pad is coated in jam ---
line([(CX-205, 690), (CX-300, 560), (CX-318, 452)], fill=CAT, width=sc(78), joint="curve")
ell(CX-322, 418, 66, 76, fill=CAT, outline=SHADE, width=sc(6))
# jam paw-pad print facing the viewer
ell(CX-322, 442, 34, 40, fill=JAM)
for dx, dy in [(-46, -34), (-16, -52), (16, -52), (46, -34)]:
    ell(CX-322+dx, 418+dy, 15, 19, fill=JAM)
ell(CX-336, 428, 12, 16, fill=(226, 70, 88))

# --- halo, tilted just slightly too much ---
halo = Image.new("RGBA", (sc(460), sc(170)), (0, 0, 0, 0))
hd = ImageDraw.Draw(halo)
hd.ellipse([sc(30), sc(35), sc(430), sc(135)], outline=GOLD+(255,), width=sc(26))
hd.ellipse([sc(30), sc(35), sc(430), sc(135)], outline=(255, 226, 140, 255), width=sc(9))
halo = halo.rotate(-11, resample=Image.BICUBIC, expand=True)
img.paste(halo, (sc(CX)-halo.width//2, sc(38)), halo)
d = ImageDraw.Draw(img, "RGBA")
# two tiny sparkles of purity
for (x, y, r) in [(CX-300, 210, 26), (CX+318, 300, 20)]:
    poly([(x, y-r), (x+r//4, y-r//4), (x+r, y), (x+r//4, y+r//4),
          (x, y+r), (x-r//4, y+r//4), (x-r, y), (x-r//4, y-r//4)], fill=(255, 236, 170))

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
