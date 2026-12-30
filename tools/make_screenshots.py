#!/usr/bin/env python3
"""Render Aurora House screenshots with PIL, mirroring game/index.html art direction.
Scenes are drawn from the same palette/geometry constants as the canvas game:
deep-navy night, aurora ribbons, pale pebbled sheet, teal Aurora vs coral Ember.
"""
import math, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W,H=1280,720
SHEET=(118,118,1162,602); HOUSE=(1002,360); HR=126; HACK=(205,360)
TEAL=(15,181,168); TEAL_D=(6,122,120); CORAL=(255,90,78); CORAL_D=(185,47,47)
OUT=os.path.join(os.path.dirname(__file__),'..','screenshots')

def font(size,bold=False):
    names=['DejaVuSerif-Bold.ttf' if bold else 'DejaVuSerif.ttf','DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf']
    for base in ['/usr/share/fonts/truetype/dejavu/','/usr/share/fonts/']:
        for n in names:
            p=base+n
            if os.path.exists(p): return ImageFont.truetype(p,size)
    return ImageFont.load_default()

def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))

def background(rng):
    img=Image.new('RGB',(W,H))
    d=ImageDraw.Draw(img)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=lerp((7,23,53),(4,16,31),t) if t>.5 else lerp((10,43,74),(7,23,53),t*2))
    for _ in range(220):
        x,y=rng.random()*W,rng.random()*H*.85;r=rng.random()*1.8+.4
        d.ellipse([x-r,y-r,x+r,y+r],fill=(220,250,255))
    # aurora ribbons on an alpha layer, blurred for glow
    glow=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(glow)
    for band,(col,alpha,width) in enumerate([((64,255,190),95,30),((80,190,255),70,22),((190,120,255),52,16)]):
        pts=[]
        for x in range(-20,W+21,16):
            y=36+band*30+math.sin(x*.006+band*1.7)*24+math.sin(x*.017-band)*7
            pts.append((x,y))
        gd.line(pts,fill=col+(alpha,),width=width,joint='curve')
    img.paste(Image.alpha_composite(img.convert('RGBA'),glow.filter(ImageFilter.GaussianBlur(9))).convert('RGB'),(0,0))
    d=ImageDraw.Draw(img)
    for x in range(-10,W,34):
        h=42+((x*37)%43); d.polygon([(x,H),(x+17,H-h-38),(x+34,H)],fill=(3,16,31))
    return img

def sheet(img,rng,trail=None):
    d=ImageDraw.Draw(img,'RGBA')
    d.rounded_rectangle([SHEET[0]+6,SHEET[1]+14,SHEET[2]+6,SHEET[3]+14],28,fill=(0,0,0,90))
    for x in range(SHEET[0],SHEET[2]):
        t=(x-SHEET[0])/(SHEET[2]-SHEET[0]); col=lerp((223,246,251),(205,238,247),t)
        col=lerp(col,(244,253,255),max(0,1-abs(t-.5)*2)*.55)
        d.line([(x,SHEET[1]),(x,SHEET[3])],fill=col)
    # clip-ish pebble: only inside rounded sheet bounds (corners negligible)
    for _ in range(2600):
        x=rng.uniform(SHEET[0]+6,SHEET[2]-6); y=rng.uniform(SHEET[1]+6,SHEET[3]-6); r=rng.random()*1.8+.4
        d.ellipse([x-r,y-r,x+r,y+r],fill=(127,183,201,42))
    if trail:
        for i,(x,y) in enumerate(trail):
            a=int(40+170*i/max(1,len(trail)-1))
            d.ellipse([x-26,y-9,x+26,y+9],fill=(255,255,255,int(a*.75)))
    d.line([(SHEET[0]+24,HOUSE[1]),(SHEET[2]-18,HOUSE[1])],fill=(30,110,150,150),width=3)
    for x,col,label in [(338,(233,79,79),'HOG'),(HOUSE[0],(43,127,184),'TEE'),(HOUSE[0]+HR+24,(233,79,79),'BACK')]:
        d.line([(x,SHEET[1]+14),(x,SHEET[3]-14)],fill=col+(190,),width=4)
        d.text((x,SHEET[1]+28),label,font=font(12,True),fill=col,anchor='mm')
    for r,col in [(HR,(36,119,184)),(HR*.72,(247,253,255)),(HR*.46,(233,79,79)),(HR*.20,(247,253,255))]:
        d.ellipse([HOUSE[0]-r,HOUSE[1]-r,HOUSE[0]+r,HOUSE[1]+r],fill=col,outline=(20,70,110,90),width=2)
    d.ellipse([HOUSE[0]-7,HOUSE[1]-7,HOUSE[0]+7,HOUSE[1]+7],fill=(23,63,99))
    d.rounded_rectangle([HACK[0]-28,HACK[1]-26,HACK[0]-12,HACK[1]+26],6,fill=(36,70,95))
    d.rounded_rectangle([SHEET[0],SHEET[1],SHEET[2],SHEET[3]],26,outline=(190,240,255),width=3)
    return d

def stone(d,x,y,team,r=17,angle=.6):
    main=TEAL if team==0 else CORAL; dark=TEAL_D if team==0 else CORAL_D
    d.ellipse([x-r+4,y-r*.72+7,x+r+4,y+r*.72+7],fill=(10,40,70,72))
    d.ellipse([x-r,y-r,x+r,y+r],fill=(201,216,222),outline=(64,84,95),width=2)
    d.ellipse([x-r*.78,y-r*.78,x+r*.78,y+r*.78],fill=main)
    d.ellipse([x-r*.58,y-r*.58,x+r*.58,y+r*.58],fill=(238,247,248))
    dx,dy=math.cos(angle)*r*.53,math.sin(angle)*r*.53
    d.line([(x-dx,y-dy),(x+dx,y+dy)],fill=dark,width=max(3,int(r*.3)))
    d.ellipse([x-4.5,y-4.5,x+4.5,y+4.5],fill=(159,245,230) if team==0 else (255,194,163))
    d.ellipse([x-r*.62,y-r*.72,x-r*.12,y-r*.38],fill=(255,255,255,190))

def panel(d,box,fill=(6,24,43,205)):
    d.rounded_rectangle(box,16,fill=fill,outline=(159,245,230,95),width=2)

def hud(d,end,score,hammer,msg,sub,left=(4,3),power=.62):
    panel(d,[28,22,458,100]); d.text((48,48),'AURORA HOUSE',font=font(27,True),fill=(255,255,255),anchor='lm')
    d.text((48,76),f'Midnight Curling League · End {end} of 4',font=font(16),fill=(169,232,223),anchor='lm')
    panel(d,[478,22,802,100]); d.text((640,48),f'AURORA  {score[0]}  —  {score[1]}  EMBER',font=font(21,True),fill=(255,255,255),anchor='mm')
    d.text((640,76),f'Hammer: {hammer}',font=font(15),fill=(255,225,168),anchor='mm')
    panel(d,[822,22,1252,100]); d.text((842,46),msg,font=font(19,True),fill=(255,255,255),anchor='lm')
    d.text((842,73),sub,font=font(15),fill=(191,234,242),anchor='lm')
    panel(d,[28,622,588,698])
    for t,(name,col) in enumerate([('AURORA',TEAL),('EMBER',CORAL)]):
        y=646+t*28; d.text((48,y),name,font=font(14,True),fill=(159,245,230) if t==0 else (255,194,163),anchor='lm')
        for i in range(6):
            x=145+i*30; d.ellipse([x-10,y-10,x+10,y+10],fill=col if i<left[t] else (255,255,255,36),outline=(223,252,255,140))
    d.text((455,660),'Hold mouse / S to sweep',font=font(14),fill=(201,242,247),anchor='mm')
    panel(d,[608,622,858,698]); d.text((628,642),'WEIGHT',font=font(13,True),fill=(169,232,223),anchor='lm')
    d.rounded_rectangle([628,649,818,663],7,fill=(23,63,99)); d.rounded_rectangle([628,649,628+190*power,663],7,fill=(25,200,185))
    d.text((628,686),'CURL ↷ in-turn',font=font(14,True),fill=(255,255,255),anchor='lm')
    panel(d,[878,622,1252,698]); d.text((898,640),'HOUSE ZOOM',font=font(12,True),fill=(169,232,223),anchor='lm')
    for r,col in [(34,(36,119,184)),(24,(255,255,255)),(16,(233,79,79)),(7,(255,255,255))]:
        d.ellipse([1045-r,660-r,1045+r,660+r],fill=col)
    d.text((1120,660),'Shot: AURORA',font=font(16,True),fill=(255,255,255),anchor='lm')

def brush(d,x,y,team=0):
    d.line([(x,y),(x-42,y-38)],fill=(122,75,33),width=7)
    d.rounded_rectangle([x-20,y-12,x+22,y+12],8,fill=TEAL if team==0 else CORAL)
    for i in range(-14,20,6): d.line([(x+i,y+10),(x+i,y+22)],fill=(255,255,255),width=3)
    d.text((x,y-52),'SWEEP!',font=font(17,True),fill=(7,94,99),anchor='mm')

def overlay(d,title,lines,cta):
    d.rectangle([0,0,W,H],fill=(3,12,28,150)); panel(d,[330,150,950,570],fill=(5,25,48,238))
    d.text((640,205),'*  *  *',font=font(20),fill=(127,242,210),anchor='mm')
    d.text((640,258),title,font=font(50,True),fill=(255,255,255),anchor='mm')
    for i,l in enumerate(lines):
        d.text((640,322+i*34),l,font=font(20),fill=(255,225,168) if i==0 else (201,242,247),anchor='mm')
    d.rounded_rectangle([470,484,810,540],28,fill=TEAL)
    d.text((640,512),cta,font=font(21,True),fill=(255,255,255),anchor='mm')

STONES_MID=[(1002,318,0,.4),(1048,392,1,1.1),(952,410,0,2.0),(884,300,1,.2),(760,438,0,1.5),(650,286,1,2.6)]
def scene_title():
    rng=random.Random(11); img=background(rng); d=sheet(img,rng)
    for x,y,t,a in STONES_MID[:4]: stone(d,x,y,t,17,a)
    hud(d,1,(0,0),'EMBER','Welcome to the midnight sheet','Click to begin the bonspiel')
    overlay(d,'AURORA HOUSE',['A midnight bonspiel under northern lights','You are Aurora teal · Ember holds first hammer','4 ends · 6 stones each · sweep to carry the draw'],'▶  CLICK OR PRESS SPACE')
    return img

def scene_mid():
    rng=random.Random(23); img=background(rng)
    trail=[(240+i*11,360+math.sin(i*.16)*26-i*.55) for i in range(46)]
    d=sheet(img,rng,trail=trail)
    for x,y,t,a in STONES_MID: stone(d,x,y,t,17,a)
    stone(d,742,332,0,18,.9); brush(d,792,318,0)
    # aim dots ahead
    for i in range(14):
        x=770+i*16; y=330-math.sin(i*.35)*10-i*1.2; d.ellipse([x-3,y-3,x+3,y+3],fill=(8,130,130,200))
    hud(d,3,(4,3),'AURORA','Shot stone: AURORA · 24 from button','Sweeping — polish the ice, carry it farther',left=(2,2),power=.66)
    panel(d,[1178,150,1262,450],fill=(6,24,43,150)); d.text((1220,172),'LOG',font=font(13,True),fill=(169,232,223),anchor='mm')
    for i,l in enumerate(['EMBER','firm hit','AURORA','draw','EMBER','guard']): d.text((1220,205+i*36),l,font=font(10),fill=(223,252,255),anchor='mm')
    return img

def scene_house():
    rng=random.Random(37); img=background(rng); d=sheet(img,rng)
    # enlarged house inset feel: draw big rings centred right, stones large
    cx,cy,R=880,368,205
    d.rounded_rectangle([600,128,1240,600],24,fill=(234,248,252,235),outline=(159,245,230),width=3)
    for r,col in [(R,(36,119,184)),(R*.72,(247,253,255)),(R*.46,(233,79,79)),(R*.20,(247,253,255))]:
        d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=col,outline=(20,70,110,90),width=2)
    d.ellipse([cx-9,cy-9,cx+9,cy+9],fill=(23,63,99))
    for x,y,t,a in [(852,338,0,.5),(918,404,0,1.8),(968,300,1,2.4),(790,430,1,.9),(1010,452,0,1.2)]:
        stone(d,x,y,t,27,a)
    d.line([(cx,cy),(852,338)],fill=(255,225,120),width=3)
    panel(d,[64,180,520,540],fill=(5,25,48,232))
    d.text((292,228),'END 3 SCORED',font=font(34,True),fill=(255,255,255),anchor='mm')
    d.text((292,282),'AURORA +2',font=font(42,True),fill=(127,242,210),anchor='mm')
    for i,l in enumerate(['Two teal stones inside','the nearest Ember stone.','Hammer passes to Ember','for the final end.']):
        d.text((292,348+i*36),l,font=font(20),fill=(201,242,247),anchor='mm')
    hud(d,3,(6,3),'EMBER','AURORA scores 2','Aurora 6 — 3 Ember',left=(0,0),power=.58)
    return img

def scene_win():
    rng=random.Random(51); img=background(rng); d=sheet(img,rng)
    for x,y,t,a in STONES_MID: stone(d,x,y,t,17,a)
    hud(d,4,(7,5),'EMBER','AURORA WINS','Final score confirmed',left=(0,0),power=.5)
    overlay(d,'AURORA WINS',['Final score  Aurora 7 — 5 Ember','Ends: 2–0 · 0–3 · 2–0 · 3–2','The aurora keeps your name tonight.'],'↻  PLAY AGAIN (R)')
    return img

def main():
    os.makedirs(OUT,exist_ok=True)
    scenes=[('1-title.jpg',scene_title()),('2-sweeping.jpg',scene_mid()),('3-house-scoring.jpg',scene_house()),('4-victory.jpg',scene_win())]
    for name,img in scenes:
        path=os.path.join(OUT,name); img.save(path,'JPEG',quality=84,optimize=True)
        print(name,img.size,os.path.getsize(path))

if __name__=='__main__': main()
