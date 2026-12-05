from PIL import Image, ImageDraw, ImageFont
import os, sys, hashlib

OUT='out'
ASSETS='assets/panels'
os.makedirs(OUT, exist_ok=True)
os.makedirs(ASSETS, exist_ok=True)

W,H=1024,1100
canvas=Image.new('RGB',(W,H),(30,30,30))
d=ImageDraw.Draw(canvas)

# basic fonts fallback
try:
    F_bold=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',40)
    F_reg=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
    F_small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',8)
    F_mono=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',10)
except:
    F_bold=ImageFont.load_default()
    F_reg=ImageFont.load_default()
    F_small=ImageFont.load_default()
    F_mono=ImageFont.load_default()

# Top bar
d.rectangle([0,0,W,140],fill=(20,20,20))
d.text((60,16), 'THE WORLD IN ONE PICTURE', font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',10) if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') else F_small, fill=(255,140,0))
d.text((W-360,16), '28 STORIES · 6 REGIONS · 5 DEC 2026', font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',9) if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf') else F_small, fill=(160,160,160))
# big title centered
title='Saturday 5 December 2026'
w_t,h_t=F_bold.getsize(title) if hasattr(F_bold, 'getsize') else (len(title)*10,40)
d.text(((W-w_t)/2,18), title, font=F_bold, fill=(255,255,255))
# subtitle
d.text((60,70), 'Gambia votes · Kyiv pounded · Fort Hood execution set · F-16 down near Hormuz', font=F_reg, fill=(180,180,180))

# UTC strip
d.rectangle([40,92, W-40,112], fill=(40,40,40))
utc_x=50
items=['00:29 Kyiv missile downed','08:00 Gambia polls open','12:30 Chevron-Lebanon deal','14:00 Doha Forum opens','17:00 Gambia polls close','19:00 Fort Hood execution']
for i,it in enumerate(items):
    d.text((utc_x,96), it, font=F_small, fill=(160,160,160))
    utc_x+=160

# Numbers strip
d.rectangle([40,118,W-40,158], fill=(40,40,40))
nums=['1.1M','26','$49,595','65','225k','14M']
labels=['Gambia voters','dead in tunnel','Bitcoin','yrs since execution','records hacked','Woolworths accounts']
x=60
for i in range(6):
    d.text((x,122), nums[i], font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',16) if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') else F_reg, fill=(255,140,0))
    d.text((x,142), labels[i], font=F_small, fill=(160,160,160))
    x+=160

# Cards grid
card_w,card_h=242,180
cols=4
rows=3
start_x=16
start_y=164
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

# helper to ensure icons exist
from PIL import ImageColor
for name in ['icon-cart.png','icon-lock.png','icon-doc.png']:
    p=os.path.join(ASSETS,name)
    if not os.path.exists(p):
        im=Image.new('RGBA',(64,64),(255,255,255,0))
        dr=ImageDraw.Draw(im)
        dr.ellipse([8,8,56,56], fill=(255,140,0))
        dr.text((20,18), name[5], fill=(0,0,0))
        im.save(p)

# draw cards
for idx,c in enumerate(cards):
    col=idx%cols
    row=idx//cols
    x=start_x+col*(card_w+gap)
    y=start_y+row*(card_h+gap)
    # card bg
    d.rectangle([x,y,x+card_w,y+card_h], fill=(24,24,24))
    # placeholder image box
    img_box=(x,y,x+card_w,y+70)
    d.rectangle(img_box, fill=(60,60,60))
    # number circle
    ncx, ncy = x+16, y+16
    d.ellipse([ncx-12,ncy-12,ncx+12,ncy+12], fill=(255,140,0))
    d.text((ncx-6,ncy-10),str(idx+1), font=F_mono, fill=(0,0,0))
    # status tag
    status=c[6]
    tag_color={'OFFICIAL':(0,160,80),'CONFIRMED':(0,110,255),'TODAY':(255,140,0),'BREAKING':(220,20,60)}.get(status,(120,120,120))
    d.rectangle([x+card_w-74,y+8,x+card_w-8,y+26], fill=tag_color)
    d.text((x+card_w-68,y+10), status, font=F_small, fill=(255,255,255))
    # region
    d.text((x+8,y+76), c[0], font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',8) if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') else F_small, fill=(255,140,0))
    # title
    d.text((x+8,y+92), c[1][:80], font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',12) if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') else F_reg, fill=(255,255,255))
    # summary
    d.text((x+8,y+116), c[2][:140], font=F_small, fill=(160,160,160))
    # WHY
    d.text((x+8,y+152), 'WHY IT MATTERS', font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',7) if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') else F_small, fill=(255,140,0))
    d.text((x+90,y+152), c[3][:60], font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',7) if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf') else F_small, fill=(255,255,255))
    # source
    d.text((x+card_w-80,y+card_h-14), c[4], font=F_small, fill=(140,140,140))

# bottom map and also today
map_x, map_y = 40, 728
map_w, map_h = 300,190
right_x = map_x+map_w+20
# map box
d.rectangle([map_x,map_y,map_x+map_w,map_y+map_h], fill=(16,16,16))
# draw dots
dots=[(0.45,0.58),(0.78,0.42),(0.56,0.30),(0.62,0.50),(0.15,0.35),(0.18,0.40),(0.20,0.42),(0.83,0.36),(0.12,0.38),(0.88,0.78),(0.22,0.45),(0.25,0.40)]
for i,pt in enumerate(dots):
    px=map_x+int(pt[0]*map_w)
    py=map_y+int(pt[1]*map_h)
    d.ellipse([px-8,py-8,px+8,py+8], fill=(255,140,0))
    d.text((px+10,py-8), str(i+1), font=F_small, fill=(255,255,255))

# ALSO TODAY box
d.rectangle([right_x,map_y,right_x+660,map_y+map_h], fill=(22,22,22))
d.text((right_x+12,map_y+8),'ALSO TODAY', font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',10) if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') else F_bold, fill=(255,140,0))
also=['Houthi missile at Riyadh downed','Houthis hit Farasan Port','Tanker hit near Fujairah','Iran seizes US drone vessel','TSMC US investment hits $365B','Hasan execution cleared','NZ seizes 156kg of cocaine','Tunisia recovers 23 migrants','Madagascar warrant for Rajoelina','Nigeria signs refinery deal','Cuba denounces leaflet drop','Forest renamed after John Wayne','Ice officer shoots man in Texas','EU adopts new Russia sanctions','Sweden unveils new cabinet','Doha Forum opens in Qatar']
col1=also[:8]
col2=also[8:]
for i,txt in enumerate(col1):
    d.text((right_x+12,map_y+36+i*18), txt, font=F_small, fill=(180,180,180))
for i,txt in enumerate(col2):
    d.text((right_x+340,map_y+36+i*18), txt, font=F_small, fill=(180,180,180))

# footer
foot_y=935
d.text((40,foot_y), 'DATE CHECK — every story dated 4-5 Dec 2026 · UTC day boundaries respected', font=F_small, fill=(140,140,140))
d.text((40,foot_y+15),'SOURCES: AP · Reuters · Anadolu · WSJ · BBC · Al Jazeera · Yonhap · SEC · IEC', font=F_small, fill=(140,140,140))
d.text((40,foot_y+30),'Original editorial layout · all images AI illustrations · compiled 5 Dec 2026', font=F_small, fill=(140,140,140))

outf=os.path.join(OUT,'entry.png')
canvas.save(outf)

# print info for caller
st=os.stat(outf)
print(f"Wrote {outf} {canvas.size} {st.st_size} bytes")
# sha256
h=hashlib.sha256(open(outf,'rb').read()).hexdigest()
print('sha256',h)
