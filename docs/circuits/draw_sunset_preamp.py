#!/usr/bin/env python3
"""Draws the Sunset-style preamp schematic as an SVG.

Source for assets/sunset_preamp.svg. Usage: python3 draw_sunset_preamp.py [output.svg]
Topology and values follow docs/circuits/sunset_preamp.cir and docs/design/README.md.
Q1 to Q4 here are J1 to J4 in the netlist. Nothing has been simulated or built.
"""
import math, sys

W, H = 1440, 720
out = []
def add(s): out.append(s)
def line(pts, w=2):
    add('<polyline points="%s" fill="none" stroke="#222" stroke-width="%s" stroke-linejoin="round"/>'
        % (' '.join('%g,%g' % p for p in pts), w))
def dot(x, y): add('<circle cx="%g" cy="%g" r="3.6" fill="#222"/>' % (x, y))
def text(x, y, s, size=13, anchor='start', weight='normal', fill='#222', style='normal'):
    add('<text x="%g" y="%g" font-size="%s" text-anchor="%s" font-weight="%s" fill="%s" font-style="%s">%s</text>'
        % (x, y, size, anchor, weight, fill, style, s))
def label(x, y, name, val=None, anchor='start'):
    text(x, y, name, 13, anchor, 'bold')
    if val: text(x, y + 15, val, 12, anchor, fill='#444')
def tri(p, q, r): add('<polygon points="%g,%g %g,%g %g,%g" fill="#222"/>' % (*p, *q, *r))

def resistor_v(x, y1, y2):
    n, amp = 6, 7
    ya, yb = y1 + 10, y2 - 10
    pts = [(x, y1), (x, ya)]
    for i in range(n):
        pts.append((x + (amp if i % 2 == 0 else -amp), ya + (yb - ya) * (i + 0.5) / n))
    line(pts + [(x, yb), (x, y2)])

def resistor_h(x1, x2, y, var=False):
    n, amp = 6, 7
    xa, xb = x1 + 10, x2 - 10
    pts = [(x1, y), (xa, y)]
    for i in range(n):
        pts.append((xa + (xb - xa) * (i + 0.5) / n, y + (amp if i % 2 == 0 else -amp)))
    line(pts + [(xb, y), (x2, y)])
    if var:  # variable-resistor (rheostat) arrow
        line([(xa - 2, y + 16), (xb + 2, y - 16)], 1.6)
        tri((xb + 2, y - 16), (xb - 9, y - 14), (xb - 3, y - 6))

def cap_h(x1, x2, y, pol=None):
    xm = (x1 + x2) / 2
    line([(x1, y), (xm - 4, y)]); line([(xm + 4, y), (x2, y)])
    line([(xm - 4, y - 12), (xm - 4, y + 12)], 2.6); line([(xm + 4, y - 12), (xm + 4, y + 12)], 2.6)
    if pol == 'left': text(xm - 16, y - 8, '+', 14, 'middle', 'bold')
    if pol == 'right': text(xm + 16, y - 8, '+', 14, 'middle', 'bold')

def cap_v(x, y1, y2):
    ym = (y1 + y2) / 2
    line([(x, y1), (x, ym - 4)]); line([(x, ym + 4), (x, y2)])
    line([(x - 12, ym - 4), (x + 12, ym - 4)], 2.6); line([(x - 12, ym + 4), (x + 12, ym + 4)], 2.6)

def ground(x, y):
    line([(x, y), (x, y + 8)]); line([(x - 12, y + 8), (x + 12, y + 8)])
    line([(x - 8, y + 13), (x + 8, y + 13)]); line([(x - 4, y + 18), (x + 4, y + 18)])

def jfet(cx, cy, name):  # N-channel, gate arrow towards the channel
    line([(cx - 40, cy), (cx - 12, cy)])
    tri((cx - 1, cy), (cx - 13, cy - 5.5), (cx - 13, cy + 5.5))
    line([(cx, cy - 26), (cx, cy + 26)], 2.8)
    line([(cx, cy - 22), (cx + 20, cy - 22), (cx + 20, cy - 50)])
    line([(cx, cy + 22), (cx + 20, cy + 22), (cx + 20, cy + 50)])
    text(cx + 34, cy + 4, name, 13, 'start', 'bold')

def npn(bx, by, name):
    line([(bx, by), (bx + 30, by)]); line([(bx + 30, by - 24), (bx + 30, by + 24)], 2.8)
    line([(bx + 30, by - 12), (bx + 70, by - 38), (bx + 70, by - 50)])
    sx, sy, ex, ey = bx + 30, by + 12, bx + 70, by + 38
    line([(sx, sy), (ex, ey), (ex, ey + 12)])
    ux, uy = ex - sx, ey - sy; L = math.hypot(ux, uy); ux, uy = ux / L, uy / L
    tx, ty = sx + 0.93 * (ex - sx), sy + 0.93 * (ey - sy); px, py = -uy, ux
    tri((tx, ty), (tx - 11 * ux + 5 * px, ty - 11 * uy + 5 * py), (tx - 11 * ux - 5 * px, ty - 11 * uy - 5 * py))
    text(bx + 84, by + 4, name, 13, 'start', 'bold')

def vb(x, y):  # bias-reference tag
    line([(x, y), (x, y - 14)]); text(x, y - 19, 'Vb', 12, 'middle', 'bold')

add('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="DejaVu Sans, Arial, sans-serif">' % (W, H, W, H))
add('<title>Sunset-style preamp schematic</title>')
add('<rect width="100%" height="100%" fill="#fff"/>')
text(30, 32, 'Sunset-style preamp v2: op-amp front end, Drive pot, one J201 block', 16, 'start', 'bold')
text(30, 52, 'Experimental: not simulated in SPICE or built. Source: docs/circuits/sunset_preamp.cir. Q1 to Q4 are J1 to J4 in the netlist; the block is X B.', 12, 'start', fill='#555')

RAIL = 100
add('<g transform="translate(260,0)">')
line([(310, RAIL), (840, RAIL)]); text(322, RAIL - 8, '+VCC (9 V baseline, 24 V alternative)', 13, 'start', 'bold')

# ---- input ----
resistor_v(100, 285, 385); dot(100, 285); ground(100, 385)
label(84, 322, 'Drive', '100k log', 'end')
line([(100, 335), (150, 335)]); tri((100, 335), (114, 329), (114, 341))
cap_h(150, 200, 335); label(158, 366, 'Cin', '100n')
line([(200, 335), (250, 335)]); dot(250, 335)
resistor_v(250, 335, 400); ground(250, 400); label(262, 360, 'Rg1', '1M')

def stage(dx, g, names, rs, rb, cb, rbx_label_side='left'):
    jfet(290 + dx, 335, names[0]); jfet(290 + dx, 235, names[1])
    dot(310 + dx, 285)
    line([(310 + dx, 185), (310 + dx, RAIL)]); dot(310 + dx, RAIL)          # Q2/Q4 drain to rail
    line([(310 + dx, 385), (310 + dx, 395)]); dot(310 + dx, 395)             # source node
    resistor_v(310 + dx, 395, 465); ground(310 + dx, 465)
    label(296 + dx, 424, rs[0], rs[1], 'end')
    line([(250 + dx, 235), (200 + dx, 235)]); dot(200 + dx, 235)             # load gate bias
    resistor_v(200 + dx, 160, 235); vb(200 + dx, 160)
    label(186 + dx, 197, rb[0], rb[1], 'end')
    cap_v(200 + dx, 235, 299); label(214 + dx, 262, cb[0], cb[1])           # bootstrap
    line([(200 + dx, 299), (310 + dx, 299)]); dot(310 + dx, 299)

# stage 1 (Q1 gain, Q2 load)
stage(0, 250, ('Q1', 'Q2'), ('Rs1', '2.2k'), ('Rb2', '470k'), ('Cb1', '220n'))
# stage 2 (Q3 gain, Q4 load), 360 px to the right; Q3 gate pin at x=610
stage(360, 610, ('Q3', 'Q4'), ('Rs3', '2.2k'), ('Rb4', '470k'), ('Cb2', '220n'))
# the stage 2 gain-device gate comes from Cc2, with a 1M leak
line([(610, 335), (520, 335), (520, 285)]); dot(610, 335)
resistor_v(610, 335, 400); ground(610, 400); label(622, 360, 'Rg3', '1M')

# interstage and compensation
line([(310, 285), (400, 285)]); dot(380, 285)
cap_v(380, 285, 455); ground(380, 455); label(394, 362, 'Ccomp', '47 to 100p')
cap_h(400, 450, 285); label(408, 250, 'Cc2', '100n'); line([(450, 285), (520, 285)])

# d3 to follower base
dot(670, 285); line([(670, 285), (730, 285), (730, 335), (770, 335)])

# ---- follower ----
npn(770, 335, 'Q5')
line([(840, 285), (840, RAIL)]); dot(840, RAIL)
line([(840, 385), (840, 410)]); dot(840, 410)
resistor_v(840, 410, 480); ground(840, 480); label(854, 444, 'Re', '1k at 9 V')
text(854, 474, '2.2k at 24 V', 12, 'start', fill='#444')

# ---- output ----
line([(840, 410), (890, 410)]); cap_h(890, 940, 410, 'left'); label(896, 376, 'Cout', '47u')
line([(940, 410), (1080, 410)]); dot(1000, 410); text(1090, 414, 'OUT', 13, 'start', 'bold')
resistor_v(1000, 410, 480); ground(1000, 480); label(1014, 444, 'Rl', '100k')
text(1014, 474, '(amp input)', 12, 'start', fill='#444')

# ---- global feedback ----
line([(840, 410), (800, 410), (800, 580), (750, 580)])
cap_h(700, 750, 580, 'right'); label(706, 546, 'Cf', '10u')
line([(700, 580), (670, 580)]); resistor_h(580, 670, 580); label(600, 546, 'Rf', '22k')
line([(580, 580), (550, 580)]); resistor_h(470, 550, 580, var=True); label(478, 546, 'Gain', '1M pot')
line([(470, 580), (340, 580), (340, 395), (310, 395)])
add('</g>')
# ---- op-amp front end (outside the shifted group) ----
text(30, 262, 'IN', 13, 'start', 'bold'); line([(30, 270), (60, 270)])
cap_h(60, 100, 270); label(62, 236, 'Ci0', '1u')
line([(100, 270), (150, 270)]); dot(125, 270)
resistor_v(125, 205, 270); vb(125, 205); label(139, 228, 'Rb0', '1M')
line([(150, 245), (150, 325), (240, 285), (150, 245)])
text(158, 264, '+', 14, 'start', 'bold'); text(158, 312, '-', 16, 'start', 'bold'); text(176, 292, 'A0', 13, 'start', 'bold')
line([(195, RAIL), (195, 265)]); dot(195, RAIL); line([(195, 305), (195, 340)]); ground(195, 340)
line([(570, RAIL - 0), (570, RAIL)])
line([(195, RAIL), (570, RAIL)])
line([(150, 305), (130, 305), (130, 395)]); dot(130, 395)
line([(240, 285), (360, 285)]); dot(255, 285); line([(255, 285), (255, 395), (130, 395)])
resistor_h(150, 240, 395); label(168, 424, 'Rf0', '30k')
resistor_v(130, 395, 455); label(116, 428, 'Rg0', '10k', 'end')
cap_v(130, 455, 505); label(116, 480, 'Cg0', '22u', 'end'); vb_down = line([(130, 505), (130, 519)]); text(130, 535, 'Vb', 12, 'middle', 'bold')
cap_h(270, 320, 285); label(272, 250, 'Co0', '2.2u')
text(190, 480, 'Gain 4 (12 dB)', 12, 'start', fill='#444')
text(900, 622, 'Global negative feedback to Q1 source: two inversions, so the loop is negative', 12, 'middle', fill='#555')
text(900, 640, 'Closed-loop gain about 20 dB (pot at minimum); a 1M pot at maximum is nearly open loop', 12, 'middle', fill='#555')

text(30, 676, 'Vb: buffered mid-rail (VCC/2). Q1 to Q4: J201. Q5: BC847C. A0: single-supply op amp.', 12, 'start', fill='#555')
text(30, 694, 'No transformers in this version. Cin and Cout are the block\'s own coupling capacitors.', 12, 'start', fill='#555')
add('</svg>')

dest = sys.argv[1] if len(sys.argv) > 1 else 'sunset_preamp.svg'
open(dest, 'w', encoding='utf-8').write('\n'.join(out))
print('wrote', dest)
