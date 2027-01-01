"""Open every page of the app in headless Chrome, at computer and phone width, and fail if any page breaks. Usage: python3 check_pages.py"""
import functools,html,http.server,json,os,re,shutil,subprocess as sp,sys,tempfile,threading
from concurrent.futures import ThreadPoolExecutor
CH=next((c for c in(os.environ.get('CHROME'),shutil.which('google-chrome'),shutil.which('chromium'),'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome') if c and os.path.exists(c)),None)
if not CH:sys.exit('PAGES NOT CHECKED: Chrome is not installed')
TEST=r"""
setTimeout(async()=>{const bad=[];let n=0;const er=[];try{
const ids=['news','bills','government','mks','promises','method','today','ahead',...Object.keys(C.topics).map(t=>'topic-'+t),...G.min.map(k=>'ministry-'+k.id),...T.votes.map(v=>'vote-'+v.id),...T.mks.map(x=>'mk-'+x.id),...C.bills.map(b=>'bill-'+b.id),...C.committees.map(c=>'committee-'+c.id),...BL.map(b=>b.href.slice(1))];
const seen=new Set(ids),q=[...seen];
while(q.length){const h=q.shift(),i=h.indexOf('-'),r=i<0?h:h.slice(0,i),id=i<0?'':h.slice(i+1);n++;try{const s=Object.hasOwn(P,r)&&P[r](id);if(!s){bad.push('missing page '+h);continue}
m.innerHTML=s;if(DRAW[r]&&m.querySelector('#list,#rec'))DRAW[r]();finish(r,id);const x=m.textContent;if(x.length<40||/undefined|NaN|\[object/.test(x))bad.push('odd text on '+h);if(!m.querySelector('footer'))bad.push('no footer on '+h);if(document.documentElement.scrollWidth>innerWidth+1)bad.push('too wide '+h)}catch(z){bad.push(h+': '+z.message)}
for(const a of m.querySelectorAll('a[href^="#"]')){const k=a.getAttribute('href').slice(1);if(!seen.has(k)){seen.add(k);q.push(k)}}}
for(const f of C.feed)try{if(/undefined/.test(item(f,1)))bad.push('odd news: '+f.h)}catch(z){bad.push('news: '+f.h+': '+z.message)}
// star one of everything and look at the Following window full, filtered and empty
const keep=[...fol],all=[T.mks.find(x=>x.news.length).id,...C.bills.map(b=>'bill-'+b.id),...C.committees.map(c=>'committee-'+c.id),...G.min.map(k=>'ministry-'+k.id),...Object.keys(C.topics).map(t=>'topic-'+t),'story-'+sid(C.feed[0])];
m.innerHTML=P.news();for(const k of ['',...all]){fol=new Set(all);fs.k=String(k);fs.n=999;drawF();const x=$('fw').textContent;if(x.length<60||/undefined|NaN|\[object/.test(x))bad.push('following window: '+k);if(!k&&$('fw').querySelectorAll('.fu').length<20)bad.push('following window has too little news');if(document.documentElement.scrollWidth>innerWidth+1)bad.push('following window too wide: '+k)}
fs.ed=true;fs.k='';drawF();if($('fw').querySelectorAll('.x').length!=all.length)bad.push('following window: edit list is wrong');fol=new Set;fs.ed=false;drawF();if(!$('fw').querySelector('.sug button'))bad.push('following window: empty view is wrong');fol=new Set(keep);
}catch(z){bad.push('test stopped: '+z.message)}
document.body.innerHTML='<pre id="result"></pre>';document.getElementById('result').textContent=JSON.stringify({n,w:innerWidth,bad})});
"""
def main():
    d=tempfile.mkdtemp();shutil.copytree('app',d+'/app');p=d+'/app/app.js';s=open(p).read();a='addEventListener(\'hashchange\',go);go();';assert s.count(a)==1
    open(p,'w').write(s.replace(a,a+TEST));i=d+'/app/index.html';t=open(i).read();open(i,'w').write(re.sub(r'<link[^>]*fonts\.googleapis[^>]*>','',t))
    # a 375px frame, because Chrome windows can't be that narrow
    open(d+'/app/phone.html','w').write('<!DOCTYPE html><iframe id="f" src="index.html" width="375" height="800"></iframe><script>const t=setInterval(()=>{const r=f.contentDocument&&f.contentDocument.getElementById("result");if(r){clearInterval(t);document.body.innerHTML="<pre id=result></pre>";result.textContent=r.textContent}},200)</script>')
    H=type('H',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None});S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=d+'/app'));threading.Thread(target=S.serve_forever,daemon=True).start()
    def one(page):
        o=sp.run([CH,'--headless=new','--disable-gpu','--no-sandbox','--no-first-run',f'--user-data-dir={d}/{page}-p','--window-size=1280,900','--virtual-time-budget=60000','--dump-dom',f'http://127.0.0.1:{S.server_port}/{page}'],capture_output=True,text=True,timeout=150).stdout
        r=re.search(r'<pre id="?result"?>(.*?)</pre>',o,re.S);return json.loads(html.unescape(r[1])) if r and r[1] else dict(n=0,w=page,bad=['the app did not load'])
    with ThreadPoolExecutor(2) as x:R=list(x.map(one,('index.html','phone.html')))
    S.shutdown();shutil.rmtree(d,ignore_errors=True);ok=all(not r['bad'] and r['n']>1000 for r in R)
    for r in R:print(f"{r['n']} pages at {r['w']} px, {len(r['bad'])} problems",*r['bad'][:15],sep='\n  ')
    print('PAGES PASSED' if ok else 'PAGES FAILED');return ok
if __name__=='__main__':sys.exit(0 if main() else 1)
