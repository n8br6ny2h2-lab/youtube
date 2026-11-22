#!/usr/bin/env python3
"""Kavci Lab Short: Why Does Ice Float? (dikey 1080x1920). Kaynak: USGS Water Science School, NOAA.
Kullanım: python3 short_ice.py <klasör>  (PREVIEW="0,4,8")
Klasörde: ses.mp3 + words.json (George), muzik.wav (tools/muzik_ambient.py muzik.wav 36 51),
  src/: Pixabay 213424 (TungArt7), 286908 (seyhmuskino), 220214 (santorihan), 211799 (danielp87), 199308 (FishHuntFloridaOutdoors)
"""
import sys, os, math
sys.path.insert(0, '/workspace/youtube/tools')
from shorts_ortak import *

D = sys.argv[1]
TOTAL, END = 31.1, 28.1
load_words(D, ['shrink', 'sinks.', 'different.', 'hexagons,', 'empty', 'nine', 'bigger', 'lighter', 'floats.', 'ninety', 'iceberg', 'top', 'fish', 'alive'])
ICE = (170, 225, 255); CYAN = (110, 210, 240)
SRC = lambda i: f'{D}/src/{i}.mp4'; CREDIT = 'Footage: Pixabay'
CL = {}
def clip(name, cid, t0, dur, xc, z0=1.0, z1=1.12):
    if name not in CL: CL[name] = clip_frames(SRC(cid), t0, dur, xc=xc, zoom0=z0, zoom1=z1)
    return next(CL[name]).convert('RGBA')

def scene_cover(t):   # 0 - 5.2
    im = clip('a', '286908', 2, 5.6, .45); d = ImageDraw.Draw(im)
    text_c(d, 300, 'WHY DOES', 120, WHITE, 1, 10)
    text_c(d, 430, 'ICE FLOAT?', 140, ICE, 1, 10)
    if t > 0.7:
        text_c(d, 1460, 'most solids sink in their own liquid', 44, WHITE, ramp(t, 0.8, 1.2), 4)
    credit(im, CREDIT); return im

def molecule(d, x, y, s, a):
    d.ellipse([x - 16 * s, y - 16 * s, x + 16 * s, y + 16 * s], fill=(235, 70, 70, int(255 * a)))    # O
    for q in (-0.9, 0.9):
        hx, hy = x + 26 * s * math.sin(q), y + 22 * s * math.cos(q)
        d.ellipse([hx - 9 * s, hy - 9 * s, hx + 9 * s, hy + 9 * s], fill=(240, 240, 255, int(255 * a)))

import random as _r
_r.seed(5)
R_ = 92
HEXC = [(190 + c * R_ * 1.5, 600 + rw * R_ * 1.732 + (R_ * .866 if c % 2 else 0)) for rw in range(5) for c in range(6)]
VERT = []
for cx, cy in HEXC:   # altıgen köşeleri = buzdaki moleküller
    for i in range(6):
        v = (round(cx + R_ * math.cos(math.radians(60 * i))), round(cy + R_ * math.sin(math.radians(60 * i))))
        if all(abs(v[0] - x) + abs(v[1] - y) > 20 for x, y in VERT) and 60 < v[0] < W - 60: VERT.append(v)
LIQ = [(_r.uniform(330, 750), _r.uniform(760, 1400)) for _ in VERT]   # sıvı: sıkışık ve dağınık
def scene_lattice(t):  # 5.2 - 17.0: su (dağınık, sıkışık) -> buz (altıgen, boşluklu)
    im = Image.new('RGBA', (W, H), (10, 24, 48, 255)); d = ImageDraw.Draw(im)
    u = ramp(t, 7.0, 9.0)
    if u > .9:
        a = ramp(t, 9.0, 9.6)
        for cx, cy in HEXC:
            pts = [(cx + R_ * math.cos(math.radians(60 * i)), cy + R_ * math.sin(math.radians(60 * i))) for i in range(7)]
            d.line(pts, fill=(*CYAN, int(150 * a)), width=4)
    for k, ((vx, vy), (lx, ly)) in enumerate(zip(VERT, LIQ)):
        x = lx + (vx - lx) * u + 14 * math.sin(t * 3 + k) * (1 - u); y = ly + (vy - ly) * u + 14 * math.cos(t * 2.6 + k) * (1 - u)
        molecule(d, x, y, .8, 1)
    text_c(d, 220, 'LIQUID WATER', 96, WHITE, ramp(t, 5.3, 5.7) * (1 - ramp(t, 7.0, 7.4)), 8)
    text_c(d, 220, 'ICE = HEXAGONS', 96, ICE, ramp(t, 8.4, 8.8), 8)
    text_c(d, 340, 'with empty space', 64, WHITE, ramp(t, 10.0, 10.4), 6)
    b = ramp(t, 13.3, 13.8)
    if b > 0:
        text_c(d, 1650, '+9% BIGGER', 110, CYAN, b, 9)
        text_c(d, 1790, 'lighter for its size', 54, WHITE, ramp(t, 15.7, 16.1), 5)
    return im

def scene_float(t):   # 17.0 - 18.6
    im = clip('c', '220214', 3, 2.0, .45); d = ImageDraw.Draw(im)
    text_c(d, 300, 'ICE FLOATS', 130, WHITE, ramp(t, 17.3, 17.6), 10)
    credit(im, CREDIT); return im

def scene_berg(t):    # 18.6 - 22.6
    im = clip('d', '213424', 1, 4.4, .42); d = ImageDraw.Draw(im)
    a = ramp(t, 19.2, 19.7)
    text_c(d, 230, '~90% HIDDEN', 116, ICE, a, 9)
    text_c(d, 350, 'under the surface', 64, WHITE, ramp(t, 21.0, 21.4), 6)
    credit(im, CREDIT); return im

def scene_lake(t):    # 22.6 - 28.1
    if t < 25.0:
        im = clip('e', '211799', 2, 2.8, .5); d = ImageDraw.Draw(im)
        text_c(d, 260, 'LAKES FREEZE', 110, WHITE, ramp(t, 22.8, 23.1), 9)
        text_c(d, 380, 'TOP DOWN', 120, ICE, ramp(t, 24.0, 24.3), 9)
    else:
        im = clip('f', '199308', 4, 3.5, .5); d = ImageDraw.Draw(im)
        text_c(d, 260, 'FISH STAY ALIVE', 100, WHITE, ramp(t, 25.4, 25.7), 9)
        text_c(d, 380, 'all winter', 70, ICE, ramp(t, 26.8, 27.2), 6)
    credit(im, CREDIT); return im

def frame(t):
    if t < 5.2: return scene_cover(t)
    if t < 17.0: return scene_lattice(t)
    if t < 18.6: return scene_float(t)
    if t < 22.6: return scene_berg(t)
    if t < END: return scene_lake(t)
    return scene_end(t - END)

if os.environ.get('PREVIEW'):
    OFF = {'a': (0, '286908', 2, .45), 'c': (17, '220214', 3, .45), 'd': (18.6, '213424', 1, .42), 'e': (22.6, '211799', 2, .5), 'f': (25, '199308', 4, .5)}
    _f = frame
    def frame(t):
        CL.clear()
        for k, (a, cid, t0, xc) in OFF.items(): CL[k] = clip_frames(SRC(cid), t0 + max(0, t - a), .1, xc=xc)
        return _f(t)

render(D, TOTAL, frame, (5.2, 17.0, 18.6, 22.6, 25.0, END), END, 'short_ice.mp4')
