src=open('/mnt/project-files/ads/promo/build_remake.py').read().split('# R1')[0]
H={};exec(src,H)
scene,build,endjs,BOXES=H['scene'],H['build'],H['endjs'],H['BOXES']
END='''<div class="tag e{p}">接受预订 · Terima tempahan</div>
<div class="end4"><div class="e{p}">🛒 帮你代购<small>Kami belikan</small></div><div class="e{p}">🏭 量多直接对接厂家<small>Terus dari kilang</small></div><div class="e{p}">🚚 专属通道 时效快<small>Laluan khas, cepat</small></div><div class="e{p}">📍 本地提货 放心<small>Ambil di Tawau</small></div></div>
<div class="cta e{p}">WhatsApp 你的WhatsApp号码</div><div class="addr e{p}">本地公司 · 你的提货地址</div>'''
def V(name,sc,js,T=17): build(name,sc,js,T,[])
# D1 种草款
V('d1-zhongcao',[
 scene('d1a',0,3.5,'<div class="sub" id="a1" style="font-size:72px">抖音、小红书 <em>种草</em> 的东西</div><div class="big" id="a2" style="font-size:120px;margin-top:30px">你的城市也能买！</div><div class="ms" id="a3">Barang viral Douyin & Xiaohongshu</div>'),
 scene('d1b',3.5,7.5,'<div style="font-size:150px" id="a4">💄👗👟🧸🪞💡</div><div class="ben q1">发链接或截图给我们</div><div class="ben q1">我们帮你下单代购</div><div class="ben q1">专属通道 时效快</div><div class="ben q1">到货本地提货</div><div class="sub q1" style="margin-top:24px">看得到 <em>找得到</em> 才放心</div>'),
 scene('d1z',11,6,END.format(p='d1'))],
 'pop("#a1",.2);pop("#a2",1.2);up("#a3",1.8);tl.fromTo("#a4",{scale:0},{scale:1,duration:.6,ease:"back.out(2)"},3.6);tl.fromTo(".q1",{opacity:0,x:-300},{opacity:1,x:0,duration:.4,stagger:1,ease:"power3.out"},4.3);'+endjs('d1',11.2))
# D2 Shopee 找不到？
V('d2-notfound',[
 scene('d2a',0,3.5,'<div class="sub" id="b1">Shopee、Lazada <em>找不到</em>？</div><div class="x" id="b2" style="font-size:300px">🔍❓</div>'),
 scene('d2b',3.5,7.5,'<div class="big" id="b3" style="font-size:110px">中国网店<br>工厂好货 都有！</div><div class="sub" id="b4" style="margin-top:30px">你看中，<em>我们帮你买</em></div><div class="sub" id="b5" style="margin-top:20px">同款买得多，<em>直接找厂家</em></div><div class="ms" id="b6">Tak jumpa di Shopee? Kami belikan dari China!</div>'),
 scene('d2z',11,6,END.format(p='d2'))],
 'pop("#b1",.2);tl.fromTo("#b2",{scale:0,rotation:-30},{scale:1,rotation:0,duration:.5,ease:"back.out(2)"},.9);tl.to("#b2",{x:30,yoyo:true,repeat:5,duration:.12},1.6);pop("#b3",3.6);pop("#b4",5.2);pop("#b5",6.8);up("#b6",8);'+endjs('d2',11.2))
# D3 买家放心（聊天）
V('d3-trust',[
 scene('d3a',0,11,'<div class="flow" style="width:900px"><div class="q c3">第一次找代购，<br>怕付了钱收不到… 😟</div><div class="a c3">我们是本地公司 🏢</div><div class="a c3">货到你的城市，你本地当面提货 📍</div><div class="q c3">要等很久吗？</div><div class="a c3">专属物流通道，时效快 🚚</div><div class="sub c3" style="margin-top:20px;align-self:center">买得 <em>放心</em>！</div></div>'),
 scene('d3z',11,6,END.format(p='d3'))],
 'tl.fromTo(".c3",{opacity:0,y:40},{opacity:1,y:0,duration:.4,stagger:1.5},.3);'+endjs('d3',11.2))
# D4 开箱来咯
V('d4-unbox',[
 scene('d4a',0,6,'<div class="sub" id="e1">你的城市代购 <em>开箱来咯！</em></div><div class="box" id="ebx" style="margin-top:160px"><div class="body"></div><div class="lid" id="elid"></div><div id="epop" style="position:absolute;top:120px;left:0;right:0;font-size:120px;opacity:0">👗🧸💡🍿</div></div><div class="ms" id="e2">Buka kotak barang dari China!</div>'),
 scene('d4b',6,5,'<div class="ben f4">这一箱都是客人代购的 📦</div><div class="ben f4">衣服 · 玩具 · 家居 · 小家电</div><div class="ben f4">专属通道到你的城市 🚚</div><div class="sub f4" style="margin-top:24px">客人 <em>本地提货</em> 啦！</div>'),
 scene('d4z',11,6,END.format(p='d4'))],
 'pop("#e1",.2);tl.to("#ebx",{rotation:4,yoyo:true,repeat:7,duration:.12},1);tl.to("#elid",{rotation:-70,duration:.5,ease:"back.out(2)"},2.2);tl.fromTo("#epop",{opacity:0,y:120,scale:.5},{opacity:1,y:-40,scale:1.2,duration:.8,ease:"back.out(2)"},2.5);up("#e2",3.3);tl.fromTo(".f4",{opacity:0,x:-300},{opacity:1,x:0,duration:.4,stagger:1,ease:"power3.out"},6.2);'+endjs('d4',11.2))
# D5 量多直接对接厂家
V('d5-factory',[
 scene('d5a',0,3.5,'<div class="sub" id="g1">一款商品 <em>买得多</em>？</div><div class="big" id="g2" style="font-size:130px;margin-top:30px">直接对接<br>厂家！</div><div class="ms" id="g3">Beli banyak? Terus dari kilang!</div>'),
 scene('d5b',3.5,7.5,'<div class="flow"><div class="step s5"><i>📝</i><div>告诉我们款式和数量<small>Beritahu model & kuantiti</small></div></div><div class="arrow s5">⬇</div><div class="step s5"><i>🏭</i><div>我们直接找厂家<small>Kami cari kilang</small></div></div><div class="arrow s5">⬇</div><div class="step s5"><i>🚚</i><div>自己的专属通道 时效快<small>Laluan sendiri, cepat</small></div></div><div class="arrow s5">⬇</div><div class="step s5"><i>📍</i><div>本地提货<small>Ambil di Tawau</small></div></div></div>'),
 scene('d5z',11,6,END.format(p='d5'))],
 'pop("#g1",.2);pop("#g2",1.1);up("#g3",1.9);up(".s5",3.7);'+endjs('d5',11.2))
print('ok')
