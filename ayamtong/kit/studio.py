"""Cloud-only Ayam Tong 45s comic episode. No computer, no Flow, no credits.
setup: pip install sherpa-onnx soundfile opencv-python-headless pillow numpy ; python3 studio.py --setup
use:   python3 studio.py episode.json out.mp4
episode.json: {"hook":["LINE 1","LINE 2"], "scenes":[{"shot":S,"voice":V,"text":spoken Malay, numbers as words,"sub":subtitle (optional, default text)}...], "card":[["bar|red|white|gold","text"],...]}
shots: mother mother_zoom | father father_zoom two_father | son son_zoom two_son | gma gma_zoom | gma_leap (jumps up, shout, 1 per episode) | run (family rushes out) | worker (barrel, chicken; no voice needed, has its own line "Ayam Tong! Dibakar dalam tong arang!") | employee (at the real stall with the real signboard)
voices: mother father son gma employee narrator.  "shout":true = louder, shake. "fx": "zoom"|"shake"|"lines"|"sweat"(none by default)
Total is always 45s, the card fills the rest and must be 4-8s."""
import sys,os,subprocess,json,tempfile
K=os.path.dirname(os.path.abspath(__file__));M=os.environ.get('TTS_DIR','/tmp/supertonic3')
if sys.argv[1:]==['--setup']:
    n='sherpa-onnx-supertonic-3-tts-int8-2026-05-11';os.makedirs(M,exist_ok=True)
    subprocess.run(f'curl -sSL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/{n}.tar.bz2 | tar xj -C {M} --strip-components=1',shell=True,check=True);print(os.listdir(M));sys.exit()
import cv2,numpy as np,soundfile as sf,sherpa_onnx as so
from PIL import Image,ImageDraw,ImageFont
E=json.load(open(sys.argv[1]));OUT=sys.argv[2];T=tempfile.mkdtemp()
W,H,FPS,SR,TOT=720,1280,24,44100,45
A=lambda s:ImageFont.truetype(K+'/Anton.ttf',s)
Y=(255,196,46);WT=(255,250,240);DK=(23,17,12);R=(215,52,28)
pil=lambda f:Image.fromarray(f[...,::-1]);bgr=lambda i:np.array(i.convert('RGB'))[...,::-1].copy()
def text(d,y,t,s,fill,sw=0,sf_=DK,mx=640):
    while A(s).getlength(t)>mx:s-=2
    d.text((W/2,y),t,font=A(s),fill=fill,anchor='mm',stroke_width=sw,stroke_fill=sf_)
_c={}
def vid(n):
    if n not in _c:
        c=cv2.VideoCapture(f'{K}/{n}.mp4');o=[]
        while 1:
            k,f=c.read()
            if not k:break
            o.append(f)
        _c[n]=o
    return _c[n]
VO={'mother':(1,1.05),'father':(5,1.02),'son':(8,1.08),'gma':(4,.98),'employee':(3,1.05),'narrator':(7,1.05)}
_t=None
def say(t,v):
    global _t
    if _t is None:
        m=so.OfflineTtsSupertonicModelConfig(duration_predictor=M+'/duration_predictor.int8.onnx',text_encoder=M+'/text_encoder.int8.onnx',vector_estimator=M+'/vector_estimator.int8.onnx',vocoder=M+'/vocoder.int8.onnx',tts_json=M+'/tts.json',unicode_indexer=M+'/unicode_indexer.bin',voice_style=M+'/voice.bin')
        _t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=m,num_threads=2)))
    g=so.GenerationConfig();g.sid,g.speed=VO[v];g.num_steps=14;g.extra={'lang':'id'};a=_t.generate(t,g);x=np.array(a.samples);sf.write(T+'/r.wav',x,a.sample_rate)
    pf='asetrate=%d*1.06,aresample=44100,atempo=0.96,'%a.sample_rate if v=='gma' else ''
    subprocess.run(['ffmpeg','-v','error','-y','-i',T+'/r.wav','-af',pf+'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-16:TP=-2','-ac','1','-ar','44100',T+'/s.wav'],check=True)
    return sf.read(T+'/s.wav')[0]
# clip, closed-mouth frames, open-mouth frames, crop (x,y,w)
SH={'mother':('mother',[125,150,160],[120,130,135,140,145,155,165,170],(0,0,720)),'mother_zoom':('mother',[125,150,160],[120,130,135,140,145,155,165,170],(110,190,540)),
 'two_father':('men',[60,72,84,120],[0,12,24,36,48],(0,0,720)),'father':('men',[60,72,84,120],[0,12,24,36,48],(0,250,520)),'father_zoom':('men',[60,72,84,120],[0,12,24,36,48],(40,330,400)),
 'two_son':('men',[132,168,170],[120,144,156],(0,0,720)),'son':('men',[132,168,170],[120,144,156],(240,330,480)),'son_zoom':('men',[132,168,170],[120,144,156],(360,390,360)),
 'gma':('gma',[145,185],[110,115,120,125,130,140,165,170,175],(0,0,720)),'gma_zoom':('gma',[145,185],[110,115,120,125,130,140,165,170,175],(110,160,560))}
def mouth(x,n):
    q=SR//12;x=np.pad(x,(0,SR));e=np.array([np.sqrt((x[j*q:(j+1)*q]**2).mean()) for j in range(n//2+1)]);return e/(np.percentile(e,95)+1e-6)
def emp(x,n):
    e=mouth(x,n);bg=cv2.imread(K+'/bg_sign.jpg');a=cv2.imread(K+'/ch.jpg').astype(np.float32);g=a[...,1]-np.maximum(a[...,0],a[...,2]);al=cv2.erode(np.clip(1-(g-25)/90,0,1),np.ones((3,3)));a[...,1]=np.minimum(a[...,1],np.maximum(a[...,0],a[...,2])+6)
    P={(p,o):(a[y:y+1125,x0:x0+756],al[y:y+1125,x0:x0+756]) for p,o,x0,y in (('w',1,0,220),('w',0,756,220),('p',1,0,1563),('p',0,756,1563))};out=[]
    for k in range(n):
        j=k//2;t=k/FPS;u=t%2.6;o=int(e[j]>.3 and j%4!=3);im,m=P[('wp'[int(t//2.6)%2],o)]
        z=1+.05*k/n;w2,h2=int(1512/z),int(2688/z);xx=(1512-w2)//2;y=int((2688-h2)*.25);f=cv2.resize(bg[y:y+h2,xx:xx+w2],(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)
        s=.63*(1+.09*np.exp(-9*u)*np.cos(20*u))*(1+.006*np.sin(t*5));Q=np.float32([[s,.02*np.sin(t*4.2),360-378*s],[0,s,1285-1125*s+5*abs(np.sin(t*7))*o]])
        I=cv2.warpAffine(im,Q,(W,H),flags=cv2.INTER_AREA);J=cv2.warpAffine(m,Q,(W,H),flags=cv2.INTER_AREA)[...,None];out.append((f*(1-J)+I*J).clip(0,255).astype(np.uint8))
    return out
_ln=np.random.default_rng(3).uniform(0,1,(3,46,3))
def lines(f,k):
    o=np.zeros((H,W),np.uint8)
    for a,b,c in _ln[(k//2)%3]:
        t=a*6.283;d=np.array([np.cos(t),np.sin(t)]);p=np.array([360,560]);r0=520+180*b;w=.012+.02*c
        q=[p+r0*d]+[p+1200*np.array([np.cos(t+s),np.sin(t+s)]) for s in(-w,w)];cv2.fillPoly(o,[np.int32(q)],255,cv2.LINE_AA)
    a=o[...,None]/255.*.85;return (f*(1-a)+255*a).astype(np.uint8)
def scene(s,i):
    sh=s['shot'];x=say(s['text'],s['voice']) if s.get('text') else np.zeros(0)
    if s.get('shout'):x=x*1.2
    if sh=='worker':
        F=vid('worker');n=59+97;v=F[:59]+[F[76+int(j*104/106)] for j in range(97)];w=T+'/w.wav';subprocess.run(['ffmpeg','-v','error','-y','-i',K+'/worker.m4a','-t',str(n/FPS),'-af','loudnorm=I=-16:TP=-2','-ac','1','-ar','44100',w],check=True)
        for j in range(4):v[59+j]=cv2.addWeighted(v[59+j],.25+.2*j,np.full_like(v[59],255),.75-.2*j,0)
        return v,sf.read(w)[0],[(2.6,4.05,'"Ayam Tong!"'),(4.2,6.3,'"Dibakar dalam tong arang!"')]
    pre={'gma_leap':1.15,'run':.9}.get(sh,.12);n=round((pre+len(x)/SR+.32)*FPS);x=np.concatenate([np.zeros(int(pre*SR)),x])
    if sh=='employee':v=emp(x,n)
    elif sh=='run':n=max(n,72);F=vid('run');v=[F[min(111,int(k*112/n))] for k in range(n)]
    elif sh=='gma_leap':
        F=vid('gma');e=mouth(x,n);v=[]
        for k in range(n):
            q=k*2 if k<27 else None
            v.append(F[q] if q is not None else F[[110,120,125,140,170][(k//3)%5]] if e[k//2]>.3 else F[145])
    else:
        c,cl,op,(cx,cy,cw)=SH[sh];F=vid(c);e=mouth(x,n);v=[];chh=int(cw*H/W);r=np.random.default_rng(i);last=None
        for k in range(n):
            if k%2==0:
                lvl=e[k//2];c2=cl if lvl<.28 else op;last=int(r.choice([z for z in c2 if z!=last] or c2)) if lvl>=.28 or last not in cl else last
            f=F[last];z=1+.06*k/n;w2=int(cw/z);h2=int(chh/z);yy=min(cy,H-chh)+(chh-h2)//3;xx=cx+(cw-w2)//2
            v.append(cv2.resize(f[yy:yy+h2,xx:xx+w2],(W,H),interpolation=cv2.INTER_CUBIC))
    if s.get('shout') or s.get('fx')=='shake':
        for k in range(min(n,14)):
            a=16*(1-k/14);v[k]=cv2.warpAffine(v[k],np.float32([[1.04,0,-14+a*np.sin(k*2.7)],[0,1.04,-25+a*np.cos(k*3.1)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    if s.get('fx')=='lines':v=[lines(f,k) for k,f in enumerate(v)]
    t=s.get('sub',s.get('text',''))
    if t:
        ws=t.split();b=t if '\n' in t or len(t)<27 else min((' '.join(ws[:j])+'\n'+' '.join(ws[j:]) for j in range(1,len(ws))),key=lambda q:abs(len(q.split('\n')[0])-len(q.split('\n')[1])));return v,x,[(pre-.05,n/FPS-.05,'"'+b+'"')]
    return v,x,[]
def hook():
    o=[]
    for k in range(48):
        i=Image.new('RGB',(W,H),(250,190,60));d=ImageDraw.Draw(i)
        for a in range(0,360,15):
            q=np.radians([a+k*.3,a+7+k*.3]);d.polygon([(360,640)]+[(360+1300*np.cos(x),640+1300*np.sin(x)) for x in q],fill=(255,210,95))
        for j,l in enumerate(E['hook']):
            p=min(1,max(.05,.4+(k-j*7)*.12))
            if k>=j*7:text(d,560+j*150-75*(len(E['hook'])-1),l,int(124*p),WT,12,R if j else DK)
        o.append(bgr(i))
    return o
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
V=hook();AU=[];S=[];CUT=[0]
for i,s in enumerate(E['scenes']):
    v,x,sb=scene(s,i);t0=len(V)/FPS;CUT.append(t0);V+=v;AU.append((x,t0));S+=[(t0+a,t0+b,t) for a,b,t in sb];print(round(t0,1),s['shot'],round(len(v)/FPS,1))
left=TOT*FPS-len(V);print('card seconds',round(left/FPS,2));CUT.append(len(V)/FPS)
if not 3.8*FPS<=left<=9*FPS:sys.exit('change the script so the card is 4-8 s')
V+=card(left)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','720x1280','-r','24','-i','-','-vf','scale=1080:1920:flags=lanczos','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p',T+'/v.mp4'],stdin=subprocess.PIPE)
for k,f in enumerate(V):
    for a,b,t in S:
        if a<=k/FPS<b:
            i=pil(f);d=ImageDraw.Draw(i);L=t.split('\n')
            for j,l in enumerate(L):text(d,1010+(j-(len(L)-1)/2)*74,l,int(54*min(1,.8+.05*(k-a*FPS))),WT,7)
            f=bgr(i);break
    p.stdin.write(np.ascontiguousarray(f).tobytes())
p.stdin.close();p.wait()
seed=sum(map(ord,''.join(E['hook'])));bt=60/(108+seed%4*5);tr=seed%5-2;m=np.zeros(SR*(TOT+2));hz=lambda q:440*2**((q+tr-69)/12)
def pl(f,t,g):
    n=int(.45*SR);x=np.arange(n)/SR;i=int(t*SR);s=(np.sin(2*np.pi*f*x)+.4*np.sin(4*np.pi*f*x)*np.exp(-9*x))*np.exp(-7*x)*np.minimum(1,x*400)
    if i+n<len(m):m[i:i+n]+=g*s
C=[[(60,64,67,72),(57,60,64,69),(65,69,72,77),(67,71,74,79)],[(60,64,67,72),(67,71,74,79),(57,60,64,69),(65,69,72,77)],[(65,69,72,77),(67,71,74,79),(60,64,67,72),(57,60,64,69)]][seed%3]
for b in range(int(TOT/bt)):
    c=C[(b//4)%4];pl(hz(c[0]-12),b*bt,.5 if b%2==0 else .25)
    for h,q in enumerate([(0,2),(3,1),(2,3),(1,2)][(b+seed)%4]):pl(hz(c[q]+12),(b+h/2)*bt,.22)
m=m[:SR*TOT];m[-SR:]*=np.linspace(1,0,SR);m/=abs(m).max();vo=np.zeros(SR*TOT);g=np.full(SR*TOT,.3);rg=np.random.default_rng(5)
for x,t0 in AU:
    i=int(t0*SR);x=x[:len(vo)-i];vo[i:i+len(x)]+=x;g[i:i+len(x)]=.085
for t0 in CUT[1:]:
    n=int(.22*SR);i=max(0,int(t0*SR)-n//2);w=np.convolve(rg.normal(size=n),np.ones(9)/9,'same')*np.hanning(n)*.16;vo[i:i+n]+=w[:len(vo)-i]
sf.write(T+'/m.wav',np.clip(vo+m*np.convolve(g,np.ones(8000)/8000,'same'),-.98,.98),SR)
subprocess.run(['ffmpeg','-v','error','-y','-i',T+'/v.mp4','-i',T+'/m.wav','-af','loudnorm=I=-14:TP=-1.5','-ar','44100','-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',OUT],check=True);print('ok',OUT)
