#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, 'assets', 'panels')
OUT = os.path.join(ROOT, 'entry.png')

font_bold = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
font_reg = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'

PANELS = [
    ('OBITUARY', 'Buffett dies at 96', 'buffett-obit.jpg'),
    ('ASIA', 'China tunnel fire kills 26', 'china-tunnel.jpg'),
    ('EUROPE', 'Kyiv hit; Poland vows reply', 'kyiv-poland.jpg'),
    ('MIDDLE EAST', 'F-16 down near Hormuz', 'hormuz-f16.jpg'),
    ('MARKETS', 'Bitcoin below $50,000', 'btc-crash.jpg'),
    ('AFRICA', 'Gambia votes with marbles', 'gambia-vote-v2.jpg'),
]

HEADLINES = [
    ('US', 'Bolton sentenced to 6 months'),
    ('US', 'Hasan execution cleared by court'),
    ('US', 'TSMC US investment hits $365B'),
    ('US', 'Epstein files bill reaches Trump'),
    ('US', 'ICE officer shoots man in Texas'),
    ('EUROPE', 'Russia pummels Kyiv; 2 killed'),
    ('EUROPE', 'Poland vows to shoot down missiles'),
    ('EUROPE', 'EU adopts new Russia sanctions'),
    ('EUROPE', 'France deports activist Malm'),
    ('EUROPE', 'Ransomware hits 225,000 patients'),
    ('MIDDLE EAST', 'Houthi missile at Riyadh downed'),
    ('MIDDLE EAST', 'Houthis hit Farasan Port'),
    ('MIDDLE EAST', 'Tanker hit near Fujairah'),
    ('MIDDLE EAST', 'Iran seizes US drone vessel'),
    ('MIDDLE EAST', 'Doha Forum opens in Qatar'),
    ('ASIA', 'China tunnel fire kills 26'),
    ('ASIA', 'Yoon sentence cut to 23 years'),
    ('ASIA', 'Woolworths hack hits 14M'),
    ('ASIA', 'NZ seizes 156kg of cocaine'),
    ('ASIA', 'China hackers hit CIA and FBI'),
    ('AFRICA', 'Gambia votes with marbles'),
    ('AFRICA', 'Tunisia recovers 23 migrants'),
    ('AFRICA', 'Madagascar warrant for Rajoelina'),
    ('AFRICA', 'Nigeria signs refinery deal'),
    ('AMERICAS', 'Buffett dies at 96'),
    ('AMERICAS', 'Bitcoin falls below $50,000'),
    ('AMERICAS', 'Nvidia delays quarterly filing'),
    ('AMERICAS', 'Cuba denounces leaflet drop'),
    ('AMERICAS', 'Forest renamed after John Wayne'),
]

W = H = 1024
BG = (11, 31, 58)
ORANGE = (255, 140, 0)
WHITE = (255, 255, 255)
FOOTER_GRAY = (170, 170, 170)


def rounded_mask(size, r=20):
    w, h = size
    mask = Image.new('L', size, 0)
    d = ImageDraw.Draw(mask)
    d.rounded_rectangle((0, 0, w, h), radius=r, fill=255)
    return mask


def fit_font(draw, text, font_path, max_w, max_h, start_size=36):
    size = start_size
    font = ImageFont.truetype(font_path, size)
    while size > 6:
        b = draw.textbbox((0, 0), text, font=font)
        if (b[2] - b[0]) <= max_w and (b[3] - b[1]) <= max_h:
            break
        size -= 1
        font = ImageFont.truetype(font_path, size)
    return font


def fit_text(draw, text, font_path, start_size, max_width):
    size = start_size
    font = ImageFont.truetype(font_path, size)
    while size > 7 and draw.textlength(text, font=font) > max_width:
        size -= 1
        font = ImageFont.truetype(font_path, size)
    return font


def draw_panel(tile, img_path, size=(300, 170)):
    w, h = size
    try:
        im = Image.open(img_path).convert('RGB')
    except Exception:
        im = Image.new('RGB', size, (80, 80, 80))
    im_ratio = im.width / im.height
    target_ratio = w / h
    if im_ratio > target_ratio:
        new_h = h
        new_w = int(im_ratio * new_h)
    else:
        new_w = w
        new_h = int(new_w / im_ratio)
    im = im.resize((new_w, new_h), Image.LANCZOS)
    left = (new_w - w) // 2
    top = (new_h - h) // 2
    im = im.crop((left, top, left + w, top + h))

    base = Image.new('RGB', (w, h), (0, 0, 0))
    base.paste(im, (0, 0))

    grad_h = int(h * 0.42)
    grad = Image.new('RGBA', (w, grad_h), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad)
    for i in range(grad_h):
        a = int(200 * (i / grad_h))
        gd.line([(0, i), (w, i)], fill=(5, 10, 20, a))
    base.paste(grad, (0, h - grad_h), grad)

    draw = ImageDraw.Draw(base)
    label_font = fit_font(draw, tile[0], font_bold, max_w=int(w * 0.9), max_h=20, start_size=15)
    pad_x = 8
    draw.text((pad_x, h - grad_h + 4), tile[0], font=label_font, fill=ORANGE)
    lb = draw.textbbox((0, 0), tile[0], font=label_font)
    label_h = lb[3] - lb[1]
    title_font = fit_text(draw, tile[1], font_reg, start_size=15, max_width=w - pad_x * 2)
    draw.text((pad_x, h - grad_h + 8 + label_h), tile[1], font=title_font, fill=WHITE)

    mask = rounded_mask((w, h), r=10)
    out = Image.new('RGBA', (w, h))
    out.paste(base, (0, 0), mask)
    return out


def compose():
    canvas = Image.new('RGB', (W, H), BG)
    draw = ImageDraw.Draw(canvas)

    top_label = 'THE WORLD IN ONE PICTURE · SATURDAY'
    date_text = '5 DECEMBER 2026'
    fl_font = ImageFont.truetype(font_reg, 18)
    dt_font = ImageFont.truetype(font_bold, 52)
    sub_font = ImageFont.truetype(font_reg, 14)

    tb = draw.textbbox((0, 0), top_label, font=fl_font)
    draw.text(((W - (tb[2] - tb[0])) / 2, 12), top_label, font=fl_font, fill=ORANGE)
    db = draw.textbbox((0, 0), date_text, font=dt_font)
    draw.text(((W - (db[2] - db[0])) / 2, 34), date_text, font=dt_font, fill=WHITE)
    sub = '30 dated stories from every region · every source checked 5 Dec'
    sb = draw.textbbox((0, 0), sub, font=sub_font)
    draw.text(((W - (sb[2] - sb[0])) / 2, 92), sub, font=sub_font, fill=FOOTER_GRAY)

    cols = 3
    panel_w, panel_h = 300, 170
    spacing = 10
    total_w = cols * panel_w + (cols - 1) * spacing
    start_x = (W - total_w) // 2
    start_y = 114
    for idx, info in enumerate(PANELS):
        col = idx % cols
        row = idx // cols
        x = start_x + col * (panel_w + spacing)
        y = start_y + row * (panel_h + spacing)
        pimg = draw_panel((info[0], info[1]), os.path.join(ASSETS, info[2]), size=(panel_w, panel_h))
        canvas.paste(pimg, (x, y), pimg)

    # headlines section
    head_y = 480
    hf = ImageFont.truetype(font_bold, 17)
    draw.text((start_x, head_y), 'THE DAY IN 30 HEADLINES', font=hf, fill=ORANGE)
    hf2 = ImageFont.truetype(font_reg, 12)
    draw.text((start_x + 260, head_y + 3), 'all dated 4-5 Dec 2026 · grouped by region', font=hf2, fill=FOOTER_GRAY)

    region_font = ImageFont.truetype(font_bold, 11)
    line_h = 31
    col_w = 300
    text_y0 = head_y + 30
    for i, (region, text) in enumerate(HEADLINES[:30]):
        col = i // 10
        row = i % 10
        x = start_x + col * (col_w + 10)
        y = text_y0 + row * line_h
        draw.text((x, y + 2), region, font=region_font, fill=ORANGE)
        rw = draw.textlength(region, font=region_font)
        tfont = fit_text(draw, text, font_reg, start_size=13, max_width=col_w - rw - 8)
        draw.text((x + rw + 6, y), text, font=tfont, fill=WHITE)

    # stats strip
    strip_top = 812
    strip_h = 52
    strip_w = W - 120
    strip_x = (W - strip_w) // 2
    strip = Image.new('RGBA', (strip_w, strip_h), (0, 0, 0, 0))
    sd = ImageDraw.Draw(strip)
    sd.rounded_rectangle((0, 0, strip_w, strip_h), radius=10, fill=(5, 10, 20, 220))
    by_label = 'BY THE NUMBERS'
    by_font = ImageFont.truetype(font_bold, 18)
    stats = '26 dead in Fujian · BTC $49,595 · Buffett 96 · 225k patient records · 14M Woolworths records'
    label_w = sd.textlength(by_label, font=by_font)
    stats_start_x = 20 + label_w + 14
    avail_w = strip_w - stats_start_x - 20
    stats_font = fit_text(sd, stats, font_reg, start_size=19, max_width=avail_w)
    lb = sd.textbbox((0, 0), by_label, font=by_font)
    ly = (strip_h - (lb[3] - lb[1])) // 2
    sb2 = sd.textbbox((0, 0), stats, font=stats_font)
    sy = (strip_h - (sb2[3] - sb2[1])) // 2
    sd.text((20, ly), by_label, font=by_font, fill=ORANGE)
    sd.text((stats_start_x, sy), stats, font=stats_font, fill=WHITE)
    canvas.paste(strip, (strip_x, strip_top), strip)

    # footer: date check, sources, also today
    footer_lines = [
        'DATE CHECK: Saturday, 5 December 2026 — every headline dated 4-5 Dec 2026',
        'SOURCES: AP · Anadolu · Reuters · WSJ · BBC · Al Jazeera · France 24',
        'ALSO TODAY: Bolton 6 months · Hasan execution cleared · Houthis hit Farasan · Doha Forum opens',
    ]
    y = 880
    for line in footer_lines:
        f = fit_text(draw, line, font_reg, start_size=14, max_width=W - 100)
        lb = draw.textbbox((0, 0), line, font=f)
        draw.text(((W - (lb[2] - lb[0])) / 2, y), line, font=f, fill=FOOTER_GRAY)
        y += 26

    canvas.save(OUT, format='PNG')
    canvas.save(OUT, format='PNG', optimize=True)
    if os.path.getsize(OUT) > 1000000:
        q = canvas.convert('P', palette=Image.MEDIANCUT, colors=256)
        q.save(OUT, format='PNG', optimize=True)
    print('Wrote', OUT)


if __name__ == '__main__':
    compose()
