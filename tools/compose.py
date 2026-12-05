#!/usr/bin/env python3
"""
Generates entry.png for the news front page (1024x1024) deterministically.
Uses local assets in assets/panels/. No network.
"""
from PIL import Image, ImageDraw, ImageFont, ImageOps
import os, sys, hashlib, textwrap, random
random.seed(0)
OUT='entry.png'
W,H=1024,1024
bg='#0B1F3A'
assets_dir='assets/panels'
# image filenames from the spec
cards=[('1','gambia-vote-v2.jpg'),('2','china-tunnel.jpg'),('3','kyiv-poland.jpg'),('4','hormuz-f16.jpg'),('5','btc-crash.jpg'),('6','buffett-obit.jpg'),('7','icon-gavel.jpg'),('8','icon-seoul.jpg'),('9','icon-chip.jpg')]
also_today=[
"Houthi missile at Riyadh downed","Houthis hit Farasan Port","Tanker hit near Fujairah",
"Doha Forum opens in Qatar","Hasan execution cleared","TSMC US investment hits $365B",
"Epstein files bill reaches Trump","Woolworths hack hits 14M","NZ seizes 156kg of cocaine",
"Tunisia recovers 23 migrants","Madagascar warrant for Rajoelina","Sweden unveils new cabinet"
]
# try load fonts
def load_font(preferred, size):
    try:
        return ImageFont.truetype(preferred, size)
    except Exception:
        try:
            return ImageFont.truetype("DejaVuSans.ttf", size)
        except Exception:
            return ImageFont.load_default()

# fonts with approximate sizes
font_bold_44=load_font("DejaVuSans-Bold.ttf",38)  # reduced from 44 to fit width
font_bold_12=load_font("DejaVuSans-Bold.ttf",12)
font_bold_18=load_font("DejaVuSans-Bold.ttf",18)
font_bold_11=load_font("DejaVuSans-Bold.ttf",11)
font_bold_9=load_font("DejaVuSans-Bold.ttf",9)
font_44=font_bold_44
font_regular_13=load_font("DejaVuSans.ttf",13)
font_regular_9=load_font("DejaVuSans.ttf",9)
font_regular_8=load_font("DejaVuSans.ttf",8)
font_regular_10=load_font("DejaVuSans.ttf",10)
font_bold_15=load_font("DejaVuSans-Bold.ttf",15)

img=Image.new('RGB',(W,H),bg)
d=ImageDraw.Draw(img)
# Top left small orange
orange='#FF7A00'
grey='#9AA0A6'
white='#FFFFFF'
# Left top
d.text((24,18),"THE WORLD IN ONE PICTURE",font=font_bold_12,fill=orange)
# Right top grey small
w = d.textbbox((0,0),"21 STORIES · 6 REGIONS · 5 DEC 2026",font=font_regular_10)[2]
text = "21 STORIES · 6 REGIONS · 5 DEC 2026"
text_w = d.textbbox((0,0),text,font=font_regular_10)[2]
d.text((W-24-text_w,20),text,font=font_regular_10,fill=grey)
# Center big title
title="Saturday 5 December 2026"
w= d.textbbox((0,0),title,font=font_bold_44)[2]
d.text(((W-w)/2,12),title,font=font_bold_44,fill=white)
# subtitle
sub="Gambia votes · Kyiv pounded · Fort Hood execution set · F-16 down near Hormuz"
w_sub=d.textbbox((0,0),sub,font=font_regular_13)[2]
d.text(((W-w_sub)/2,62),sub,font=font_regular_13,fill=grey)
# themes line
themes="TODAY'S THEMES  war · elections · markets · justice · technology · climate"
themes_w = d.textbbox((0,0),themes,font=font_regular_9)[2]
d.text(((W-themes_w)/2,84),themes,font=font_regular_9,fill=white)

# Numeric bar y=116 to 158 rounded rect
bar_y0,bar_y1=116,158
bar_h=bar_y1-bar_y0
bar_x0=24; bar_x1=W-24
radius=8
bar=Image.new('RGBA',(bar_x1-bar_x0,bar_h),(10,14,20,200))
mask=Image.new('L',bar.size,0)
mask_draw=ImageDraw.Draw(mask)
mask_draw.rounded_rectangle([0,0,bar.size[0]-1,bar.size[1]-1],radius=radius,fill=255)
img.paste(bar,(bar_x0,bar_y0),mask)
# five groups
groups=[('26','dead in tunnel fire'),('1.1M','Gambia voters'),('$49,595','Bitcoin price'),('65 yrs','since last execution'),('225k','patient records hacked')]
group_w=(bar.size[0]-20)/5
for i,(num,txt) in enumerate(groups):
    gx=int(bar_x0+10+i*group_w)
    gy=bar_y0+ (bar_h-18)/2 -10
    d.text((gx,bar_y0+10),num,font=font_bold_18,fill=orange)
    d.text((gx,bar_y0+36),txt,font=font_regular_8,fill=grey)

# 3x3 grid cards
start_x=52; start_y=168; card_w=300; card_h=195; gap=8  # card_h increased from 172 to 195
for idx,(num,fn) in enumerate(cards):
    col=idx%3; row=idx//3
    x=start_x+col*(card_w+gap)
    y=start_y+row*(card_h+gap)
    # card bg
    d.rectangle([x,y,x+card_w,y+card_h],fill='#071426')
    # load image and crop cover 300x78 at top
    im_path=os.path.join(assets_dir,fn)
    try:
        with Image.open(im_path) as im:
            # resize and crop center to 300x78
            target=(card_w,78)
            im_ratio=im.width/im.height
            targ_ratio=target[0]/target[1]
            if im_ratio>targ_ratio:
                # crop width
                new_h=im.height
                new_w=int(targ_ratio*new_h)
            else:
                new_w=im.width
                new_h=int(new_w/targ_ratio)
            imc=ImageOps.fit(im, target, Image.LANCZOS)
            img.paste(imc,(x, y))
    except Exception:
        # placeholder
        d.rectangle([x,y,x+card_w,y+78],fill='#23456A')
    # orange circle with number at top-left of image
    cx,cy=x+18,y+18
    r=16
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=orange)
    tn_w = d.textbbox((0,0),num,font=font_bold_12)[2]
    tn_h = d.textbbox((0,0),num,font=font_bold_12)[3]
    d.text((cx-tn_w/2,cy-tn_h/2),num,font=font_bold_12,fill=white)
    # region name (orange 9 bold) below image
    regions=["THE GAMBIA","CHINA","UKRAINE","HORMUZ","MARKETS","OBITUARY","UNITED STATES","SOUTH KOREA","TECHNOLOGY"]
    region=regions[idx]
    d.text((x+8,y+78+6),region,font=font_bold_9,fill=orange)
    # title two lines max, white bold 13-15
    titles=[
    "Gambia votes with marbles",
    "Tunnel fire kills 26",
    "Kyiv pounded; Poland vows reply",
    "F-16 down, pilot rescued",
    "Bitcoin falls below $50,000",
    "Buffett dies at 96",
    "Bolton gets six months",
    "Yoon sentence cut to 23 years",
    "Nvidia misses 10-Q filing"
    ]
    title=titles[idx]
    # wrap to max 2 lines
    max_width=card_w-16
    # approximate wrap via textwrap
    wrapped=textwrap.wrap(title, width=24)
    if len(wrapped)>2:
        wrapped=wrapped[:2]
        # add ellipsis
        wrapped[1]=wrapped[1][:max(0,len(wrapped[1])-3)]+"..."
    ty=y+78+24
    for line in wrapped:
        d.text((x+8,ty),line,font=font_bold_15,fill=white)
        ty+=18
    # grey two-line summary 9pt
    summaries=[
    "Over 1.1M voters drop marbles to pick a president; Adama Barrow seeks a third term.",
    "A truck blaze in a Fujian tunnel trapped a bus; 10 injured, driver detained.",
    "Russian strikes killed 2 in Kyiv; Poland says it may shoot down missiles over Ukraine.",
    "A US jet went down near the Strait of Hormuz; a drone boat recovered the pilot.",
    "BTC hit $49,595, down 38% in a month, its first break below $50K since 2024.",
    "The Oracle of Omaha ran Berkshire for six decades; Greg Abel takes over.",
    "Ex-national security adviser sentenced for keeping classified records; fined $2M.",
    "Appeals court reduced his term over drone incursions into the North.",
    "The board is probing CEO Jensen Huang as the chipmaker delays its report."
    ]
    summ=summaries[idx]
    s_wrapped=textwrap.wrap(summ, width=42)
    s_wrapped=s_wrapped[:2]
    ty2=y+78+24+36
    for line in s_wrapped:
        d.text((x+8,ty2),line,font=font_regular_9,fill=grey)
        ty2+=12
    # source bottom-right
    sources=["IEC · Al Jazeera","Xinhua · AP","Ukrinform · Reuters","WSJ · CENTCOM","CoinMarketCap","Berkshire · WSJ","AP · Reuters","Yonhap","SEC filing"]
    src=sources[idx]
    sw=d.textbbox((0,0),src,font=font_regular_8)[2]
    d.text((x+card_w-8-sw,y+card_h-12),src,font=font_regular_8,fill=grey)

# bottom left map 300x178 at left (height adjusted to 178)
map_x=24; map_y=168+3* (card_h+gap) + 12
try:
    with Image.open(os.path.join(assets_dir,'world-map.jpg')) as wm:
        wm=ImageOps.fit(wm,(300,178),Image.LANCZOS)
        img.paste(wm,(map_x,map_y))
except Exception:
    d.rectangle([map_x,map_y,map_x+300,map_y+178],fill='#123344')
# draw 9 orange dots approx positions (adjusted)
dot_positions=[(map_x+60,map_y+72),(map_x+220,map_y+102),(map_x+250,map_y+54),(map_x+270,map_y+126),(map_x+200,map_y+54),(map_x+140,map_y+108),(map_x+60,map_y+36),(map_x+230,map_y+27),(map_x+190,map_y+81)]
for i,pos in enumerate(dot_positions):
    d.ellipse([pos[0]-8,pos[1]-8,pos[0]+8,pos[1]+8],fill=orange)
    n=str(i+1)
    tw=d.textbbox((0,0),n,font=font_bold_9)[2]
    d.text((pos[0]-tw/2,pos[1]-6),n,font=font_bold_9,fill=white)

# bottom right ALSO TODAY box (height adjusted to 178)
box_x=map_x+300+24; box_y=map_y; box_w=W-box_x-24; box_h=178
d.rounded_rectangle([box_x,box_y,box_x+box_w,box_y+box_h],radius=10,outline=orange,width=2)
d.text((box_x+12,box_y+8),"ALSO TODAY",font=font_bold_11,fill=orange)
# two columns of 6 items
col1_x=box_x+12; col2_x=box_x+box_w/2+6; y0=box_y+36
for i,item in enumerate(also_today):
    cx = col1_x if i<6 else col2_x
    cy = y0 + (i%6)*18
    d.text((cx,cy),"• "+item,font=font_regular_8,fill=white)

# footer three lines 9pt grey moved to bottom y≈975,992,1009
foot_y=975
lines=[
"DATE CHECK — every story dated 4-5 Dec 2026 · UTC day boundaries respected",
"SOURCES: AP · Reuters · Anadolu · WSJ · BBC · Al Jazeera · Yonhap · SEC · IEC",
"Original editorial layout · all images AI illustrations · compiled 5 Dec 2026"
]
for i,line in enumerate(lines):
    d.text((24,foot_y+i*17),line,font=font_regular_9,fill=grey)

# save optimized to <=1MiB if possible
for optimize_level in [True,False]:
    img.save(OUT,format='PNG',optimize=optimize_level)
    if os.path.getsize(OUT)<=1024*1024:
        break
print(OUT,os.path.getsize(OUT))
# deterministic hash print
with open(OUT,'rb') as f:
    data=f.read()
print('sha256:',hashlib.sha256(data).hexdigest())
