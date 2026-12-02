from PIL import Image, ImageDraw, ImageFont
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
R='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def plate(path,w,h,txts,bg=(14,14,16),fg=(240,240,240)):
    im=Image.new('RGB',(w,h),bg); d=ImageDraw.Draw(im)
    d.rectangle([3,3,w-4,h-4],outline=(90,90,95),width=3)
    for (t,x,y,sz,bold,anchor,col) in txts:
        f=ImageFont.truetype(B if bold else R,sz)
        d.text((x,y),t,font=f,fill=col or fg,anchor=anchor)
    im.save(path)
names=['ŞERİT']*10+['SPOT']*5+['DİĞER']*5
for i in range(20):
    plate(f'labels/g{i+1}.png',372,120,[(str(i+1),20,60,78,True,'lm',None),(names[i],352,60,40,False,'rm',(200,200,205))])
plate('labels/top.png',1600,150,[('SCA-LIGHT  AYDINLATMA KUMANDA PANOSU',800,62,58,True,'mm',None),('EL  ·  0  ·  OTO        her grup için ayrı seçici',800,120,38,False,'mm',(190,190,195))])
plate('labels/legend.png',1600,150,[('▲  EL = panodan AÇ',30,75,46,True,'lm',(255,170,60)),('●  0 = KAPALI',570,75,46,True,'lm',(235,235,235)),('▼  OTO = SCA-LIGHT',1010,75,46,True,'lm',(110,200,255))])
print('ok')
