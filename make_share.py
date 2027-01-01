"""Makes the link-preview picture (app/share.jpg) and the icons from the current chamber. Needs Google Chrome and Pillow.
Usage: python3 make_share.py [output folder] [dark|light]"""
import subprocess as sp,sys,os,re,math,html,tempfile,threading,functools,http.server
from PIL import Image
OUT=sys.argv[1] if len(sys.argv)>1 else 'app';MODE=sys.argv[2] if len(sys.argv)>2 else 'dark'
CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';T=tempfile.mkdtemp()
H=type('H',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda*a:None})
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='app'));threading.Thread(target=srv.serve_forever,daemon=True).start()
def chrome(*a):return sp.run([CH,'--headless=new','--disable-gpu','--no-first-run','--user-data-dir='+T+'/p','--hide-scrollbars','--virtual-time-budget=8000',*a],capture_output=True,text=True,timeout=60).stdout
dom=chrome('--window-size=1280,1000','--dump-dom',f'http://127.0.0.1:{srv.server_port}/index.html#mks')
ring=dom[dom.index('id="ring"'):dom.index('id="mid"')]
seats=[(re.search(r'--c:\s*(#\w+)',b)[1],re.search(r'src="([^"]+)"',b)[1]) for b in ring.split('<button')[1:]]
assert len(seats)==120,len(seats)
R=[572,511,450,389,328];n=[round(120*r/sum(R)) for r in R];n[0]+=120-sum(n)
pos=sorted(((i/(k-1),r) for r,k in zip(R,n) for i in range(k)),key=lambda p:(p[0],p[1]))
faces=''.join(f'<i style="left:{600-r*math.cos(t*math.pi):.1f}px;top:{601-r*math.sin(t*math.pi):.1f}px;--c:{c}"><img src="{s}"></i>' for (t,r),(c,s) in zip(pos,seats))
bg,ink,dim,ringc=('radial-gradient(circle at 50% 100%,#2a3a86 0,#171c38 48%,#0d0f16 100%)','#fff','#c3ccff','color-mix(in srgb,var(--c) 72%,#fff)') if MODE=='dark' else ('linear-gradient(#fff,#eceef5)','#101216','#2438c9','var(--c)')
FONT='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@700;800&display=block">'
def shot(name,body,w,h):
    open(T+'/a.html','w').write('<!DOCTYPE html><meta charset="utf-8">'+FONT+body);chrome(f'--window-size={w},{h}','--force-device-scale-factor=2',f'--screenshot={T}/a.png','file://'+T+'/a.html')
    return Image.open(T+'/a.png').convert('RGB').resize((w,h),Image.LANCZOS)
im=shot('share',f'''<style>*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;overflow:hidden;position:relative;background:{bg};font-family:"Schibsted Grotesk"}}
i{{position:absolute;width:53px;height:53px;margin:-26.5px;border-radius:50%;background:{ringc};padding:3.5px}}img{{display:block;width:100%;height:100%;border-radius:50%;object-fit:cover;object-position:50% 15%}}
div{{position:absolute;left:0;right:0;bottom:22px;text-align:center;color:{ink};font-weight:800;font-size:94px;line-height:.95;letter-spacing:-.045em}}p{{font-size:46px;letter-spacing:-.02em;line-height:1;margin-top:22px;color:{dim};font-weight:700}}</style>{faces}<div>What are<br>they up to?<p>Knesset Tracker</p></div>''',1200,630)
im.save(f'{OUT}/share.jpg',quality=84,optimize=True,progressive=True)
# icon: a small chamber in the three sides' colours
dots='';
for r,k in((38,7),(17,3)):
    for i in range(k):
        a=math.pi*i/(k-1);x=i/(k-1);dots+=f'<circle cx="{50-r*math.cos(a):.1f}" cy="{67-r*math.sin(a):.1f}" r="8.600" fill="{"#6f9dff" if x<.4 else "#fff" if x<.6 else "#ff8069"}"/>'
svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" {}fill="#171c38"/>'+dots+'</svg>'
open(OUT+'/icon.svg','w').write(svg.format('rx="22" '))
shot('icon','<style>*{margin:0}svg{display:block;width:512px;height:512px}</style>'+svg.format(''),512,512).resize((180,180),Image.LANCZOS).save(OUT+'/icon.png',optimize=True)
