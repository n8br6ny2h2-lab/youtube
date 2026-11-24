#!/usr/bin/env python3
"""Kavci Lab Short: Why Is the Ocean Salty? (dikey 1080x1920). Kaynak: NOAA Ocean Service, USGS.
Kullanım: python3 short_ocean.py <klasör>  (PREVIEW="0,4,8")
Klasörde: ses.mp3 + words.json (George), muzik.wav (tools/muzik_ambient.py muzik.wav 40 61),
  src/: Pixabay 217115 (McPix22), 310807 (McPix22), 173887 (Alex_Sochi7777), 184069 (Radds), 128114 (antonlukin)
"""
import sys, os, math, random
sys.path.insert(0, '/workspace/youtube/tools')
from shorts_ortak import *

D = sys.argv[1]
TOTAL, END = 33.6, 30.6
load_words(D, ['salty,', "aren't?", 'rain.', 'acidic,', 'rocks,', 'salt', 'rivers.', 'sea.', 'evaporates,', 'stays', 'millions', 'forty', 'story'])
SEA = (60, 190, 230); SALT = (250, 250, 255)
SRC = lambda i: f'{D}/src/{i}.mp4'; CREDIT = 'Footage: Pixabay'
CL = {}
def clip(name, cid, t0, dur, xc, z0=1.0, z1=1.12):
    if name not in CL: CL[name] = clip_frames(SRC(cid), t0, dur, xc=xc, zoom0=z0, zoom1=z1)
    return next(CL[name]).convert('RGBA')

def scene_cover(t):   # 0 - 2.8
    im = clip('a', '217115', 6, 3.2, .45); d = ImageDraw.Draw(im)
    text_c(d, 300, 'WHY IS THE', 110, WHITE, 1, 10)
    text_c(d, 425, 'OCEAN SALTY?', 124, SEA, 1, 10)
    credit(im, CREDIT); return im

def scene_rain(t):    # 2.8 - 13.6
    if t < 9.9:
        im = clip('b', '310807', 4, 7.4, .5); d = ImageDraw.Draw(im)
        text_c(d, 260, 'IT STARTS', 110, WHITE, ramp(t, 2.9, 3.2), 9)
        text_c(d, 380, 'WITH RAIN', 110, SEA, ramp(t, 3.5, 3.8), 9)
        text_c(d, 1460, 'slightly acidic rain wears rocks away', 46, WHITE, ramp(t, 5.8, 6.2), 4)
    else:
        im = clip('c', '173887', 5, 4.0, .5); d = ImageDraw.Draw(im)
        text_c(d, 260, 'SALT + MINERALS', 96, SALT, ramp(t, 11.0, 11.3), 8)
        text_c(d, 375, 'into rivers', 70, SEA, ramp(t, 12.4, 12.8), 6)
        # suda taşınan küçük tuz taneleri
        for k in range(26):
            x = (k * 97 + (t - 9.9) * 160) % W; y = 1100 + 260 * math.sin(k * 1.7) + 30 * math.sin(t * 2 + k)
            d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(255, 255, 255, 220))
    credit(im, CREDIT); return im

def scene_evap(t):    # 13.6 - 21.2: çizim
    im = Image.new('RGBA', (W, H), (14, 32, 60, 255)); d = ImageDraw.Draw(im)
    sea_y = 1150
    d.ellipse([70, 400, 270, 600], fill=(255, 215, 90, 255))                 # güneş
    d.rectangle([0, sea_y, W, H], fill=(30, 110, 170, 255))                  # deniz
    for x in range(0, W, 40):
        d.arc([x, sea_y - 20, x + 40, sea_y + 20], 180, 360, fill=(140, 210, 240, 255), width=5)
    text_c(d, 230, 'RIVERS → SEA', 100, WHITE, ramp(t, 13.8, 14.1) * (1 - ramp(t, 16.0, 16.3)), 8, x=None)
    a = ramp(t, 18.3, 18.8)
    if a > 0:   # buhar yukarı çıkar
        for k in range(14):
            x = 80 + k * 70; ph = ((t - 18.3) * 0.5 + k * .13) % 1
            y = sea_y - 40 - 520 * ph
            d.line([(x + 10 * math.sin(y / 40), y), (x + 10 * math.sin((y - 50) / 40), y - 50)], fill=(220, 235, 255, int(200 * a * (1 - ph))), width=6)
        text_c(d, 560, 'WATER EVAPORATES', 84, (220, 235, 255), a, 7)
    b = ramp(t, 19.5, 20.0)
    if b > 0:   # tuz kalır
        random.seed(2)
        for k in range(120):
            x = random.uniform(40, W - 40); y = random.uniform(sea_y + 60, H - 60)
            d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(*SALT, int(255 * b)))
        text_c(d, 1420, 'SALT STAYS', 120, SALT, b, 9)
    return im

def scene_build(t):   # 21.2 - 23.6
    im = clip('e', '184069', 4, 2.8, .5); d = ImageDraw.Draw(im)
    text_c(d, 260, 'MILLIONS OF', 110, WHITE, ramp(t, 21.4, 21.7), 9)
    text_c(d, 380, 'YEARS', 130, SEA, ramp(t, 21.7, 22.0), 10)
    credit(im, CREDIT); return im

def scene_layer(t):   # 23.6 - 30.6
    im = clip('f', '128114', 2, 7.4, .5, 1.0, 1.06); d = ImageDraw.Draw(im)
    text_c(d, 230, 'ALL THE SALT', 110, WHITE, ramp(t, 24.2, 24.5), 9)
    text_c(d, 350, 'ON LAND =', 100, WHITE, ramp(t, 26.4, 26.7), 9)
    g = ramp(t, 28.0, 29.6)
    if g > 0:   # 40 katlı bina yüksekliğinde tuz tabakası
        top = 1700 - 900 * g
        d.rectangle([700, top, 960, 1700], fill=(120, 140, 170, 255))
        for k in range(int(40 * g)):
            y = 1700 - (k + 1) * 22.5
            for x in range(716, 950, 34): d.rectangle([x, y + 5, x + 18, y + 14], fill=(255, 230, 150, 255))
        d.rectangle([360, top, 660, 1700], fill=(*SALT, 235)); text_c(d, 1720, 'salt', 44, WHITE, g, 4, x=460)
        text_c(d, 560, '~40-STORY', 92, SEA, g, 8)
        text_c(d, 660, 'BUILDING', 92, SEA, g, 8)
    credit(im, CREDIT); return im

def frame(t):
    if t < 2.8: return scene_cover(t)
    if t < 13.6: return scene_rain(t)
    if t < 21.2: return scene_evap(t)
    if t < 23.6: return scene_build(t)
    if t < END: return scene_layer(t)
    return scene_end(t - END)

if os.environ.get('PREVIEW'):
    OFF = {'a': (0, '217115', 6, .45), 'b': (2.8, '310807', 4, .5), 'c': (9.9, '173887', 5, .5), 'e': (21.2, '184069', 4, .5), 'f': (23.6, '128114', 2, .5)}
    _f = frame
    def frame(t):
        CL.clear()
        for k, (a, cid, t0, xc) in OFF.items(): CL[k] = clip_frames(SRC(cid), t0 + max(0, t - a), .1, xc=xc)
        return _f(t)

render(D, TOTAL, frame, (2.8, 9.9, 13.6, 21.2, 23.6, END), END, 'short_ocean.mp4')
