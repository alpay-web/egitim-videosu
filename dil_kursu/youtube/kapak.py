import json,re,sys
from PIL import Image,ImageDraw,ImageFont
A='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
IB='/usr/share/fonts/opentype/inter/Inter-Black.otf'
o=json.load(open('/tmp/ytxt/meta.json',encoding='utf-8'))
NAVY=(12,27,61); YEL=(255,206,0); RED=(226,35,26); WH=(255,255,255)
def fit(d,txt,font,size,maxw):
    while size>20:
        f=ImageFont.truetype(font,size)
        if d.textlength(txt,font=f)<=maxw: return f
        size-=4
    return ImageFont.truetype(font,size)
for k,v in o.items():
    m=re.match(r'İngilizce Öğren #(\d+): (.*) \((A\d(?:–A\d)?)\) \|',v['baslik'])
    konu,lv=m.group(2),m.group(3)
    im=Image.new('RGB',(1280,720),NAVY); d=ImageDraw.Draw(im)
    # diagonal accent
    d.polygon([(0,0),(470,0),(380,720),(0,720)],fill=YEL)
    num=f'#{k}'
    f=fit(d,num,A,400,400); w=d.textlength(num,font=f)
    d.text((215-w/2,300),num,font=f,fill=NAVY,anchor='lm')
    d.text((40,40),'BÖLÜM',font=ImageFont.truetype(A,64),fill=NAVY)
    x0=470
    d.text((x0,40),'İNGİLİZCE',font=fit(d,'İNGİLİZCE',A,190,770),fill=WH)
    d.text((x0,265),'DİNLE & TEKRAR ET',font=fit(d,'DİNLE & TEKRAR ET',A,110,770),fill=YEL)
    # topic band
    t=konu.split(', ')[0].replace('i','İ').replace('ı','I').upper()
    ft=fit(d,t,IB,64,700)
    d.rounded_rectangle((x0-10,430,1250,530),radius=14,fill=RED)
    d.text((x0+12,480),t,font=ft,fill=WH,anchor='lm')
    # badges
    fb=ImageFont.truetype(IB,46)
    d.rounded_rectangle((x0-10,575,x0+230,665),radius=45,fill=WH); d.text((x0+110,620),'3 SAAT',font=fb,fill=NAVY,anchor='mm')
    d.rounded_rectangle((x0+255,575,x0+255+190,665),radius=45,fill=YEL); d.text((x0+350,620),lv,font=fb,fill=NAVY,anchor='mm')
    d.text((1250,620),'Oxford 3000/5000',font=ImageFont.truetype(IB,30),fill=(190,200,225),anchor='rm')
    im.save(f'Kapak_{int(k):02d}.jpg',quality=92)
print('ok')
