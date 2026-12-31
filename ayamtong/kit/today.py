"""python3 kit/today.py 2026-12-24 sheet.png  -> checks the ready episode, writes a 4-frame sheet, prints title and caption. Needs only ffmpeg."""
import sys,json,os,re,subprocess as sp
# If the owner pauses the shop again, put the reason here: it is printed and episodes that say the shop is open are refused. '' = normal.
# Opening moved from 30 Dec to Thursday 2026-12-31, 11.30 pagi (owner, 2026-12-30).
PAUSED=''
NOTE='''OWNER 2026-12-31 (newer than the task text): today is a TRIAL opening (buka percubaan), advance orders accepted from today on 010-364 9388, still looking for a steady fresh-chicken supplier. Never write a grand/official opening. Free soup with every purchase is confirmed for the trial opening on 31 Dec. The 2026-12-31 episode already says this: do not change it back.'''
print(NOTE+'\n')
if PAUSED:print(PAUSED+'\n')
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));d,o=sys.argv[1:3];b=f'{D}/ep{d}'
if not(os.path.exists(b+'.mp4') and os.path.exists(b+'.json')):sys.exit('MISSING '+d)
j=json.load(open(b+'.json'));c=j['caption'];bad=[]
t=float(sp.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',b+'.mp4'],capture_output=True,text=True).stdout)
if abs(t-45)>.1:bad.append(f'duration {t}')
v=sp.run(['ffmpeg','-i',b+'.mp4','-af','volumedetect','-vn','-f','null','-'],capture_output=True,text=True).stderr
if 'mean_volume' not in v or float(v.split('mean_volume:')[1].split()[0])<-30:bad.append('no sound')
for k in ['010-364 9388','RM59.90','RM35.90','TB655, Jalan James Power, 91000 Tawau','(Animasi dibuat dengan bantuan AI)','#AyamTong #Tawau #MakanTawau #TawauFood #SabahFood']:
    if k not in c:bad.append('caption lacks '+k)
L=json.dumps(j,ensure_ascii=False).lower()
if any(k in L for k in ['30 disember','tiga puluh disember']):bad.append('old opening date, it is 31 Disember')
if d>='2027-01-01' and any(k in L for k in ['percuma','31 disember','tiga puluh satu disember']):bad.append('opening text after 31 Dec')
if d=='2026-12-31' and '31 disember' not in L:bad.append('opening day episode lacks 31 Disember')
if any(k in json.dumps(j).lower() for k in ['halal','muslim','no pork','assalam']):bad.append('forbidden word')
if PAUSED and re.search(r'30 disember|tiga puluh disember|(?<!di)buka (hari ini|esok|pagi)|dibuka|dah buka|hari ni ayam tong buka|percuma|\d\.\d\d (pagi|petang|ptg)',json.dumps(j,ensure_ascii=False).lower()):bad.append('says the shop is open, but it is PAUSED')
I=[];
for s in (1.5,14,27,44):I+=['-ss',str(s),'-i',b+'.mp4']
sp.run(['ffmpeg','-v','error','-y']+I+['-filter_complex',''.join(f'[{i}:v]trim=end_frame=1,scale=270:-1[a{i}];' for i in range(4))+'[a0][a1][a2][a3]hstack=4','-frames:v','1',o],check=True)
print('PROBLEM '+'; '.join(bad) if bad else 'CHECK OK');print('TITLE:',j['title']);print('CAPTION:\n'+c)
n=sorted(f[2:12] for f in os.listdir(D) if f.startswith('ep20') and f.endswith('.json') and f[2:12]>d);print('\nREADY AFTER TODAY:',len(n),n[-1] if n else '')
