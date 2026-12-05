#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
import os

ROOT = os.path.dirname(os.path.dirname(__file__))
ASSETS = os.path.join(ROOT, 'assets', 'panels')
OUT = os.path.join(ROOT, 'entry.png')

font_bold = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
font_reg = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'

PANELS = [
    ('RUSSIA', 'Nuclear center blast kills 5', 'russia-blast.jpg'),
    ('SPACE', 'China tests orbital weapon', 'china-space.jpg'),
    ('MARKETS', 'Nvidia shock sinks stocks', 'markets-nvidia.jpg'),
    ('MIDDLE EAST', 'Trump backs Israel on Iran', 'iran-strikes.jpg'),
    ('AFRICA', 'Gambia votes for president', 'gambia-vote.jpg'),
    ('EUROPE', 'Paris suspends 108 aides', 'paris-school.jpg'),
]

W = H = 1024
BG = (11,31,58)  # #0B1F3A
ORANGE = (255,140,0)
WHITE = (255,255,255)
FOOTER_GRAY = (170,170,170)


def rounded_mask(size, r=20):
    w,h = size
    mask = Image.new('L', size, 0)
    d = ImageDraw.Draw(mask)
    d.rounded_rectangle((0,0,w,h), radius=r, fill=255)
    return mask


def fit_font(draw, text, font_path, max_w, max_h, start_size=36, bold=False):
    # keep for legacy uses: try to fit within width and height
    size = start_size
    font = ImageFont.truetype(font_path, size)
    def ss(f, t):
        b = draw.textbbox((0,0), t, font=f)
        return (b[2]-b[0], b[3]-b[1])
    while (ss(font, text)[0] > max_w or ss(font, text)[1] > max_h) and size>6:
        size -= 1
        font = ImageFont.truetype(font_path, size)
    return font


def fit_text(draw, text, font_path, start_size, max_width):
    """Return an ImageFont whose size is at most start_size and such that
    draw.textlength(text, font=font) <= max_width. Decreases size by 1 each loop.
    """
    size = start_size
    font = ImageFont.truetype(font_path, size)
    # Pillow: draw.textlength gives advance width
    while size>6 and draw.textlength(text, font=font) > max_width:
        size -= 1
        font = ImageFont.truetype(font_path, size)
    return font


def draw_panel(tile, img_path, size=(320,300)):
    w,h = size
    # open and resize cover-style
    try:
        im = Image.open(img_path).convert('RGB')
    except Exception:
        im = Image.new('RGB', size, (80,80,80))
    im_ratio = im.width / im.height
    target_ratio = w / h
    if im_ratio > target_ratio:
        # too wide
        new_h = h
        new_w = int(im_ratio * new_h)
    else:
        new_w = w
        new_h = int(new_w / im_ratio)
    im = im.resize((new_w, new_h), Image.LANCZOS)
    # crop center
    left = (new_w - w)//2
    top = (new_h - h)//2
    im = im.crop((left, top, left+w, top+h))

    base = Image.new('RGB', (w,h), (0,0,0))
    base.paste(im, (0,0))

    # gradient bar at bottom
    grad_h = int(h*0.28)
    grad = Image.new('RGBA', (w, grad_h), (0,0,0,0))
    gd = ImageDraw.Draw(grad)
    for i in range(grad_h):
        a = int(180 * (i/grad_h))
        gd.line([(0,i),(w,i)], fill=(5,10,20,a))
    base.paste(grad, (0,h-grad_h), grad)

    draw = ImageDraw.Draw(base)
    # label and title
    label_font = fit_font(draw, tile[0], font_bold, max_w=int(w*0.9), max_h=40, start_size=28)
    title_font = fit_font(draw, tile[1], font_reg, max_w=int(w*0.9), max_h=grad_h-10, start_size=22)

    pad_x = 12
    # label in orange
    draw.text((pad_x, h-grad_h+8), tile[0], font=label_font, fill=ORANGE)
    # title below label, white bold
    # ensure bold by using bold font
    # adjust y
    lb = draw.textbbox((0,0), tile[0], font=label_font)
    label_h = lb[3]-lb[1]
    y = h - grad_h + 8 + label_h + 4
    # wrap title if needed
    max_title_w = w - pad_x*2
    # simple wrap: reduce fontsize further if too wide
    tf = title_font
    def tsize(f, t):
        b = draw.textbbox((0,0), t, font=f)
        return b[2]-b[0], b[3]-b[1]
    while tsize(tf, tile[1])[0] > max_title_w and tf.size>8:
        tf = ImageFont.truetype(font_reg, tf.size-1)
    draw.text((pad_x, y), tile[1], font=tf, fill=WHITE)

    # rounded mask
    mask = rounded_mask((w,h), r=12)
    out = Image.new('RGBA', (w,h))
    out.paste(base, (0,0), mask)
    return out


def compose():
    canvas = Image.new('RGB', (W,H), BG)
    draw = ImageDraw.Draw(canvas)

    # top texts
    top_label = 'THE WORLD IN ONE PICTURE'
    date_text = '5 DECEMBER 2026'
    fl_font = ImageFont.truetype(font_reg, 20)
    dt_font = ImageFont.truetype(font_bold, 64)

    tb = draw.textbbox((0,0), top_label, font=fl_font)
    tw = tb[2]-tb[0]
    draw.text(((W-tw)/2, 22), top_label, font=fl_font, fill=ORANGE)
    db = draw.textbbox((0,0), date_text, font=dt_font)
    dtw = db[2]-db[0]
    draw.text(((W-dtw)/2, 52), date_text, font=dt_font, fill=WHITE)

    # layout panels 3 cols x 2 rows
    cols = 3
    rows = 2
    panel_w = 320
    panel_h = 330
    spacing = 14
    total_w = cols*panel_w + (cols-1)*spacing
    start_x = (W - total_w)//2
    start_y = 165

    for idx, info in enumerate(PANELS):
        col = idx % cols
        row = idx // cols
        x = start_x + col*(panel_w+spacing)
        y = start_y + row*(panel_h+spacing)
        img_path = os.path.join(ASSETS, info[2])
        pimg = draw_panel((info[0], info[1]), img_path, size=(panel_w, panel_h))
        canvas.paste(pimg, (x,y), pimg)

    # numbers strip y=865-925
    strip_top = 865
    strip_h = 60
    strip_w = W-120
    strip_x = (W-strip_w)//2
    strip_y = strip_top
    r = 12
    strip = Image.new('RGBA', (strip_w, strip_h), (0,0,0,0))
    sd = ImageDraw.Draw(strip)
    sd.rounded_rectangle((0,0,strip_w,strip_h), radius=r, fill=(5,10,20,220))
    # label and text
    by_label = 'BY THE NUMBERS'
    # fixed label font 22px bold
    by_font = ImageFont.truetype(font_bold, 22)
    stats = '5 dead in Sarov blast · 570+ Gaza meningitis cases · 108 Paris aides suspended'
    # measure label width (use textlength)
    label_w = sd.textlength(by_label, font=by_font)
    # stats start x (strip local coords), left padding 24
    stats_start_x = 24 + label_w + 16
    avail_w = strip_w - stats_start_x - 24
    # fit stats text starting at 24px.. start_size 24, min 14
    stats_font = fit_text(sd, stats, font_reg, start_size=24, max_width=avail_w)
    # vertical centering
    lbbox = sd.textbbox((0,0), by_label, font=by_font)
    label_h = lbbox[3]-lbbox[1]
    ly = (strip_h - label_h)//2
    sbbox = sd.textbbox((0,0), stats, font=stats_font)
    sf_h = sbbox[3]-sbbox[1]
    sy = (strip_h - sf_h)//2
    # draw once
    sd.text((24, ly), by_label, font=by_font, fill=ORANGE)
    sd.text((stats_start_x, sy), stats, font=stats_font, fill=WHITE)
    canvas.paste(strip, (strip_x, strip_y), strip)

    # footer at y ~955
    footer = 'ALSO TODAY: Putin to skip US-hosted G20 · Gaza meningitis cases top 570 · Buffett buried privately · Lagarde to chair WEF · Texas SWAT shooting wounds 5 deputies · Volunteers Day marked worldwide'
    ffont = ImageFont.truetype(font_reg, 17)
    # wrap to two lines
    max_w = W-120
    words = footer.split(' ')
    lines = []
    cur = ''
    for w in words:
        tb = draw.textbbox((0,0), (cur+' '+w).strip(), font=ffont)
        if (tb[2]-tb[0]) <= max_w and (len(lines)<1 or tb[2]-tb[0]<=max_w):
            cur = (cur+' '+w).strip()
        else:
            lines.append(cur)
            cur = w
        if len(lines)>=2:
            break
    if cur and len(lines)<2:
        lines.append(cur)
    y = 955
    for i,l in enumerate(lines):
        lb = draw.textbbox((0,0), l, font=ffont)
        lw = lb[2]-lb[0]
        draw.text(((W - lw)/2, y + i*22), l, font=ffont, fill=FOOTER_GRAY)

    # save with optimization and possible quantize
    canvas.save(OUT, format='PNG')
    # try optimized save
    canvas.save(OUT, format='PNG', optimize=True)
    size = os.path.getsize(OUT)
    if size>1000000:
        # quantize to 256 colors using median cut
        q = canvas.convert('P', palette=Image.MEDIANCUT, colors=256)
        q.save(OUT, format='PNG', optimize=True)

    print('Wrote', OUT)

if __name__=='__main__':
    compose()