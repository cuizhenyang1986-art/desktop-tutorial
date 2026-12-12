from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"
def f(s): return ImageFont.truetype(F,s)
W=1080
img=Image.new("RGB",(W,2600),"#FFFFFF"); d=ImageDraw.Draw(img)
RED="#C8102E"; GOLD="#F2B33D"; DK="#222222"; TEAL="#0E9F8A"; GRAY="#E9ECF2"; YEL="#FFF6D6"
def ctext(y,s,font,fill=DK,x0=0,x1=W):
    w=d.textlength(s,font=font); d.text((x0+(x1-x0-w)/2,y),s,font=font,fill=fill)
# header
d.rectangle([0,0,W,210],fill=RED)
ctext(28,"你的店名 物流价格表",f(58),"#FFFFFF")
ctext(108,"Your Shop Name · Harga Penghantaran",f(30),"#FFE3A1")
ctext(152,"🚚 专属物流通道 · 不用久等 · Laluan logistik khas, tak perlu tunggu lama".replace("🚚 ",""),f(26),"#FFFFFF")
y=230
d.rounded_rectangle([30,y,W-30,y+120],18,fill=YEL,outline=GOLD,width=3)
ctext(y+14,"✔ 专属物流通道：大家一起拼单发货，统一清关派送".replace("✔ ",""),f(30),RED)
ctext(y+62,"本地公司担保 · 本地提货 · 价格以老板报价为准",f(26),DK)
y+=140
ctext(y,"空运按重量收费，单位：人民币/公斤，不足1公斤按1公斤算",f(28)); y+=50
def table(y,title,note,cols,rows,days):
    d.rectangle([30,y,W-30,y+60],fill=YEL); ctext(y+12,title,f(32),DK); y+=60
    xs=[30,260,470]; rest=(W-30-470)/(len(cols)); 
    for i in range(len(cols)): xs.append(470+rest*(i+1))
    xs[-1]=W-30
    heads=["类别","时效(工作日)"]+cols
    d.rectangle([30,y,W-30,y+50],fill=GRAY)
    for i,h in enumerate(heads): ctext(y+10,h,f(26),DK,xs[i],xs[i+1])
    y+=50; top=y
    for r in rows:
        d.line([30,y,W-30,y],fill="#BBBBBB")
        ctext(y+14,r[0],f(28),DK,xs[0],xs[1])
        for i,v in enumerate(r[1:]): ctext(y+12,str(v),f(34),RED,xs[2+i],xs[3+i])
        y+=62
    ctext(top+(y-top)/2-18,days,f(34),RED,xs[1],xs[2])
    for x in xs: d.line([x,top-50,x,y],fill="#BBBBBB")
    d.rectangle([30,y,W-30,y+46],fill=TEAL); ctext(y+9,note,f(24),"#FFFFFF"); y+=46
    return y+24
N="包清关，包派送，不包税（单件限长120cm，超长另收费）"
y=table(y,"东马空运（你的城市）半抛计算 · 特殊货物+5/kg",N,["<10KG",">10KG"],[["东马普货",95,95],["东马敏感货",105,105]],"10天")
y=table(y,"西马空运 ABX 半抛计算 · 特殊货物+5/kg",N,["<10KG",">10KG"],[["ABX普货",80,79],["ABX敏感",85,84]],"7天")
y=table(y,"西马空运 GDEX 半抛计算 · 特殊货物+5/kg",N,["<10KG",">10KG"],[["GDEX普货",83,82],["GDEX敏感",88,87]],"7天")
y=table(y,"新加坡空运 半抛计算 · 特殊货物+5/kg","包清关，包派送，不包税（单件限长120cm，超长另收费）",["1-2kg","3-10kg",">10KG"],[["新加坡普货",95,88,85],["新加坡敏感货",115,98,95]],"7天")
ctext(y,"海运按体积收费，单位：人民币/立方，不足0.1立方按0.1立方算",f(26)); y+=46
d.rectangle([30,y,W-30,y+60],fill=YEL); ctext(y+12,"海运 · 特殊货物+150/m³",f(32)); y+=60
xs=[30,300,640,W-30]
d.rectangle([30,y,W-30,y+50],fill=GRAY)
for i,h in enumerate(["地区","首重","续重每0.1立方"]): ctext(y+10,h,f(26),DK,xs[i],xs[i+1])
y+=50; top=y
for r in [["东马（你的城市）","850/0.3立方","130"],["西马","330/0.3立方","130"],["新加坡","850/1立方","130"]]:
    d.line([30,y,W-30,y],fill="#BBBBBB")
    for i,v in enumerate(r): ctext(y+12,v,f(32),RED,xs[i],xs[i+1])
    y+=60
for x in xs: d.line([x,top-50,x,y],fill="#BBBBBB")
d.rectangle([30,y,W-30,y+80],fill=TEAL)
ctext(y+8,"包清关、包税、包SST，50kg按0.1立方计",f(24),"#FFFFFF")
ctext(y+42,"单件限重100kg、限长200cm，超重超长另收费",f(24),"#FFFFFF"); y+=100
ctext(y,"寄件须知：丢件按运费3倍赔偿（最高RMB600），破损不赔；海关原因产生的费用由收件人承担",f(22),"#555555"); y+=50
d.rectangle([0,y,W,y+150],fill=RED)
ctext(y+18,"📲 WhatsApp 你的WhatsApp号码".replace("📲 ",""),f(44),"#FFFFFF")
ctext(y+80,"自提：你的提货地址",f(26),"#FFE3A1")
y+=150
img=img.crop((0,0,W,y)); img.save("/mnt/project-files/ads/shipping/shipping-price.png"); print(img.size)
