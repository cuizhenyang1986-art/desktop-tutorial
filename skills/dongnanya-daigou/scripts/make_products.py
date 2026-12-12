import subprocess,os
from PIL import Image,ImageDraw,ImageFont
F='/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
SRC='/mnt/user-data/uploads/Downloads'
OUT='/mnt/project-files/ads/promo/cand2'
P={'mirror':('全身落地镜','厂家直供 · 款式超多','Cermin badan penuh'),
 'lamp':('LED 感应小夜灯','人来灯亮 · 人走灯灭','Lampu sensor LED'),
 'hanger':('折叠多层裤架','一个顶五个 · 衣柜空间翻倍','Penyangkut seluar berlapis'),
 'desk':('床上折叠小桌','追剧 · 办公 · 学习神器','Meja lipat atas katil'),
 'cloth':('奶油风桌布','拍照出片 · 房间秒变 INS 风','Alas meja gaya krim'),
 'mop':('免手洗平板拖把','懒人拖地神器 · 一拖就干净','Mop leper tanpa basuh')}
def f(s): return ImageFont.truetype(F,s)
def ctext(d,y,t,font,fill):
    w=d.textlength(t,font=font); d.text(((1080-w)/2,y),t,font=font,fill=fill)
def overlay(k):
    zh,hook,ms=P[k]
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rectangle([0,0,1080,330],fill=(163,0,31,255))
    ctext(d,22,'你的店名 Your Shop Name',f(34),(255,211,77))
    ctext(d,74,'大马网友都在买的中国爆款',f(46),(255,255,255))
    d.rounded_rectangle([90,140,990,240],22,fill=(255,230,0))
    ctext(d,152,zh,f(72),(17,17,17))
    ctext(d,262,hook,f(46),(255,233,168))
    d.rectangle([0,1500,1080,1920],fill=(163,0,31,255))
    d.rounded_rectangle([60,1525,1020,1625],22,fill=(255,230,0))
    ctext(d,1540,'接受预订 · 代购量多直接对接厂家',f(52),(122,0,25))
    ctext(d,1650,'专属物流通道 时效快 · 本地提货',f(46),(255,255,255))
    ctext(d,1715,ms+' · Terima tempahan · Ambil di Tawau',f(32),(255,233,168))
    ctext(d,1790,'WhatsApp 你的WhatsApp号码',f(60),(255,211,77))
    im.save(f'/tmp/pv/ov-{k}.png')
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]).strip())
def hasaudio(p): return bool(subprocess.check_output(['ffprobe','-v','error','-select_streams','a','-show_entries','stream=codec_name','-of','csv=p=0',p]).strip())
# end card from d5
subprocess.run(['ffmpeg','-v','error','-y','-ss','11.3','-i',f'{OUT}/d5-factory.mp4','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-t','5.7','-map','0:v','-map','1:a','-c:v','libx264','-pix_fmt','yuv420p','-r','30','-c:a','aac','-shortest','/tmp/pv/end.mp4'],check=True)
import sys
for k in (sys.argv[1:] or P):
    overlay(k); s=f'{SRC}/src-{k}.mp4'; D=dur(s); L=10.5; sp=max(1.0,min(D/L,4.0))
    if k in('mirror',): vf=f'setpts=PTS/{sp},scale=-2:1170,crop=1080:1170'
    elif k=='desk': vf=f'setpts=PTS/{sp},scale=1170:1170,crop=1080:1170'
    else: vf=f'setpts=PTS/{sp},scale=1080:1440,crop=1080:1170:0:0'
    fc=f'[0:v]{vf},fps=30[v0];color=c=0x7a0019:s=1080x1920:r=30:d={L}[bg];[bg][v0]overlay=0:330[b1];[b1][1:v]overlay=0:0,format=yuv420p[v]'
    inputs=['-i',s,'-loop','1','-i',f'/tmp/pv/ov-{k}.png']
    if hasaudio(s) and sp<=2: fc+=f';[0:a]atempo={min(sp,2.0)},volume=0.8[a]'; amap='[a]'
    else: inputs+=['-f','lavfi','-i','anullsrc=r=44100:cl=stereo']; amap='2:a'
    subprocess.run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex',fc,'-map','[v]','-map',amap,'-t',str(L),'-c:v','libx264','-pix_fmt','yuv420p','-r','30','-c:a','aac','-ar','44100','-ac','2',f'/tmp/pv/{k}-a.mp4'],check=True)
    open('/tmp/pv/l.txt','w').write(f"file '/tmp/pv/{k}-a.mp4'\nfile '/tmp/pv/end.mp4'\n")
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/pv/l.txt','-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac',f'{OUT}/p-{k}.mp4'],check=True)
    print(k,sp)
