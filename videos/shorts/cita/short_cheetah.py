#!/usr/bin/env python3
"""Kavci Lab Short: How Fast Is a Cheetah? (dikey 1080x1920). Kaynak: Smithsonian National Zoo, Cheetah Conservation Fund.
Kullanım: python3 short_cheetah.py <klasör>  (PREVIEW="0,4,8")
Klasörde: ses.mp3 + words.json (George), muzik.wav (tools/muzik_ambient.py muzik.wav 36 41), src/: Pixabay 165490, 80680, 202278, 134362, 81785 (NickyPe, juwelfahim48)
"""
import sys, os, math
sys.path.insert(0, '/workspace/youtube/tools')
from shorts_ortak import *

D = sys.argv[1]
TOTAL, END = 30.0, 27.0
load_words(D, ['fastest', 'hundred', 'ten', 'twice', 'secret?', 'spine', 'spring,', 'seven', 'claws', 'tail', 'rudder', 'catch:', 'half'])
GOLD = (255, 196, 60); SAND = (240, 210, 150)
SRC = lambda i: f'{D}/src/{i}.mp4'; CREDIT = 'Footage: Pixabay'
CL = {}
def clip(name, cid, t0, dur, xc, z0=1.0, z1=1.12):
    if name not in CL: CL[name] = clip_frames(SRC(cid), t0, dur, xc=xc, zoom0=z0, zoom1=z1)
    return next(CL[name]).convert('RGBA')

def scene_cover(t):  # 0 - 2.8
    im = clip('a', '165490', 1, 3.2, .62); d = ImageDraw.Draw(im)
    text_c(d, 290, 'FASTEST', 140, WHITE, 1, 10)
    text_c(d, 440, 'ON LAND', 140, GOLD, 1, 10)
    credit(im, CREDIT); return im

def scene_race(t):   # 2.8 - 9.7: hız çubukları
    im = Image.new('RGBA', (W, H), (22, 18, 10, 255)); d = ImageDraw.Draw(im)
    text_c(d, 230, 'TOP SPEED', 110, WHITE, ramp(t, 2.9, 3.2), 8)
    rows = [('CHEETAH', 110, GOLD, 3.6), ('HUMAN RECORD', 44.7, (150, 200, 255), 6.6)]
    for i, (nm, v, col, t0) in enumerate(rows):
        y = 640 + i * 360; g = ramp(t, t0, t0 + 1.6)
        d.text((90, y - 90), nm, font=font(60), fill=(*col, 255))
        L = 880 * v / 110 * g
        d.rounded_rectangle([90, y, 90 + max(10, L), y + 110], 30, fill=(*col, 255))
        if g > .02: d.text((110 + L if L < 700 else L - 260, y + 18), f'{v * g:.0f} km/h', font=font(62), fill=(255, 255, 255, 255) if L >= 700 else (*col, 255))
    text_c(d, 1520, '2x FASTER', 120, GOLD, ramp(t, 7.0, 7.3), 9)
    return im

def scene_spine(t):  # 9.7 - 16.8: omurga yay gibi
    im = clip('c', '80680', 3, 7.3, .5, 1.0, 1.05)
    im = Image.alpha_composite(im, Image.new('RGBA', (W, H), (0, 0, 0, 70))); d = ImageDraw.Draw(im)
    text_c(d, 230, 'ITS SECRET?', 110, WHITE, ramp(t, 9.8, 10.1), 8)
    a = ramp(t, 11.3, 11.8)
    if a > 0:
        text_c(d, 350, 'A SPRING-LIKE SPINE', 82, GOLD, a, 7)
        k = math.sin((t - 11.3) * 5)   # yay gibi esneme
        pts = [(140 + i * 8, 1500 - 160 * k * math.sin(i / 100 * math.pi)) for i in range(101)]
        d.line(pts, fill=(*GOLD, int(255 * a)), width=16)
        for i in range(0, 101, 8):
            x, y = pts[i]; d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(255, 240, 200, int(255 * a)))
    b = ramp(t, 15.4, 15.8)
    if b > 0:
        d.line([(140, 1700), (940, 1700)], fill=(255, 255, 255, int(255 * b)), width=6)
        for x in (140, 940): d.line([(x, 1670), (x, 1730)], fill=(255, 255, 255, int(255 * b)), width=6)
        text_c(d, 1600, '1 STRIDE ≈ 7 m', 76, WHITE, b, 6)
    credit(im, CREDIT); return im

def scene_tools(t):  # 16.8 - 22.8
    if t < 19.4:
        im = clip('d', '202278', 2, 2.8, .45); d = ImageDraw.Draw(im)
        text_c(d, 260, 'CLAWS = GRIP', 110, WHITE, ramp(t, 17.1, 17.4), 9)
        text_c(d, 380, 'like running shoes', 64, GOLD, ramp(t, 18.5, 18.9), 6)
    else:
        im = clip('e', '134362', 6, 3.6, .55); d = ImageDraw.Draw(im)
        text_c(d, 260, 'TAIL = RUDDER', 110, WHITE, ramp(t, 19.6, 19.9), 9)
        text_c(d, 380, 'for sharp turns', 64, GOLD, ramp(t, 21.4, 21.8), 6)
    credit(im, CREDIT); return im

def scene_catch(t):  # 22.8 - 27.0
    im = clip('f', '81785', 1, 4.4, .55); d = ImageDraw.Draw(im)
    text_c(d, 260, 'BUT ONLY FOR', 104, WHITE, ramp(t, 24.2, 24.5), 9)
    text_c(d, 380, '~30 SECONDS', 116, GOLD, ramp(t, 25.6, 25.9), 10)
    credit(im, CREDIT); return im

def frame(t):
    if t < 2.8: return scene_cover(t)
    if t < 9.7: return scene_race(t)
    if t < 16.8: return scene_spine(t)
    if t < 22.8: return scene_tools(t)
    if t < END: return scene_catch(t)
    return scene_end(t - END)

if os.environ.get('PREVIEW'):
    OFF = {'a': (0, '165490', 1, .62), 'c': (9.7, '80680', 3, .5), 'd': (16.8, '202278', 2, .45), 'e': (19.4, '134362', 6, .55), 'f': (22.8, '81785', 1, .55)}
    _f = frame
    def frame(t):
        CL.clear()
        for k, (a, cid, t0, xc) in OFF.items(): CL[k] = clip_frames(SRC(cid), t0 + max(0, t - a), .1, xc=xc)
        return _f(t)

render(D, TOTAL, frame, (2.8, 9.7, 16.8, 19.4, 22.8, END), END, 'short_cheetah.mp4')
