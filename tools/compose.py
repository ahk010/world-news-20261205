from PIL import Image, ImageDraw, ImageFont
import os, sys, hashlib, textwrap

OUT='out'
ASSETS='assets/panels'
os.makedirs(OUT, exist_ok=True)
os.makedirs(ASSETS, exist_ok=True)

W,H=1024,1024
bg_color=(11,31,58) # #0B1F3A
canvas=Image.new('RGB',(W,H),bg_color)
d=ImageDraw.Draw(canvas)

# fonts
def load_font(name, size, bold=False):
    paths=[f'/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']
    for p in paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except:
                continue
    return ImageFont.load_default()

F_title=load_font('bold',40)
F_top_small=load_font('reg',10)
F_top_right=load_font('reg',9)
F_sub=load_font('reg',12)
F_utc=load_font('reg',8)
F_num=load_font('bold',16)
F_num_label=load_font('reg',8)
F_region=load_font('bold',8)
F_head=load_font('bold',12)
F_summary=load_font('reg',8)
F_why_label=load_font('bold',7)
F_why_text=load_font('reg',8)
F_source=load_font('reg',7)
F_also_title=load_font('bold',10)
F_also=load_font('reg',8)
F_footer=load_font('reg',8)

# Helper: wrap text to fit pixel width, max lines with ellipsis
def wrap_pixels(text, font, max_width, max_lines):
    words=text.split()
    lines=[]
    cur=''
    for w in words:
        test = (cur + ' ' + w).strip()
        if d.textlength(test, font=font) <= max_width:
            cur = test
        else:
            if cur=='':
                # single long word, truncate
                cur=w
            lines.append(cur)
            cur=w
            if len(lines)>=max_lines:
                break
    if cur and len(lines)<max_lines:
        lines.append(cur)
    # if overflow
    if len(lines)>max_lines:
        lines=lines[:max_lines]
    if len(lines)==max_lines:
        # ensure last line fits, add ellipsis if needed
        last=lines[-1]
        while d.textlength(last + '...', font=font) > max_width and len(last)>0:
            last=last[:-1]
        lines[-1]= last + ('...' if last!=lines[-1] else '')
    return lines

# Top elements
d.text((16,8), 'THE WORLD IN ONE PICTURE', font=F_top_small, fill=(255,140,0))
title='Saturday 5 December 2026'
# ensure centered and not overlapping top-left
w_title=d.textlength(title, font=F_title)
d_title_x=(W-w_title)/2
# right top text right aligned
right_txt='28 STORIES · 6 REGIONS · 5 DEC 2026'
w_rt=d.textlength(right_txt, font=F_top_right)
d.text((W-16-w_rt,8), right_txt, font=F_top_right, fill=(160,160,160))
# ensure no overlap: if title overlaps left or right texts, nudge title
left_limit=16+ d.textlength('THE WORLD IN ONE PICTURE', font=F_top_small) + 8
right_limit=W-16-w_rt-8
if d_title_x < left_limit:
    d_title_x = left_limit
if d_title_x + w_title > right_limit:
    d_title_x = right_limit - w_title
d.text((d_title_x,16), title, font=F_title, fill=(255,255,255))

# subtitle
subtitle='Gambia votes · Kyiv pounded · Fort Hood execution set · F-16 down near Hormuz'
w_sub=d.textlength(subtitle, font=F_sub)
d_sub_x=(W-w_sub)/2
d.text((d_sub_x,64), subtitle, font=F_sub, fill=(180,180,180))

# UTC strip
d.rounded_rectangle([40,86,W-40,104], radius=6, fill=(6,18,40))
utc_items=['00:29 Kyiv missile downed','08:00 Gambia polls open','12:30 Chevron-Lebanon deal','14:00 Doha Forum opens','17:00 Gambia polls close','19:00 Fort Hood execution']
spacing=(W-80)/6
for i,it in enumerate(utc_items):
    x=40 + i*spacing + 8
    d.text((x,88), it, font=F_utc, fill=(170,170,170))

# Numbers strip
d.rounded_rectangle([40,110,W-40,152], radius=6, fill=(6,18,40))
nums=['1.1M','26','$49,595','65','225k','14M']
labels=['Gambia voters','dead in tunnel','Bitcoin','yrs since execution','records hacked','Woolworths accounts']
for i in range(6):
    x=40 + i*spacing + 8
    d.text((x,116), nums[i], font=F_num, fill=(255,140,0))
    d.text((x,136), labels[i], font=F_num_label, fill=(160,160,160))

# Cards
card_w,card_h=242,178
cols=4
rows=3
start_x=16
start_y=160
gap=8
cards=[
('THE GAMBIA','Gambia votes with marbles','Over 1.1M voters drop marbles to pick a president; Adama Barrow seeks a third term.','Only the second vote since Jammeh\'s 2017 ouster.','IEC · Al Jazeera','gambia-vote-v2.jpg','TODAY'),
('CHINA','Tunnel fire kills 26','A truck blaze in a Fujian tunnel trapped a bus; 10 injured, driver detained.','Deadliest tunnel fire in Fujian in years.','Xinhua · AP','china-tunnel.jpg','CONFIRMED'),
('UKRAINE','Kyiv pounded; Poland vows reply','Russian strikes killed 2 in Kyiv; Poland says it may shoot down missiles over Ukraine.','Warsaw shifts from aid to direct air defence.','Ukrinform · Reuters','kyiv-poland.jpg','BREAKING'),
('HORMUZ','F-16 down, pilot rescued','A US jet went down near the Strait of Hormuz; a drone boat recovered the pilot.','First US jet lost near Hormuz since 2024.','WSJ · CENTCOM','hormuz-f16.jpg','OFFICIAL'),
('MARKETS','Bitcoin falls below $50,000','BTC hit $49,595, down 38% in a month, its first break below $50K since 2024.','$1.2B liquidated in 24 hours.','CoinMarketCap','btc-crash.jpg','TODAY'),
('OBITUARY','Buffett dies at 96','The Oracle of Omaha ran Berkshire for six decades; Greg Abel takes over.','End of an era for Berkshire\'s founder.','Berkshire · WSJ','buffett-obit.jpg','CONFIRMED'),
('UNITED STATES','Bolton gets six months','Ex-national security adviser sentenced for keeping classified records; fined $2M.','First senior Trump official jailed.','AP · Reuters','icon-gavel.jpg','OFFICIAL'),
('SOUTH KOREA','Yoon sentence cut to 23 years','Appeals court reduced his term over drone incursions into the North.','Court cites drone incursions into the North.','Yonhap','icon-seoul.jpg','CONFIRMED'),
('TECHNOLOGY','Nvidia misses 10-Q filing','The board is probing CEO Jensen Huang as the chipmaker delays its report.','Governance crisis at the AI-chip champion.','SEC filing','icon-chip.jpg','BREAKING'),
('AUSTRALIA','Woolworths hack hits 14M','Australia\'s largest retailer says 14M customer accounts were exposed in a breach.','Biggest retail breach in Australian history.','ABC · Reuters','icon-cart.png','BREAKING'),
('HEALTH','Ransomware hits 225k records','A hospital chain says 225,000 patient records were stolen in a ransomware attack.','Patient data theft keeps rising nationwide.','AP · HIPAA Journal','icon-lock.png','CONFIRMED'),
('UNITED STATES','Epstein files bill reaches Trump','Bipartisan bill forcing release of Epstein files passed the House and reached the president.','Tests Trump\'s promise to release the files.','AP · Reuters','icon-doc.png','TODAY')
]

last_line_positions=[]
for idx,c in enumerate(cards):
    col=idx%cols
    row=idx//cols
    x=start_x+col*(card_w+gap)
    y=start_y+row*(card_h+gap)
    # card bg
    d.rectangle([x,y,x+card_w,y+card_h], fill=(8,16,30))
    # image cover
    img_path=os.path.join(ASSETS,c[5])
    if os.path.exists(img_path):
        try:
            im=Image.open(img_path).convert('RGB')
            im=im.resize((card_w,70), Image.LANCZOS)
            canvas.paste(im,(x,y))
        except:
            d.rectangle([x,y,x+card_w,y+70], fill=(60,60,60))
    else:
        # custom simple SVG-like icons for specific names inside the image area
        if c[5] in ['icon-cart.png','icon-lock.png','icon-doc.png']:
            icon_bg=(8,16,30)
            icon_im=Image.new('RGB',(card_w,70),icon_bg)
            idraw=ImageDraw.Draw(icon_im)
            cx = card_w//2
            cy = 35
            s=48
            left = cx - s//2
            top = cy - s//2
            # draw cart
            if c[5]=='icon-cart.png':
                # draw basket trapezoid (orange) and two wheels
                idraw.polygon([(left+6, top+18),(left+s-6, top+18),(left+s-18, top+6),(left+18, top+6)], outline=(255,140,0), fill=None, width=3)
                # handle
                idraw.line([(left+6, top+18),(left+2, top)], fill=(255,140,0), width=3)
                # wheels
                idraw.ellipse([left+10, top+30, left+18, top+38], outline=(255,140,0), width=3)
                idraw.ellipse([left+s-18, top+30, left+s-10, top+38], outline=(255,140,0), width=3)
            elif c[5]=='icon-lock.png':
                # lock body orange rectangle
                idraw.rectangle([left+10, top+18, left+s-10, top+38], outline=(255,140,0), width=3)
                # shackle white arc
                idraw.arc([left+12, top+2, left+s-12, top+36], start=180, end=360, fill=(255,255,255), width=3)
            elif c[5]=='icon-doc.png':
                # paper white rectangle with orange folded corner and gray lines
                idraw.rectangle([left+6, top+6, left+s-8, top+s-6], outline=(255,255,255), fill=None, width=2)
                # folded corner
                idraw.polygon([(left+s-20, top+6),(left+s-8, top+6),(left+s-8, top+18)], fill=(255,140,0))
                # gray lines
                idraw.line([(left+12, top+20),(left+s-14, top+20)], fill=(180,180,180), width=2)
                idraw.line([(left+12, top+28),(left+s-20, top+28)], fill=(180,180,180), width=2)
                idraw.line([(left+12, top+36),(left+s-24, top+36)], fill=(180,180,180), width=2)
            canvas.paste(icon_im,(x,y))
        else:
            d.rectangle([x,y,x+card_w,y+70], fill=(60,60,60))
    # number circle 24px
    ncx, ncy = x+16, y+12
    d.ellipse([ncx-12,ncy-12,ncx+12,ncy+12], fill=(255,140,0))
    d.text((ncx-6,ncy-10),str(idx+1), font=F_region, fill=(0,0,0))
    # status tag
    status=c[6]
    tag_color={'OFFICIAL':(0,160,80),'CONFIRMED':(0,110,255),'TODAY':(255,140,0),'BREAKING':(220,20,60)}.get(status,(120,120,120))
    d.rectangle([x+card_w-8-64,y+6,x+card_w-8,y+6+16], fill=tag_color)
    # status text centered
    st_w=d.textlength(status, font=F_utc)
    d.text((x+card_w-8-32 - st_w/2, y+8), status, font=F_utc, fill=(255,255,255))
    # region
    d.text((x+8,y+76), c[0], font=F_region, fill=(255,140,0))
    # title wrap max 2 lines within width card_w-20
    title_lines=wrap_pixels(c[1], F_head, card_w-20, 2)
    ty= y+90
    for line in title_lines:
        d.text((x+8,ty), line, font=F_head, fill=(255,255,255))
        ty+= F_head.size * 1.35
    # summary wrap 2 lines within card_w-20
    sum_lines=wrap_pixels(c[2], F_summary, card_w-20, 2)
    sy=y+124
    for line in sum_lines:
        d.text((x+8,sy), line, font=F_summary, fill=(160,160,160))
        sy+= F_summary.size * 1.6
    # WHY
    d.text((x+8,y+152), 'WHY IT MATTERS', font=F_why_label, fill=(255,140,0))
    # why text one line starting x+104, max width card_w-104-8
    why_max_w = card_w - 104 - 8
    why_text = wrap_pixels(c[3], F_why_text, why_max_w, 1)[0]
    d.text((x+104,y+152), why_text, font=F_why_text, fill=(255,255,255))
    # source right bottom
    d.text((x+card_w-8 - d.textlength(c[4], font=F_source), y+card_h-12), c[4], font=F_source, fill=(140,140,140))
    # record last line y coordinate (last of summary or why)
    last_y = max(sy, y+152)
    last_line_positions.append(last_y)

# bottom map and also today
map_x, map_y = 40, 722
map_w, map_h = 300,210
right_x = map_x+map_w+20
# map image
map_path=os.path.join(ASSETS,'world-map.jpg')
if os.path.exists(map_path):
    try:
        m=Image.open(map_path).convert('RGB').resize((map_w,map_h), Image.LANCZOS)
        canvas.paste(m,(map_x,map_y))
    except:
        d.rectangle([map_x,map_y,map_x+map_w,map_y+map_h], fill=(16,16,16))
else:
    d.rectangle([map_x,map_y,map_x+map_w,map_y+map_h], fill=(16,16,16))
# dots with geographic labels and de-overlap by 8px if needed
dots=[(0.46,0.47),(0.78,0.42),(0.56,0.30),(0.62,0.50),(0.14,0.34),(0.18,0.37),(0.22,0.40),(0.83,0.36),(0.12,0.44),(0.88,0.78),(0.17,0.47),(0.21,0.50)]
# desired regions order check (for reference): 1 W.AF,2 China,3 Ukraine,4 Hormuz,5 US,6 US,7 US,8 Korea,9 US,10 Australia,11 US,12 US
placed=[]
for i,pt in enumerate(dots):
    px=map_x+int(pt[0]*map_w)
    py=map_y+int(pt[1]*map_h)
    # check overlap with previous points: if same or within 12px, shift up/down by 8px alternately
    shift=0
    for j,(ox,oy) in enumerate(placed):
        if abs(px-ox)<=12 and abs(py-oy)<=12:
            # alternate shift up/down by 8px
            shift = (8 if (i%2==0) else -8)
            py += shift
    placed.append((px,py))
    d.ellipse([px-8,py-8,px+8,py+8], fill=(255,140,0))
    d.text((px+10,py-8), str(i+1), font=F_region, fill=(255,255,255))

# ALSO TODAY box
d.rounded_rectangle([right_x,map_y,right_x+660,map_y+map_h], radius=8, fill=(8,16,30))
d.text((right_x+12,map_y+8),'ALSO TODAY', font=F_also_title, fill=(255,140,0))
also=['Houthi missile at Riyadh downed','Houthis hit Farasan Port','Tanker hit near Fujairah','Iran seizes US drone vessel','TSMC US investment hits $365B','Hasan execution cleared','NZ seizes 156kg of cocaine','Tunisia recovers 23 migrants','Madagascar warrant for Rajoelina','Nigeria signs refinery deal','Cuba denounces leaflet drop','Forest renamed after John Wayne','Ice officer shoots man in Texas','EU adopts new Russia sanctions','Sweden unveils new cabinet','Doha Forum opens in Qatar']
col1=also[:8]
col2=also[8:]
for i,txt in enumerate(col1):
    d.text((right_x+12,map_y+36+i*18), txt, font=F_also, fill=(180,180,180))
for i,txt in enumerate(col2):
    d.text((right_x+340,map_y+36+i*18), txt, font=F_also, fill=(180,180,180))

# footer three lines left-aligned at y=975/990/1005
foot_lines=['DATE CHECK — every story dated 4-5 Dec 2026 · UTC day boundaries respected','SOURCES: AP · Reuters · Anadolu · WSJ · BBC · Al Jazeera · Yonhap · SEC · IEC','Original editorial layout · all images AI illustrations · compiled 5 Dec 2026']
for i,l in enumerate(foot_lines):
    d.text((16,975 + i*15), l, font=F_footer, fill=(140,140,140))

# print last line positions for each card
for i,ypos in enumerate(last_line_positions, start=1):
    print(f'Card {i} last-line-y: {ypos}')

outf=os.path.join(OUT,'entry.png')
canvas.save(outf)
st=os.stat(outf)
print(f'Wrote {outf} {canvas.size} {st.st_size} bytes')
sha=hashlib.sha256(open(outf,'rb').read()).hexdigest()
print('sha256',sha)
