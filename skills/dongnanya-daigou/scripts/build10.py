import os, shutil, importlib.util, sys
spec=importlib.util.spec_from_file_location('b','/mnt/project-files/ads/promo/build.py')
# reuse CSS/doc/build helpers without re-running builds: exec only defs
src=open('/mnt/project-files/ads/promo/build.py').read().split('# ---------- Popcorn pen')[0]
g={};exec(src,g)
scene,build=g['scene'],g['build']
EXTRA='''
.box{width:520px;height:420px;position:relative;margin:30px auto}
.box .body{position:absolute;bottom:0;left:0;width:520px;height:300px;background:#d9a35b;border:8px solid #8a5a22;border-radius:12px}
.box .lid{position:absolute;top:60px;left:-20px;width:560px;height:80px;background:#e8b56c;border:8px solid #8a5a22;border-radius:12px;transform-origin:0 100%}
.flow{display:flex;flex-direction:column;align-items:center}
.step{background:#fff;color:#7a0019;border-radius:30px;width:880px;padding:26px 36px;margin:12px 0;font-size:50px;font-weight:700;display:flex;align-items:center;gap:24px;text-align:left}
.step i{font-style:normal;font-size:70px}
.step small{display:block;font-size:32px;font-weight:400;color:#a33}
.arrow{font-size:60px;color:#ffd34d;line-height:1}
.q{background:#fff;color:#333;border-radius:40px 40px 40px 8px;padding:30px 40px;font-size:52px;margin:14px 0;max-width:880px;align-self:flex-start;text-align:left}
.a{background:#ffd34d;color:#7a0019;border-radius:40px 40px 8px 40px;padding:30px 40px;font-size:52px;font-weight:700;margin:14px 0;max-width:880px;align-self:flex-end;text-align:left}
.prod{width:640px;height:640px;display:flex;align-items:center;justify-content:center;background:#fff;border-radius:50%;border:12px solid #ffd34d;box-shadow:0 20px 60px rgba(0,0,0,.35)}
.ben{font-size:56px;font-weight:700;margin:12px 0;background:rgba(0,0,0,.18);padding:14px 36px;border-radius:24px}
.end4{display:grid;grid-template-columns:1fr 1fr;gap:22px;width:940px;margin:30px 0}
.end4 div{background:#fff;color:#7a0019;border-radius:26px;padding:26px 10px;font-size:46px;font-weight:700}
.end4 small{display:block;font-size:28px;font-weight:400;color:#a33;margin-top:6px}
'''
g['CSS']+=EXTRA
END='''<div class="tag e{p}">接受预订 · Terima tempahan</div>
<div class="end4"><div class="e{p}">📦 一起拼单发货<small>Kongsi penghantaran</small></div><div class="e{p}">🚚 专属物流通道<small>Laluan logistik khas</small></div><div class="e{p}">📍 本地提货<small>Ambil di Tawau</small></div><div class="e{p}">🏢 本地公司担保<small>Syarikat tempatan</small></div></div>
<div class="cta e{p}">WhatsApp 你的WhatsApp号码</div><div class="addr e{p}">私信报价 · PM untuk harga<br>你的提货地址</div>'''
def endjs(p,t): return f'pop(".e{p}",{t});'
PRODUCTS={
'mirror':('全身落地镜','Cermin badan penuh','拍照显高显瘦','网红同款 · 房间秒变 INS 风','<svg width="420" height="560"><rect x="110" y="20" width="200" height="500" rx="100" fill="#f3d27a"/><rect x="130" y="40" width="160" height="460" rx="80" fill="#cfe9ff"/><path d="M160 120 L240 80" stroke="#fff" stroke-width="16" stroke-linecap="round"/><rect x="150" y="515" width="20" height="40" fill="#8a5a22"/><rect x="250" y="515" width="20" height="40" fill="#8a5a22"/></svg>'),
'lamp':('LED 感应小夜灯','Lampu tidur LED sensor','人来灯亮 · 人走灯灭','免布线 · 磁吸安装 · 租房必备','<svg width="460" height="460"><rect x="60" y="180" width="340" height="90" rx="45" fill="#eee" stroke="#bbb" stroke-width="6"/><rect id="glow" x="80" y="196" width="300" height="58" rx="29" fill="#fff6c2"/><circle cx="230" cy="225" r="200" fill="#fff6c2" opacity=".0" id="halo"/></svg>'),
'hanger':('折叠多层裤架','Penyangkut seluar berlapis','一个顶五个 · 衣柜空间翻倍','Jimat ruang almari!','<svg width="460" height="520"><path d="M230 30 q30 0 30 30 q0 20 -30 30" fill="none" stroke="#555" stroke-width="12"/>'+''.join(f'<rect x="60" y="{110+i*80}" width="340" height="18" rx="9" fill="#888"/><rect x="{90+i*10}" y="{128+i*80}" width="{280-i*20}" height="50" fill="{c}"/>' for i,c in enumerate(['#3b6fd8','#e8452c','#4fc1c6','#f7c948','#7a5cff']))+'<path d="M230 90 L60 110 M230 90 L400 110" stroke="#555" stroke-width="8"/></svg>'),
'desk':('可折叠床上小桌','Meja lipat atas katil','追剧 · 办公 · 吃饭 都在床上','折起来只有 3cm · Lipat nipis','<svg width="520" height="420"><rect x="40" y="120" width="440" height="40" rx="12" fill="#c98b4a"/><rect x="200" y="70" width="140" height="50" rx="6" fill="#333"/><rect x="210" y="78" width="120" height="34" fill="#5ec8ff"/><path d="M80 160 L60 330 M440 160 L460 330 M80 160 L120 330 M440 160 L400 330" stroke="#8a5a22" stroke-width="16" stroke-linecap="round"/></svg>'),
'mop':('免手洗平板拖把','Mop leper tanpa basuh tangan','懒人清洁神器 · 一拉就干','干湿两用 · 360° 转','<svg width="460" height="560"><rect x="215" y="20" width="30" height="400" rx="15" fill="#5ec8ff"/><rect x="200" y="200" width="60" height="40" rx="10" fill="#3b6fd8"/><rect x="60" y="420" width="340" height="70" rx="20" fill="#7a5cff"/><path d="M70 490 q170 50 320 0" fill="none" stroke="#bfb3ff" stroke-width="14"/></svg>'),
}
def product_video(key,name):
    zh,ms,b1,b2,svg=PRODUCTS[key]; T=15
    sc=[scene(f'{key}1',0,3,f'<div class="mid" id="h{key}" style="color:#ffe9a8">大马网友常买的</div><div class="big" id="t{key}" style="font-size:120px">中国爆款</div><div class="sm" id="s{key}">Barang viral dari China 🔥</div>'),
        scene(f'{key}2',3,6,f'<div class="prod" id="p{key}">{svg}</div><div class="mid" id="n{key}" style="margin-top:36px;color:#ffd34d">{zh}</div><div class="ms" id="m{key}">{ms}</div><div class="ben b{key}">✅ {b1}</div><div class="ben b{key}">✅ {b2}</div>'),
        scene(f'{key}3',9,6,END.format(p=key))]
    js=f'up("#h{key}",.1);pop("#t{key}",.4);up("#s{key}",.9);tl.fromTo("#p{key}",{{scale:0,rotation:-20}},{{scale:1,rotation:0,duration:.7,ease:"back.out(1.6)"}},3.1);up("#n{key}",3.6);up("#m{key}",3.9);pop(".b{key}",4.6);tl.to("#p{key}",{{y:-20,yoyo:true,repeat:5,duration:.4,ease:"sine.inOut"}},5);'+endjs(key,9.2)
    if key=='lamp': js+='tl.fromTo("#glow",{fill:"#ddd"},{fill:"#ffe066",duration:.3,yoyo:true,repeat:3},5.2);'
    build(name,sc,js,T,[])

def style_videos():
    T=15
    # V1 你负责下单 我负责送到你的城市
    sc=[scene('v1a',0,4,'<div class="q" id="q1">在中国网店看中了…<br>但寄不到你的城市？😩</div><div class="a" id="a1">你负责下单，<br>我们负责送到你的城市！💪</div><div class="ms" id="m1">Anda order, kami hantar ke Tawau!</div>'),
        scene('v1b',4,5,'<div class="flow"><div class="step s1"><i>🛒</i><div>你下单<small>Order di Taobao / 1688 / PDD</small></div></div><div class="arrow s1">⬇</div><div class="step s1"><i>🏭</i><div>我们中国仓收货<small>Gudang kami di China terima</small></div></div><div class="arrow s1">⬇</div><div class="step s1"><i>🚚</i><div>专属物流通道 拼单发货<small>Laluan logistik khas</small></div></div><div class="arrow s1">⬇</div><div class="step s1"><i>📍</i><div>本地提货<small>Ambil sendiri di Tawau</small></div></div></div>'),
        scene('v1c',9,6,END.format(p='v1'))]
    js='pop("#q1",.2);pop("#a1",1.4);up("#m1",2);up(".s1",4.1);'+endjs('v1',9.2)
    build('v1-flow',sc,js,T,[])
    # V2 神秘箱开箱
    sc=[scene('v2a',0,6,'<div class="mid" id="q2">猜猜箱子里有什么？🤔<div class="ms">Teka apa dalam kotak?</div></div><div class="box" id="bx"><div class="body"></div><div class="lid" id="lid"></div><div id="pop2" style="position:absolute;top:120px;left:0;right:0;font-size:120px;opacity:0">🧸💡🪞🧺</div></div><div class="mid" id="r2" style="color:#ffd34d">中国好物 你的城市开箱！</div>'),
        scene('v2b',6,3,'<div class="big" id="w2" style="font-size:110px">一箱到你的城市</div><div class="sm" id="w2b">家居 · 玩具 · 小家电 · 衣服<br>Semua boleh!</div>'),
        scene('v2c',9,6,END.format(p='v2'))]
    js='up("#q2",.2);tl.to("#bx",{rotation:4,yoyo:true,repeat:7,duration:.12},1);tl.to("#lid",{rotation:-70,duration:.5,ease:"back.out(2)"},2.2);tl.fromTo("#pop2",{opacity:0,y:120,scale:.5},{opacity:1,y:-40,scale:1.2,duration:.8,ease:"back.out(2)"},2.5);pop("#r2",3.3);pop("#w2",6.1);up("#w2b",6.6);'+endjs('v2',9.2)
    build('v2-unbox',sc,js,T,[])
    # V3 三步下单
    sc=[scene('v3a',0,9,'<div class="mid" id="t3">代购只要 3 步 ✌<div class="ms">3 langkah sahaja</div></div><div class="flow" style="margin-top:30px"><div class="step s3"><i>1️⃣</i><div>发链接或截图<small>Hantar link / screenshot</small></div></div><div class="step s3"><i>2️⃣</i><div>老板报价 确认付款<small>Kami sebut harga, anda bayar</small></div></div><div class="step s3"><i>3️⃣</i><div>到货通知 你的城市提货<small>Kami maklumkan, ambil di Tawau</small></div></div></div><div class="tag" id="t3b">运费到中国仓后按实重报价</div>'),
        scene('v3c',9,6,END.format(p='v3'))]
    js='pop("#t3",.2);tl.fromTo(".s3",{opacity:0,x:300},{opacity:1,x:0,duration:.5,stagger:1.2,ease:"power3.out"},1);pop("#t3b",5.2);'+endjs('v3',9.2)
    build('v3-steps',sc,js,T,[])
    # V4 痛点问答
    sc=[scene('v4a',0,9,'<div class="flow" style="width:900px"><div class="q x4">❓ 运费会不会很贵？</div><div class="a x4">一起拼单发货，分摊更划算！</div><div class="q x4">❓ 要等很久吗？</div><div class="a x4">专属物流通道，不用久等！</div><div class="q x4">❓ 出了问题找谁？</div><div class="a x4">本地公司担保，当面提货！</div></div>'),
        scene('v4c',9,6,END.format(p='v4'))]
    js='pop(".x4",.2,.45);'+endjs('v4',9.2)
    g2=js.replace('pop(".x4",.2,.45)','tl.fromTo(".x4",{opacity:0,y:40},{opacity:1,y:0,duration:.4,stagger:1.25},.3)')
    build('v4-qa',sc,g2,T,[])
    # V5 马来语 haul
    sc=[scene('v5a',0,4,'<div class="big" id="t5" style="font-size:118px">BORONG<br>BARANG VIRAL</div><div class="mid" id="t5b">dari China 🇨🇳 ke Tawau</div>'),
        scene('v5b',4,5,'<div style="font-size:150px" id="e5">🪞💡🧺🧸🧹</div><div class="mid" id="t5c">Murah · Banyak pilihan</div><div class="ben y5">✅ Tempahan dibuka</div><div class="ben y5">✅ Kongsi penghantaran</div><div class="ben y5">✅ Laluan logistik khas</div><div class="ben y5">✅ Ambil sendiri di Tawau</div>'),
        scene('v5c',9,6,END.format(p='v5'))]
    js='pop("#t5",.2);up("#t5b",.9);tl.fromTo("#e5",{scale:0},{scale:1,duration:.6,ease:"back.out(2)"},4.1);up("#t5c",4.5);pop(".y5",5);'+endjs('v5',9.2)
    build('v5-malay',sc,js,T,[])

style_videos()
for i,k in enumerate(PRODUCTS): product_video(k,f'p{i+1}-{k}')
print('built')
