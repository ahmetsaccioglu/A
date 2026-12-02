from PIL import Image, ImageDraw, ImageFont
S=1.2
im=Image.open('final/panel_closeup.png').convert('RGB'); d=ImageDraw.Draw(im,'RGBA')
B=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',int(21*S)); R=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',int(17*S))
def P(x,y): return (int(x*S),int(y*S))
def callout(txt,sub,tx,ty,ax,ay,w=330):
    x,y=P(tx,ty); ax,ay=P(ax,ay)
    h=int(64*S) if sub else int(40*S)
    d.line([ (x+int(w*S/2),y+(h if ty<ay/S else 0)), (ax,ay)],fill=(255,255,255,255),width=3)
    d.ellipse([ax-8,ay-8,ax+8,ay+8],outline=(255,255,255,255),width=3,fill=(0,0,0,120))
    d.rounded_rectangle([x,y,x+int(w*S),y+h],8,fill=(15,15,18,225),outline=(255,255,255,255),width=2)
    d.text((x+10,y+6),txt,font=B,fill=(255,255,255,255))
    if sub: d.text((x+10,y+6+int(28*S)),sub,font=R,fill=(200,200,205,255))
callout('Kapaktaki EL-0-OTO anahtarı','arka görünüş, 3 uç (şematik)',40,175,510,575,w=360)
callout('Kontaktör','mevcut, gücü taşır',1010,170,1275,495,w=250)
callout('LED sürücü','mevcut, kontaktörden beslenir',1330,170,1570,470,w=330)
callout('Wi-Fi röle kartı','AT-BA121, 4 kanal (şematik)',1410,1085,1490,880,w=330)
callout('Kumanda koruması','küçük otomat/sigorta',850,1085,1025,880,w=260)
callout('Kart güç kaynağı','gerilim doğrulanacak',1130,1085,1130,900,w=260)
# legend
lx,ly=P(30,965); items=[((120,70,40),'Kahverengi: kumanda fazı (L) → kart röle COM'),((235,120,25),'Turuncu: EL yolu (L → anahtar), kartsız'),((150,90,230),'Mor: OTO yolu (kart röle NO → anahtar)'),((230,230,230),'Beyaz: anahtar ortak ucu → kontaktör bobini'),((30,60,220),'Mavi: nötr → bobin'),((20,20,20),'Kalın siyah/kahve: aydınlatma güç hattı'),((220,40,40),'Kırmızı/siyah ince: kart besleme (V doğrulanacak)')]
w=int(790*S); h=int(len(items)*30*S+50*S)
d.rounded_rectangle([lx,ly,lx+w,ly+h],10,fill=(15,15,18,225),outline=(255,255,255,255),width=2)
d.text((lx+14,ly+8),'KABLO YOLLARI (renkler şematik)',font=B,fill=(255,255,255,255))
for i,(c,t) in enumerate(items):
    y=ly+int(48*S)+int(i*30*S)
    d.rounded_rectangle([lx+14,y+4,lx+14+int(50*S),y+4+int(12*S)],6,fill=c+(255,),outline=(255,255,255,255),width=1)
    d.text((lx+14+int(64*S),y-2),t,font=R,fill=(235,235,235,255))
# disclaimer
t='3B referans modeli – gerçek ürün fotoğrafı değil. Kontaktör, sürücü, kart ölçüleri ve uç sıraları şematiktir; klemens numarası yazılmamıştır.\nBağlantı, sahadaki cihaz etiketine ve üretici veri sayfasına göre yapılır.'
x,y=P(40,40)
d.rounded_rectangle([x,y,x+int(1380*S),y+int(70*S)],8,fill=(15,15,18,225),outline=(255,200,60,255),width=2)
d.multiline_text((x+12,y+8),t,font=R,fill=(255,225,140,255),spacing=4)
im.save('final/panel_closeup_etiketli.png')
