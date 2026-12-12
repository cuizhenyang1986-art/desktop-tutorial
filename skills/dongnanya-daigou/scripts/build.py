# Builds two HyperFrames (OpenMotion engine) compositions: popcorn pen + new year
import os, shutil, json
BASE='/tmp/hf'
ADS='/mnt/project-files/ads'
CSS='''
@font-face{font-family:"WenQuanYi Zen Hei";src:local("WenQuanYi Zen Hei")}
@font-face{font-family:"Noto Color Emoji";src:local("Noto Color Emoji")}
:root{--red:#c8102e;--deep:#7a0019;--gold:#ffd34d;--ink:#fff}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:var(--deep);font-family:"WenQuanYi Zen Hei","Noto Color Emoji",sans-serif}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:radial-gradient(circle at 50% 30%,#e0263f 0%,#a3001f 55%,#5c0013 100%)}
.scene{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:var(--ink);padding:80px}
.brand{position:absolute;top:60px;left:0;right:0;text-align:center;color:var(--gold);font-size:40px;letter-spacing:2px;z-index:50}
.brand small{display:block;color:#fff;font-size:28px;opacity:.85;margin-top:6px}
.big{font-size:150px;font-weight:700;line-height:1.1;color:var(--gold);text-shadow:0 8px 0 #5c0013}
.mid{font-size:72px;line-height:1.25;font-weight:700}
.sm{font-size:46px;line-height:1.4;opacity:.95}
.ms{font-size:40px;color:#ffe9a8;line-height:1.35;margin-top:14px}
.card{background:#fff;color:var(--deep);border-radius:36px;padding:36px 50px;margin:18px 0;width:860px;display:flex;justify-content:space-between;align-items:center;box-shadow:0 14px 0 #5c0013}
.card b{font-size:64px;color:var(--red)}
.card span{font-size:50px}
.pt{display:flex;align-items:center;width:900px;background:rgba(255,255,255,.12);border:3px solid var(--gold);border-radius:30px;padding:26px 34px;margin:16px 0;text-align:left}
.pt i{font-style:normal;font-size:70px;margin-right:26px}
.pt div{font-size:50px;font-weight:700}
.pt div small{display:block;font-size:34px;font-weight:400;color:#ffe9a8;margin-top:6px}
.imgbox{width:940px;border-radius:30px;overflow:hidden;border:8px solid var(--gold);box-shadow:0 20px 50px rgba(0,0,0,.4)}
.imgbox img{width:100%;display:block}
.ship{width:900px;height:1080px;border-radius:30px;overflow:hidden;border:8px solid var(--gold);position:relative;background:#fff}
.ship img{width:100%;position:absolute;top:0;left:0}
.tag{background:var(--gold);color:var(--deep);font-size:52px;font-weight:700;border-radius:60px;padding:16px 44px;margin:14px 0}
.cta{font-size:56px;font-weight:700;color:var(--gold);margin-top:18px}
.addr{font-size:36px;opacity:.9;margin-top:8px}
.lantern{position:absolute;top:-20px;width:150px;height:190px;border-radius:50%/45%;background:radial-gradient(circle at 40% 35%,#ff5a5a,#c8102e 60%,#8a0016);border-top:18px solid var(--gold);border-bottom:18px solid var(--gold);transform-origin:50% -200px}
.lantern:after{content:"";position:absolute;left:68px;bottom:-70px;width:14px;height:60px;background:var(--gold)}
'''
def scene(id,start,dur,html,extra=''):
    return f'<div id="{id}" class="scene clip" data-start="{start}" data-duration="{dur}" {extra}>{html}</div>'
def doc(scenes,js,total):
    return f'''<!doctype html><html lang="zh" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="./gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
<div class="brand clip" data-start="0" data-duration="{total}">你的店名<small>Your Shop Name</small></div>
{''.join(scenes)}
</div><script>
const tl=gsap.timeline({{paused:true}});
const pop=(s,t,d=0.5)=>tl.fromTo(s,{{opacity:0,scale:.6,y:60}},{{opacity:1,scale:1,y:0,duration:d,ease:"back.out(1.8)",stagger:.18}},t);
const up=(s,t)=>tl.fromTo(s,{{opacity:0,y:80}},{{opacity:1,y:0,duration:.45,ease:"power3.out",stagger:.22}},t);
{js}
window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''

POINTS='''
<div class="mid" id="{p}h">为什么找我们？<div class="ms">Kenapa pilih kami?</div></div>
<div class="pt {p}p"><i>🏢</i><div>本地公司担保<small>Syarikat tempatan Tawau, dijamin</small></div></div>
<div class="pt {p}p"><i>📦</i><div>大家一起拼单发货<small>Kongsi penghantaran, jimat kos</small></div></div>
<div class="pt {p}p"><i>🚚</i><div>专属物流通道 不用久等<small>Laluan logistik khas, tak perlu tunggu lama</small></div></div>
<div class="pt {p}p"><i>📍</i><div>本地提货<small>Ambil sendiri di Tawau</small></div></div>'''
SHIP='''
<div class="tag" id="{p}t1">专属物流通道 · 本地取货</div>
<div class="ms" id="{p}t2" style="margin-top:0">Laluan logistik khas · Ambil di Tawau</div>
<div class="ship" id="{p}sh" style="margin-top:24px"><img id="{p}si" src="./shipping-price.png"></div>
<div class="cta" id="{p}c">WhatsApp 你的WhatsApp号码</div>
<div class="addr" id="{p}a">自提 你的提货地址</div>'''
# shipping img: 900 wide -> 2272*900/1080=1893 tall ; box 1080 -> scroll 813
def ship_js(p,t,d):
    return f'pop("#{p}t1",{t});up("#{p}t2",{t+.3});up("#{p}sh",{t+.5});tl.to("#{p}si",{{y:-120,duration:{d-2},ease:"none"}},{t+1.2});pop("#{p}c",{t+1.2});up("#{p}a",{t+1.5});'

def build(name,scenes,js,total,imgs):
    d=f'{BASE}/{name}'
    os.makedirs(d,exist_ok=True)
    shutil.copy(f'{BASE}/pen/gsap.min.js',d)
    for src,dst in imgs: shutil.copy(src,f'{d}/{dst}')
    shutil.copy(f'{ADS}/shipping/shipping-price.png',d)
    for f in ('hyperframes.json','meta.json','package.json'):
        shutil.copy(f'{BASE}/pen/{f}',d)
    open(f'{d}/index.html','w').write(doc(scenes,js,total))

# ---------- Popcorn pen ----------
T=24
sc=[
 scene('a1',0,3.2,'<div style="font-size:200px" id="e1">🍿✏️</div><div class="big" id="t1">爆米花笔</div><div class="mid" id="t1b">POPCORN PEN</div><div class="sm" id="t1c" style="margin-top:20px">画一画 · 吹一吹 · 变立体！</div>'),
 scene('a2',3.2,5,'''<svg width="900" height="620" viewBox="0 0 900 620"><rect x="0" y="0" width="900" height="620" rx="40" fill="#fff"/>
<path id="ln" d="M120 420 C 200 150, 330 150, 380 380 S 560 600, 620 300 S 760 140, 800 330" fill="none" stroke="#ff7ab6" stroke-width="16" stroke-linecap="round" stroke-dasharray="1400" stroke-dashoffset="1400"/>
<path id="ln2" d="M140 520 L 760 520" fill="none" stroke="#5ec8ff" stroke-width="14" stroke-linecap="round" stroke-dasharray="700" stroke-dashoffset="700"/></svg>
<div style="font-size:130px;margin-top:20px" id="dry">💨</div><div class="mid" id="t2">① 先画  ② 热风吹几秒</div><div class="ms" id="t2b">Lukis · Tiup angin panas · Jadi 3D!</div>'''),
 scene('a3',8.2,3.6,'<div class="imgbox" id="cv"><img src="./cover.png"></div><div class="sm" id="t3" style="margin-top:30px">小朋友手工 · 贺卡 · 手帐<br>Kraf kanak-kanak · Kad ucapan</div>'),
 scene('a4',11.8,3.8,'<div class="mid" id="t4">超值价格 Harga</div><div class="card c4"><span>单支 1 batang</span><b>RM2.5</b></div><div class="card c4"><span>3支 3 batang</span><b>RM6</b></div><div class="card c4"><span>整盒 1 kotak</span><b>RM18</b></div><div class="tag" id="t4b">接受预订 · Terima tempahan</div>'),
 scene('a5',15.6,3.8,POINTS.format(p='p')),
 scene('a6',19.4,4.6,SHIP.format(p='s')),
]
js='''pop("#e1",0.1);pop("#t1",0.35);up("#t1b",.7);up("#t1c",1.0);tl.to("#e1",{rotation:12,yoyo:true,repeat:5,duration:.3},1.2);
up("#t2",3.4);up("#t2b",3.7);tl.to("#ln",{strokeDashoffset:0,duration:1.6,ease:"power1.inOut"},3.5);tl.to("#ln2",{strokeDashoffset:0,duration:.8},4.6);
pop("#dry",5.4);tl.to("#dry",{x:-200,duration:1.2,yoyo:true,repeat:1,ease:"sine.inOut"},5.6);
tl.to("#ln",{attr:{"stroke-width":46},stroke:"#ff4fa0",duration:1.1,ease:"back.out(3)"},5.9);tl.to("#ln2",{attr:{"stroke-width":40},duration:1.1,ease:"back.out(3)"},6.2);
tl.fromTo("#cv",{scale:1.15,opacity:0},{scale:1,opacity:1,duration:.8,ease:"power2.out"},8.2);up("#t3",8.8);
up("#t4",11.9);pop(".c4",12.2);pop("#t4b",13.2);
up("#ph",15.7);tl.fromTo(".pp",{opacity:0,x:-200},{opacity:1,x:0,duration:.4,stagger:.3,ease:"power3.out"},16.0);
'''+ship_js('s',19.4,4.6)
build('popcorn',sc,js,T,[(f'{ADS}/popcorn-pen/cover.png','cover.png')])

# ---------- New Year ----------
T=24
lan=''.join(f'<div class="lantern ln" style="left:{x}px"></div>' for x in (40,890))
items=[('🏮','灯笼','Tanglung'),('🧧','红包','Angpau'),('📜','春联','Kuplet'),('🧧','福字窗花','Hiasan tingkap'),('🎐','新年挂饰','Hiasan gantung'),('🪢','中国结','Simpulan Cina')]
grid='<div style="display:grid;grid-template-columns:1fr 1fr;gap:26px;width:920px">'+''.join(f'<div class="pt it" style="width:auto;margin:0;flex-direction:column;text-align:center"><i style="margin:0 0 8px">{e}</i><div>{z}<small>{m}</small></div></div>' for e,z,m in items)+'</div>'
sc=[
 scene('b1',0,3.4,lan+'<div class="mid" id="n0" style="color:#ffe9a8">2027 新年</div><div class="big" id="n1">预购团<br>开团啦！</div><div class="ms" id="n2">Tempahan Awal Tahun Baru Cina</div>'),
 scene('b2',3.4,4.6,'<div class="mid" id="n3" style="margin-bottom:30px">年货一次买齐<div class="ms">Barang Tahun Baru lengkap</div></div>'+grid),
 scene('b3',8,3.6,'<div class="imgbox" id="ny"><img src="./ny.png"></div>'),
 scene('b4',11.6,3.6,'<div style="font-size:180px" id="n5">⏰</div><div class="mid" id="n6">截单日期</div><div class="big" id="n7" style="font-size:120px">2027-01-05</div><div class="ms" id="n8">Tutup tempahan 5 Jan 2027<br>早订早安排 · Tempah awal!</div>'),
 scene('b5',15.2,3.8,POINTS.format(p='q')),
 scene('b6',19,5,SHIP.format(p='r')),
]
js='''tl.fromTo(".ln",{rotation:-8},{rotation:8,duration:.8,yoyo:true,repeat:3,ease:"sine.inOut"},0);up("#n0",.2);pop("#n1",.5);up("#n2",1.1);
up("#n3",3.5);tl.fromTo(".it",{opacity:0,scale:.5},{opacity:1,scale:1,duration:.4,stagger:.25,ease:"back.out(2)"},3.9);
tl.fromTo("#ny",{scale:1.2,opacity:0},{scale:1,opacity:1,duration:.8},8);tl.to("#ny",{scale:1.06,duration:2.6,ease:"none"},8.8);
pop("#n5",11.7);up("#n6",12);pop("#n7",12.3);up("#n8",12.8);tl.to("#n5",{rotation:15,yoyo:true,repeat:5,duration:.15},12.6);
up("#qh",15.3);tl.fromTo(".qp",{opacity:0,x:-200},{opacity:1,x:0,duration:.4,stagger:.3,ease:"power3.out"},15.6);
'''+ship_js('r',19,5)
build('newyear',sc,js,T,[(f'{ADS}/new-year/new-year-ad.png','ny.png')])
