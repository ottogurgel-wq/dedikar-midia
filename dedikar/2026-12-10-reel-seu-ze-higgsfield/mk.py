from PIL import Image, ImageDraw, ImageFont, ImageFilter
import subprocess, numpy as np
W,H=1080,1920
FB='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
FS='/usr/share/fonts/truetype/google-fonts/Poppins-SemiBold.ttf'
FM='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
import os
if not os.path.exists(FS): FS=FB
def grad_text(d,img,xy,txt,font):
    # gradient cyan->blue->violet text
    bbox=d.textbbox(xy,txt,font=font); w=bbox[2]-bbox[0]; h=bbox[3]-bbox[1]
    mask=Image.new('L',img.size,0); ImageDraw.Draw(mask).text(xy,txt,font=font,fill=255)
    g=np.zeros((img.size[1],img.size[0],3),np.uint8)
    xs=np.linspace(0,1,max(w,1))
    c0=np.array([34,211,238]);c1=np.array([59,130,246]);c2=np.array([167,139,250])
    for i,t in enumerate(xs):
        c=c0+(c1-c0)*t*2 if t<.5 else c1+(c2-c1)*(t-.5)*2
        g[:,bbox[0]+i]=c
    img.paste(Image.fromarray(g),(0,0),mask)
def caption(name,label,lines,grad_last=False):
    img=Image.new('RGBA',(W,H),(0,0,0,0))
    # top shade
    sh=np.zeros((H,W,4),np.uint8); a=np.clip((np.arange(H)-1050)/700,0,1)**1.2*215
    sh[...,3]=a[:,None]; img=Image.alpha_composite(img,Image.fromarray(sh))
    d=ImageDraw.Draw(img)
    logo=Image.open('/home/claude/dedikar-midia/marca/dedikar_logo_512.png').convert('RGBA').resize((64,64))
    img.paste(logo,(70,110),logo); d.text((148,122),'Dedikar IA',font=ImageFont.truetype(FS,34),fill='white',stroke_width=2,stroke_fill=(0,0,0,120))
    d.text((70,1330),label,font=ImageFont.truetype(FM,30),fill=(34,211,238))
    f=ImageFont.truetype(FB,80); y=1385
    for i,l in enumerate(lines):
        if grad_last and i==len(lines)-1: grad_text(d,img,(70,y),l,f)
        else:
            d.text((72,y+3),l,font=f,fill=(0,0,0,160)); d.text((70,y),l,font=f,fill='white')
        y+=98
    d.text((70,H-120),'Personagem fictício · @dedikar.ia',font=ImageFont.truetype(FS,28),fill=(255,255,255,190))
    img.save(name)
caption('c1.png','REATIVA · SEU ZÉ',['Esse carro é o seu','cliente antigo.'])
caption('c2.png','REATIVA · SEU ZÉ',['Parado há meses.','Ninguém lembrou dele.'])
caption('c3.png','REATIVA · SEU ZÉ',['Uma mensagem certa,','na hora certa…'])
caption('c4.png','REATIVA · SEU ZÉ',['…e ele volta','a rodar.'],grad_last=True)
# end card
bg=np.zeros((H,W,3),np.float32)+np.array([5,8,22])
yy,xx=np.mgrid[0:H,0:W]; g=np.clip(1-np.sqrt((xx-540)**2+(yy-820)**2)/900,0,1)[...,None]
bg=bg+g*np.array([25,70,140]); img=Image.fromarray(bg.astype('uint8')).convert('RGBA'); d=ImageDraw.Draw(img)
logo=Image.open('/home/claude/dedikar-midia/marca/dedikar_logo_512.png').convert('RGBA').resize((150,150))
img.paste(logo,(465,260),logo)
def ctr(y,t,f,fill='white'):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill)
ctr(470,'REATIVA AO VIVO',ImageFont.truetype(FM,40),(34,211,238))
f=ImageFont.truetype(FB,96)
t='17/12 · 19h30'; w=d.textlength(t,font=f); grad_text(d,img,(int((W-w)/2),540),t,f)
fs=ImageFont.truetype(FS,48)
for i,l in enumerate(['Veja, ao vivo, a Reativa','trazendo clientes antigos','de volta para a sua empresa.']): ctr(720+i*66,l,fs)
# button
bx0,by0,bx1,by1=170,1000,910,1120
d.rounded_rectangle((bx0,by0,bx1,by1),radius=60,fill=(34,211,238))
ctr(1032,'Inscreva-se: link na bio',ImageFont.truetype(FB,46),(5,8,22))
ctr(1160,'Online, pelo Google Meet',ImageFont.truetype(FS,36),(200,210,230))
ctr(H-120,'Personagem fictício · @dedikar.ia',ImageFont.truetype(FS,28),(170,180,200))
img.convert('RGB').save('end.png')
