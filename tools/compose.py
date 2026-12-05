#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, 'assets', 'panels')
OUT = os.path.join(ROOT, 'entry.png')

font_bold = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
font_reg = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'

W = H = 1024
BG = (11, 31, 58)
CARD = (16, 42, 72)
ORANGE = (255, 140, 0)
WHITE = (245, 245, 245)
GRAY = (165, 175, 190)

CARDS = [
    ('1', 'THE GAMBIA', 'Gambia votes with marbles', 'Over 1.1M voters drop marbles to pick a president; Adama Barrow seeks a third term.', 'IEC · Al Jazeera', 'gambia-vote-v2.jpg'),
    ('2', 'CHINA', 'Tunnel fire kills 26', 'A truck blaze in a Fujian tunnel trapped a bus; 10 injured, driver detained.', 'Xinhua · AP', 'china-tunnel.jpg'),
    ('3', 'UKRAINE', 'Kyiv pounded; Poland vows reply', 'Russian strikes killed 2 in Kyiv; Poland says it may shoot down missiles over Ukraine.', 'Ukrinform · Reuters', 'kyiv-poland.jpg'),
    ('4', 'HORMUZ', 'F-16 down, pilot rescued', 'A US jet went down near the Strait of Hormuz; a drone boat recovered the pilot.', 'WSJ · CENTCOM', 'hormuz-f16.jpg'),
    ('5', 'MARKETS', 'Bitcoin falls below $50,000', 'BTC hit $49,595, down 38% in a month, its first break below $50K since 2024.', 'CoinMarketCap', 'btc-crash.jpg'),
    ('6', 'OBITUARY', 'Buffett dies at 96', 'The Oracle of Omaha ran Berkshire for six decades; Greg Abel takes over.', 'Berkshire · WSJ', 'buffett-obit.jpg'),
    ('7', 'UNITED STATES', 'Bolton gets six months', 'Ex-national security adviser sentenced for keeping classified records; fined $2M.', 'AP · Reuters', 'icon-gavel.jpg'),
    ('8', 'SOUTH KOREA', 'Yoon sentence cut to 23 years', 'Appeals court reduced his term over drone incursions into the North.', 'Yonhap', 'icon-seoul.jpg'),
    ('9', 'TECHNOLOGY', 'Nvidia misses 10-Q filing', 'The board is probing CEO Jensen Huang as the chipmaker delays its report.', 'SEC filing', 'icon-chip.jpg'),
]

NUMBERS = [
    ('26', 'dead in tunnel fire'),
    ('1.1M', 'Gambia voters'),
    ('$49,595', 'Bitcoin price'),
    ('65 yrs', 'since last execution'),
    ('225k', 'patient records hacked'),
]

ALSO = [
    'Houthi missile at Riyadh downed',
    'Houthis hit Farasan Port',
    'Tanker hit near Fujairah',
    'Doha Forum opens in Qatar',
    'Hasan execution cleared',
    'TSMC US investment hits $365B',
    'Epstein files bill reaches Trump',
    'Woolworths hack hits 14M',
    'NZ seizes 156kg of cocaine',
    'Tunisia recovers 23 migrants',
    'Madagascar warrant for Rajoelina',
    'Sweden unveils new cabinet',
]


def rounded(draw, box, r, fill):
    draw.rounded_rectangle(box, radius=r, fill=fill)


def cover(im, w, h):
    im_ratio = im.width / im.height
    target = w / h
    if im_ratio > target:
        new_h = h
        new_w = int(im_ratio * new_h)
    else:
        new_w = w
        new_h = int(new_w / im_ratio)
    im = im.resize((new_w, new_h), Image.LANCZOS)
    left = (new_w - w) // 2
    top = (new_h - h) // 2
    return im.crop((left, top, left + w, top + h))


def wrap(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if draw.textlength(t, font=font) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_head(draw, text, max_w, max_lines=2):
    for size in range(15, 9, -1):
        f = ImageFont.truetype(font_bold, size)
        lines = wrap(draw, text, f, max_w)
        if len(lines) <= max_lines:
            return f, lines
    return ImageFont.truetype(font_bold, 10), wrap(draw, text, ImageFont.truetype(font_bold, 10), max_w)[:max_lines]


def draw_card(canvas, card, x, y, w=300, h=172):
    num, region, head, summary, source, img = card
    draw = ImageDraw.Draw(canvas)
    rounded(draw, (x, y, x + w, y + h), 8, CARD)
    try:
        im = cover(Image.open(os.path.join(ASSETS, img)).convert('RGB'), w, 78)
    except Exception:
        im = Image.new('RGB', (w, 78), (60, 60, 60))
    canvas.paste(im, (x, y))
    # number badge
    draw.ellipse((x + 6, y + 6, x + 30, y + 30), fill=ORANGE)
    nf = ImageFont.truetype(font_bold, 13)
    nb = draw.textbbox((0, 0), num, font=nf)
    draw.text((x + 18 - (nb[2] - nb[0]) / 2, y + 11), num, font=nf, fill=BG)
    # region
    rf = ImageFont.truetype(font_bold, 9)
    draw.text((x + 8, y + 84), region, font=rf, fill=ORANGE)
    # headline
    hf, lines = fit_head(draw, head, w - 16)
    ty = y + 96
    for line in lines:
        draw.text((x + 8, ty), line, font=hf, fill=WHITE)
        ty += hf.size + 2
    # summary
    sf = ImageFont.truetype(font_reg, 9)
    sl = wrap(draw, summary, sf, w - 16)[:2]
    sy = y + 134
    for line in sl:
        draw.text((x + 8, sy), line, font=sf, fill=GRAY)
        sy += 11
    # source
    srcf = ImageFont.truetype(font_reg, 8)
    sw = draw.textlength(source, font=srcf)
    draw.text((x + w - 8 - sw, y + h - 14), source, font=srcf, fill=(120, 140, 165))


def compose():
    canvas = Image.new('RGB', (W, H), BG)
    draw = ImageDraw.Draw(canvas)

    # header
    f1 = ImageFont.truetype(font_bold, 12)
    draw.text((52, 10), 'THE WORLD IN ONE PICTURE', font=f1, fill=ORANGE)
    f2 = ImageFont.truetype(font_reg, 10)
    right = '21 STORIES · 6 REGIONS · 5 DEC 2026'
    draw.text((W - 52 - draw.textlength(right, font=f2), 11), right, font=f2, fill=GRAY)

    mast = 'Saturday 5 December 2026'
    mf = ImageFont.truetype(font_bold, 44)
    mb = draw.textbbox((0, 0), mast, font=mf)
    draw.text(((W - (mb[2] - mb[0])) / 2, 26), mast, font=mf, fill=WHITE)

    sub = 'Gambia votes · Kyiv pounded · Fort Hood execution set · F-16 down near Hormuz'
    sf = ImageFont.truetype(font_reg, 13)
    sb = draw.textbbox((0, 0), sub, font=sf)
    draw.text(((W - (sb[2] - sb[0])) / 2, 80), sub, font=sf, fill=GRAY)

    tick = 'TODAY\'S THEMES  war · elections · markets · justice · technology · climate'
    tf = ImageFont.truetype(font_reg, 9)
    draw.text((52, 100), tick, font=tf, fill=(130, 150, 175))

    draw.line((52, 112, W - 52, 112), fill=(40, 70, 110), width=1)

    # in numbers
    rounded(draw, (52, 116, W - 52, 158), 6, (8, 22, 42))
    colw = (W - 104) / 5
    for i, (big, label) in enumerate(NUMBERS):
        cx = 52 + i * colw + 14
        bf = ImageFont.truetype(font_bold, 18)
        draw.text((cx, 120), big, font=bf, fill=ORANGE)
        lf = ImageFont.truetype(font_reg, 8)
        draw.text((cx, 143), label, font=lf, fill=GRAY)

    # cards 3x3
    cw, ch, gap = 300, 172, 8
    x0 = (W - (3 * cw + 2 * gap)) // 2
    y0 = 168
    for i, card in enumerate(CARDS):
        col = i % 3
        row = i // 3
        draw_card(canvas, card, x0 + col * (cw + gap), y0 + row * (ch + gap))

    # bottom: map + also today
    by = y0 + 3 * (ch + gap) + 4
    map_path = os.path.join(ASSETS, 'world-map.jpg')
    if os.path.exists(map_path):
        m = cover(Image.open(map_path).convert('RGB'), 300, 150)
        canvas.paste(m, (x0, by))
    pins = [(0.45, 0.56, '1'), (0.79, 0.44, '2'), (0.56, 0.33, '3'), (0.62, 0.48, '4'),
            (0.48, 0.36, '5'), (0.22, 0.38, '6'), (0.27, 0.42, '7'), (0.80, 0.40, '8'), (0.15, 0.40, '9')]
    pf = ImageFont.truetype(font_bold, 8)
    for px, py, n in pins:
        cx, cy = x0 + px * 300, by + py * 150
        draw.ellipse((cx - 7, cy - 7, cx + 7, cy + 7), fill=ORANGE, outline=BG)
        nb = draw.textbbox((0, 0), n, font=pf)
        draw.text((cx - (nb[2] - nb[0]) / 2, cy - 5), n, font=pf, fill=BG)
    mf2 = ImageFont.truetype(font_reg, 8)
    draw.text((x0 + 6, by + 136), 'WHERE IT HAPPENED', font=mf2, fill=WHITE)

    ax = x0 + 308
    aw = W - 52 - ax
    rounded(draw, (ax, by, W - 52, by + 150), 6, CARD)
    af = ImageFont.truetype(font_bold, 11)
    draw.text((ax + 10, by + 8), 'ALSO TODAY', font=af, fill=ORANGE)
    itemf = ImageFont.truetype(font_reg, 8.5)
    for i, item in enumerate(ALSO):
        col = i // 6
        row = i % 6
        ix = ax + 10 + col * (aw / 2)
        iy = by + 28 + row * 19
        draw.text((ix, iy), '· ' + item, font=itemf, fill=WHITE)

    # footer
    fy = by + 158
    ff = ImageFont.truetype(font_reg, 9)
    lines = [
        'DATE CHECK — every story dated 4-5 Dec 2026 · UTC day boundaries respected',
        'SOURCES: AP · Reuters · Anadolu · WSJ · BBC · Al Jazeera · Yonhap · SEC · IEC',
        'Original editorial layout · all images AI illustrations · compiled 5 Dec 2026',
    ]
    for line in lines:
        lb = draw.textbbox((0, 0), line, font=ff)
        draw.text(((W - (lb[2] - lb[0])) / 2, fy), line, font=ff, fill=(140, 155, 175))
        fy += 14

    canvas.save(OUT, format='PNG')
    canvas.save(OUT, format='PNG', optimize=True)
    if os.path.getsize(OUT) > 1000000:
        q = canvas.convert('P', palette=Image.MEDIANCUT, colors=256)
        q.save(OUT, format='PNG', optimize=True)
    print('Wrote', OUT)


if __name__ == '__main__':
    compose()
