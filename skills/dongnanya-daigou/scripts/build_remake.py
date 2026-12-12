src=open('/mnt/project-files/ads/promo/build10.py').read().split('def product_video')[0]
G={};exec(src,G)
END,endjs=G['END'],G['endjs'];g=G['g']
scene,build=g['scene'],g['build']
g['CSS']+='''
.sub{background:#ffe600;color:#111;font-weight:900;font-size:78px;padding:10px 26px;border-radius:10px;line-height:1.2;box-shadow:0 8px 0 rgba(0,0,0,.35)}
.sub em{font-style:normal;color:#e00}
.dark{position:absolute;inset:0;background:linear-gradient(#2b2b2b,#111)}
.wall{position:absolute;left:0;right:0;bottom:0;height:1300px;display:grid;grid-template-columns:repeat(5,1fr);gap:10px;padding:10px}
.bx{background:#c98b4a;border:6px solid #8a5a22;border-radius:8px;position:relative}
.bx:after{content:"";position:absolute;left:45%;top:0;bottom:0;width:10%;background:#e8c48a}
.banner{position:absolute;top:150px;left:60px;right:60px;display:flex;justify-content:space-between;align-items:center;font-size:66px;font-weight:900;z-index:20}
.banner span{background:#e00;color:#fff;padding:8px 26px;border-radius:12px}
.banner span+b{color:#3f3;font-size:90px}
.room{width:900px;height:900px;background:#f3ead8;border:10px solid #ffd34d;border-radius:30px;position:relative;overflow:hidden}
.floor{position:absolute;bottom:0;left:0;right:0;height:260px;background:#d8c19b}
.it2{position:absolute;font-size:170px}
.lbl{position:absolute;top:24px;left:24px;font-size:56px;font-weight:900;padding:6px 22px;border-radius:12px;color:#fff;z-index:5}
.x{font-size:420px;color:#ff2b2b;font-weight:900;line-height:1;text-shadow:0 10px 0 #600}
.phone{width:520px;height:900px;background:#111;border-radius:70px;padding:30px;box-shadow:0 20px 60px rgba(0,0,0,.5)}
.phone .scr{background:#fff;height:100%;border-radius:46px;padding:40px 30px;color:#7a0019;text-align:left;font-size:40px;font-weight:700}
.phone .row{background:#ffe9ec;border-radius:20px;padding:20px;margin:16px 0}
'''
BOXES=''.join(f'<div class="bx b{n}"></div>' for n in range(30))
def V(name,sc,js): build(name,sc,js,18,[])

# R1 东南亚集运式：具体数字钩子 + 痛点 + 打包画面 + 黄字字幕
V('r1-10kg',[
 scene('r1a',0,12,'<div class="dark"></div><div class="wall" id="w1">'+BOXES+'</div>'
  '<div style="position:absolute;top:300px;left:0;right:0;display:flex;flex-direction:column;align-items:center;gap:20px;z-index:10">'
  '<div class="sub" id="s1a">从中国寄 <em>10公斤</em> 到你的城市</div>'
  '<div class="sub" id="s1b">海运要等 <em>一两个月</em>？</div>'
  '<div class="sub" id="s1c">我们走 <em>专属物流通道</em></div>'
  '<div class="sub" id="s1d">大家 <em>一起拼单</em> 发货</div>'
  '<div class="sub" id="s1e">到了 <em>本地提货</em></div></div>'),
 scene('r1z',12,6,END.format(p='r1'))],
 'tl.fromTo(".b0,.b1,.b2,.b3,.b4,.b5,.b6,.b7,.b8,.b9,.b10,.b11,.b12,.b13,.b14,.b15,.b16,.b17,.b18,.b19,.b20,.b21,.b22,.b23,.b24,.b25,.b26,.b27,.b28,.b29",{y:-1600},{y:0,duration:.5,stagger:{each:.12,from:"end"},ease:"bounce.out"},0);'
 'pop("#s1a",.3);pop("#s1b",2.4);tl.to("#s1a",{opacity:.35},2.4);pop("#s1c",4.6);tl.to("#s1b",{opacity:.35},4.6);pop("#s1d",6.8);pop("#s1e",9);'+endjs('r1',12.2))

# R2 淘急式：疑问大字开场 + 讲解卡 + 手机报价画面
V('r2-ask',[
 scene('r2a',0,4,'<div class="big" id="q2a" style="font-size:230px">代购？</div><div class="big" id="q2b" style="font-size:230px;color:#fff">集运？</div><div class="ms" id="q2c">Ejen beli? Kongsi hantar?</div>'),
 scene('r2b',4,4,'<div class="step k2"><i>🛒</i><div>代购＝我们帮你买<small>Kami belikan untuk anda</small></div></div><div class="step k2"><i>📦</i><div>集运＝一起拼单帮你运<small>Kami gabung & hantar</small></div></div><div class="sub" id="k2s" style="margin-top:30px">你的城市人 <em>两样都能做</em></div>'),
 scene('r2c',8,4,'<div class="phone" id="ph2"><div class="scr">📱 WhatsApp 报价<div class="row">发链接/截图 ✅</div><div class="row">商品价＋代购费 ✅</div><div class="row">到中国仓按实重报运费 ✅</div><div class="row">接受预订 ✅</div></div></div>'),
 scene('r2z',12,6,END.format(p='r2'))],
 'pop("#q2a",.1);pop("#q2b",1.1);up("#q2c",2);tl.to("#q2a,#q2b",{rotation:-4,yoyo:true,repeat:3,duration:.2},2.4);up(".k2",4.1);pop("#k2s",6);tl.fromTo("#ph2",{y:900},{y:0,duration:.7,ease:"power3.out"},8.1);'+endjs('r2',12.2))

# R3 优美式：满仓箱子 + 顶部固定 中国→你的城市 + 问答字幕
V('r3-wall',[
 scene('r3a',0,12,'<div class="dark"></div><div class="wall" style="height:1500px">'+BOXES+'</div><div class="banner" id="bn"><span>中国</span><b>➜</b><span>你的城市</span></div>'
  '<div style="position:absolute;bottom:200px;left:0;right:0;display:flex;flex-direction:column;align-items:center;z-index:10">'
  '<div class="sub q3" style="position:absolute;bottom:0">❓ 运费贵不贵？</div><div class="sub q3" style="position:absolute;bottom:0">拼单发货 <em>分摊更省</em></div>'
  '<div class="sub q3" style="position:absolute;bottom:0">❓ 要等多久？</div><div class="sub q3" style="position:absolute;bottom:0"><em>专属通道</em> 不用久等</div>'
  '<div class="sub q3" style="position:absolute;bottom:0">❓ 去哪里拿？</div><div class="sub q3" style="position:absolute;bottom:0"><em>本地</em> 自己提货</div></div>'),
 scene('r3z',12,6,END.format(p='r3'))],
 'tl.fromTo(".cx",{},{},0);tl.fromTo("#r3a .bx",{scale:0},{scale:1,duration:.25,stagger:{each:.05,from:"random"},ease:"back.out(2)"},0);pop("#bn",.4);'
 'tl.set(".q3",{opacity:0},0);'+''.join(f'tl.fromTo(".q3:nth-child({i+1})",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{1.6+i*1.7});tl.to(".q3:nth-child({i+1})",{{opacity:0,duration:.2}},{1.6+i*1.7+1.5});' for i in range(5))+'tl.fromTo(".q3:nth-child(6)",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.3},10.1);'+endjs('r3',12.2))

# R4 Homie式：改造前后反差
items=[('🪞',600,330),('💡',90,120),('🧺',80,520),('🪴',700,560),('🛋️',300,560),('🧸',520,640)]
V('r4-room',[
 scene('r4a',0,3.5,'<div class="room"><div class="floor"></div><div class="lbl" style="background:#555">改造前 Sebelum</div></div><div class="sub" id="s4a" style="margin-top:30px">房间 <em>空荡荡</em>？</div>'),
 scene('r4b',3.5,6,'<div class="room"><div class="floor"></div><div class="lbl" style="background:#e00">改造后 Selepas</div>'+''.join(f'<div class="it2 i4" style="left:{x}px;top:{y}px">{e}</div>' for e,x,y in items)+'</div><div class="sub" id="s4b" style="margin-top:30px">一箱 <em>中国好物</em> 搞定！</div>'),
 scene('r4c',9.5,2.5,'<div class="big" id="s4c" style="font-size:120px">全部从中国<br>运到你的城市</div><div class="ms">Semua dari China ke Tawau</div>'),
 scene('r4z',12,6,END.format(p='r4'))],
 'tl.fromTo("#r4a .room",{scale:.9,opacity:0},{scale:1,opacity:1,duration:.4},0);pop("#s4a",.8);tl.fromTo(".i4",{scale:0,y:-200},{scale:1,y:0,duration:.45,stagger:.5,ease:"back.out(2)"},3.8);pop("#s4b",7);pop("#s4c",9.6);'+endjs('r4',12.2))

# R5 价格/时效冲击式：错！
V('r5-wrong',[
 scene('r5a',0,3,'<div class="sub" id="s5a" style="font-size:70px">听说从中国买东西到你的城市<br><em>要等很久、很麻烦</em>？</div>'),
 scene('r5b',3,2,'<div class="x" id="x5">✖</div><div class="big" id="x5b">错！</div>'),
 scene('r5c',5,7,'<div class="ben z5">🚚 专属物流通道 · 不用久等</div><div class="ben z5">📦 大家一起拼单发货</div><div class="ben z5">📍 到货本地提货</div><div class="ben z5">🏢 本地公司担保</div><div class="sub z5" style="margin-top:30px">现在 <em>接受预订</em>！</div>'),
 scene('r5z',12,6,END.format(p='r5'))],
 'pop("#s5a",.2);tl.fromTo("#x5",{scale:3,opacity:0},{scale:1,opacity:1,duration:.3,ease:"power4.in"},3.05);pop("#x5b",3.4);tl.to("#x5",{x:20,yoyo:true,repeat:5,duration:.05},3.4);tl.fromTo(".z5",{opacity:0,x:-300},{opacity:1,x:0,duration:.4,stagger:.9,ease:"power3.out"},5.1);'+endjs('r5',12.2))
print('ok')
