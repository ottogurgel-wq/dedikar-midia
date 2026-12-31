"""Ícones do app Dedikar Food (painel = chapéu, garçom = bandeja). Mesmo desenho de 25/12/2026 + versão transparente."""
from PIL import Image, ImageDraw, ImageFilter
logo=Image.open('/home/claude/dedikar-midia/marca/dedikar_logo_512.png').convert('RGBA')
S=2048
NAVY=(10,57,121,255); CY=(56,217,236,255); BG=(11,11,16,255); W=(255,255,255,255); SH=(214,226,240,255); LC=(139,234,245,255)
def rr(d,box,r,**k): d.rounded_rectangle(box,radius=r,**k)
def base(transp,tile=1180,cy=1180):
    im=Image.new('RGBA',(S,S),(0,0,0,0) if transp else BG); x0=(S-tile)//2; y0=cy-tile//2
    if not transp:
        g=Image.new('RGBA',(S,S),(0,0,0,0)); ImageDraw.Draw(g).ellipse((S/2-820,cy-820,S/2+820,cy+820),fill=(56,217,236,70)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(160)))
        sh=Image.new('RGBA',(S,S),(0,0,0,0)); rr(ImageDraw.Draw(sh),(x0,y0+30,x0+tile,y0+tile+30),int(tile*.23),fill=(0,0,0,150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(40)))
    m=Image.new('L',(tile,tile),0); rr(ImageDraw.Draw(m),(0,0,tile,tile),int(tile*.23),fill=255)
    t=Image.new('RGBA',(tile,tile),W); t.alpha_composite(logo.resize((tile,tile),Image.LANCZOS)); im.paste(t,(x0,y0),m)
    return im,(x0,y0,tile)
def chapeu():
    L=Image.new('RGBA',(1200,900),(0,0,0,0)); d=ImageDraw.Draw(L); o=26; G=[(330,360,215),(870,360,215),(600,290,265)]
    for cx,cy,r in G: d.ellipse((cx-r-o,cy-r-o,cx+r+o,cy+r+o),fill=NAVY)
    d.rectangle((255-o,360,945+o,640),fill=NAVY)
    for cx,cy,r in G: d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=W)
    d.rectangle((255,360,945,640),fill=W)
    d.arc((395,250,560,520),100,200,fill=SH,width=22); d.arc((640,250,805,520),-20,80,fill=SH,width=22)
    for x in (470,600,730): d.line((x,520,x,640),fill=SH,width=18)
    rr(d,(215-o,620-o,985+o,790+o),60,fill=NAVY); rr(d,(215,620,985,790),44,fill=CY); rr(d,(250,650,950,690),20,fill=LC)
    return L
def cloche():
    L=Image.new('RGBA',(1200,900),(0,0,0,0)); d=ImageDraw.Draw(L); o=26
    rr(d,(90-o,650-o,1110+o,740+o),60,fill=NAVY); rr(d,(90,650,1110,740),45,fill=CY); rr(d,(130,672,1070,700),14,fill=LC)
    d.pieslice((190-o,170-o,1010+o,1130+o),180,360,fill=NAVY); d.rectangle((190-o,640,1010+o,660),fill=NAVY); d.pieslice((190,170,1010,1130),180,360,fill=W)
    d.arc((270,250,930,1050),200,262,fill=SH,width=30); d.ellipse((540-o,70-o,660+o,190+o),fill=NAVY); d.ellipse((540,70,660,190),fill=CY)
    return L
def monta(top,ang,nome,scale=1.0,dy=0):
    for transp in (False,True):
        im,(x0,y0,tile)=base(transp); t=top.rotate(ang,resample=Image.BICUBIC,expand=True)
        w=int(tile*.74*scale); t=t.resize((w,int(t.height*w/t.width)),Image.LANCZOS); px=(S-w)//2+(60 if ang else 0); py=y0-int(t.height*.66)+dy
        if not transp:
            sh=Image.new('RGBA',(S,S),(0,0,0,0)); s=Image.new('RGBA',t.size,(0,0,0,255)); s.putalpha(t.split()[3].point(lambda v:int(v*.45))); sh.paste(s,(px,py+26),s); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
        im.alpha_composite(t,(px,py)); big=im.resize((1024,1024),Image.LANCZOS)
        if transp: big.save(f'{nome}-transparente-1024.png')
        else:
            for n in (1024,512,192,180): big.resize((n,n),Image.LANCZOS).convert('RGB').save(f'{nome}-{n}.png')
monta(chapeu(),-9,'dedikar-food-painel'); monta(cloche(),0,'dedikar-food-garcom',scale=.92,dy=40)
