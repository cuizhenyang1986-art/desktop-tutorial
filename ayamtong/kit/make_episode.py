"""Ayam Tong 45s comic episode. usage: python3 make_episode.py episode.json out.mp4   (needs ffmpeg, opencv, pillow, soundfile, numpy)
episode.json: {"hook":["LINE 1","LINE 2"],
 "clips":[{"file":"c1.mp4","start":0,"dur":7.6,"subs":[[1.2,3.0,"Malay line"]]},...],
 "employee":{"file":"c5.mp4","start":0,"dur":7,"subs":[...]},   # audio only; picture = anime employee at the real stall with the real signboard
 "employee_after":3,                                             # placed after this many clips
 "card":[["bar","BUKA RABU, 30 DISEMBER"],["white","..."],["gold","..."],["red","..."]]}
Total is always 45s: hook 2.4s + clips + employee, the card fills the rest (keep it 4-8s)."""
import cv2,numpy as np,subprocess,json,sys,os,tempfile,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
K=os.path.dirname(os.path.abspath(__file__));E=json.load(open(sys.argv[1]));OUT=sys.argv[2];T=tempfile.mkdtemp()
W,H,FPS,SR,TOT=720,1280,24,44100,45
A=lambda s:ImageFont.truetype(K+'/Anton.ttf',s)
Y=(255,196,46);WT=(255,250,240);DK=(23,17,12);R=(215,52,28)
pil=lambda f:Image.fromarray(f[...,::-1]);bgr=lambda i:np.array(i.convert('RGB'))[...,::-1].copy()
def text(d,y,t,s,fill,sw=0,sf_=DK,mx=640):
    while A(s).getlength(t)>mx:s-=2
    d.text((W/2,y),t,font=A(s),fill=fill,anchor='mm',stroke_width=sw,stroke_fill=sf_)
def sh(c):subprocess.run(c,check=True)
def wav(p,st,du,o,sr=SR):sh(['ffmpeg','-v','error','-y','-ss',str(st),'-t',str(du),'-i',p,'-af','loudnorm=I=-16:TP=-2','-ac','1','-ar',str(sr),o]);return sf.read(o)[0]
def frames(p,st,du):
    sh(['ffmpeg','-v','error','-y','-ss',str(st),'-t',str(du),'-i',p,'-an','-vf',f'fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}','-c:v','mjpeg','-q:v','2',T+'/x.avi'])
    c=cv2.VideoCapture(T+'/x.avi');o=[]
    while 1:
        k,f=c.read()
        if not k:break
        o.append(f)
    n=round(du*FPS)
    if len(o)<n-3:raise SystemExit(f'{p}: clip too short')
    return (o+[o[-1]]*3)[:n]
def hook():
    o=[]
    for k in range(round(2.4*FPS)):
        i=Image.new('RGB',(W,H),(250,190,60));d=ImageDraw.Draw(i)
        for a in range(0,360,15):
            q=np.radians([a+k*.3,a+7+k*.3]);d.polygon([(360,640)]+[(360+1300*np.cos(x),640+1300*np.sin(x)) for x in q],fill=(255,210,95))
        p=min(1,.7+k*.06)
        for j,l in enumerate(E['hook']):text(d,560+j*150-75*(len(E['hook'])-1),l,int(120*p),WT,12,R if j else DK)
        o.append(bgr(i))
    return o
def employee(q):
    n=round(q['dur']*FPS);v=wav(q['file'],q['start'],q['dur'],T+'/e.wav',16000);v=np.pad(v,(0,16000));e=np.array([np.sqrt((v[int(j/12*16000):int((j+1)/12*16000)]**2).mean()) for j in range(n//2+1)]);th=max(np.percentile(e,40),e.max()*.12)
    bg=cv2.imread(K+'/bg_sign.jpg');a=cv2.imread(K+'/ch.jpg').astype(np.float32);x=a[...,1]-np.maximum(a[...,0],a[...,2]);al=cv2.erode(np.clip(1-(x-25)/90,0,1),np.ones((3,3)));a[...,1]=np.minimum(a[...,1],np.maximum(a[...,0],a[...,2])+6)
    P={(p,o):(a[y:y+1125,x0:x0+756],al[y:y+1125,x0:x0+756]) for p,o,x0,y in (('w',1,0,220),('w',0,756,220),('p',1,0,1563),('p',0,756,1563))};out=[]
    for k in range(n):
        j=k//2;t=k/FPS;u=t%2.6;o=int(e[j]>th and j%4!=3);im,m=P[('wp'[int(t//2.6)%2],o)]
        z=1+.05*t/q['dur'];w2,h2=int(1512/z),int(2688/z);x=(1512-w2)//2;y=int((2688-h2)*.25);f=cv2.resize(bg[y:y+h2,x:x+w2],(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)
        s=.63*(1+.09*np.exp(-9*u)*np.cos(20*u))*(1+.006*np.sin(t*5));M=np.float32([[s,.02*np.sin(t*4.2),360-378*s],[0,s,1285-1125*s+5*abs(np.sin(t*7))*o]])
        I=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA);Q=cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_AREA)[...,None];out.append((f*(1-Q)+I*Q).clip(0,255).astype(np.uint8))
    return out
def card(n):
    bg=(cv2.GaussianBlur(cv2.resize(cv2.imread(K+'/bg_sign.jpg'),(W,H)),(0,0),14)*.35).astype(np.uint8);bg[90:578,60:660]=cv2.resize(cv2.imread(K+'/sign.png'),(600,488),interpolation=cv2.INTER_AREA);o=[]
    for k in range(n):
        i=pil(bg);d=ImageDraw.Draw(i);y=665
        for j,(s,t) in enumerate(E['card']):
            if k>5+8*j:
                if s in('bar','red'):d.rounded_rectangle((50,y-48,670,y+48),22,fill=Y if s=='bar' else R)
                text(d,y,t,54 if s in('bar','red') else 46,{'bar':DK,'red':WT,'white':WT,'gold':Y}[s],0 if s in('bar','red') else 5,mx=590)
            y+=105 if s in('bar','red') else 85
        o.append(bgr(i))
    return o
V=hook();AU=[];S=[]
def add(fr,q):
    t0=len(V)/FPS;V.extend(fr);AU.append((q,t0))
    for a,b,t in q.get('subs',[]):S.append((t0+a,t0+b,t))
for i,q in enumerate(E['clips']):
    add(frames(q['file'],q['start'],q['dur']),q)
    if 'employee' in E and i+1==E.get('employee_after',len(E['clips'])):add(employee(E['employee']),E['employee'])
left=TOT*FPS-len(V);print('card seconds',left/FPS)
if not 3.4*FPS<=left<=10*FPS:raise SystemExit('adjust durations so the card is 4-8 s')
V+=card(left)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','720x1280','-r','24','-i','-','-vf','scale=1080:1920:flags=lanczos','-c:v','libx264','-crf','21','-preset','veryfast','-pix_fmt','yuv420p',T+'/v.mp4'],stdin=subprocess.PIPE)
for k,f in enumerate(V):
    for a,b,t in S:
        if a<=k/FPS<b:
            i=pil(f);d=ImageDraw.Draw(i);L=t.split('\n')
            for j,l in enumerate(L):text(d,1010+(j-(len(L)-1)/2)*74,l,int(54*min(1,.8+.05*(k-a*FPS))),WT,7)
            f=bgr(i);break
    p.stdin.write(np.ascontiguousarray(f).tobytes())
p.stdin.close();p.wait()
m=np.zeros(SR*(TOT+2));bt=60/116;hz=lambda q:440*2**((q-69)/12)
def pl(f,t,g):
    n=int(.45*SR);x=np.arange(n)/SR;i=int(t*SR);s=(np.sin(2*np.pi*f*x)+.4*np.sin(4*np.pi*f*x)*np.exp(-9*x))*np.exp(-7*x)*np.minimum(1,x*400)
    if i+n<len(m):m[i:i+n]+=g*s
C=[(60,64,67,72),(57,60,64,69),(65,69,72,77),(67,71,74,79)]
for b in range(int(TOT/bt)):
    c=C[(b//4)%4];pl(hz(c[0]-12),b*bt,.5 if b%2==0 else .25)
    for h,q in enumerate([(0,2),(3,1),(2,3),(1,2)][b%4]):pl(hz(c[q]+12),(b+h/2)*bt,.22)
m=m[:SR*TOT];m[-SR:]*=np.linspace(1,0,SR);m/=abs(m).max();vo=np.zeros(SR*TOT);g=np.full(SR*TOT,.3)
for q,t0 in AU:
    x=wav(q['file'],q['start'],q['dur'],T+'/s.wav');r=int(.03*SR);x[:r]*=np.linspace(0,1,r);x[-r:]*=np.linspace(1,0,r);i=int(t0*SR);x=x[:len(vo)-i];vo[i:i+len(x)]+=x;g[i:i+int(q['dur']*SR)]=.085
sf.write(T+'/m.wav',np.clip(vo+m*np.convolve(g,np.ones(8000)/8000,'same'),-.98,.98),SR)
sh(['ffmpeg','-v','error','-y','-i',T+'/v.mp4','-i',T+'/m.wav','-af','loudnorm=I=-14:TP=-1.5','-ar','44100','-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',OUT]);print('ok',OUT)
