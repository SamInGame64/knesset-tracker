"""Portraits for people who have left the Knesset (mostly ministers): look up unused site ids and match by official name."""
import json,re,subprocess,urllib.request,os
from concurrent.futures import ThreadPoolExecutor
get=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read()
norm=lambda n:set(re.sub(r'[^א-ת ]','',(n or '').replace('-',' ')).split())
people={p['Id']:p['FirstName']+' '+p['LastName'] for p in json.load(open('data/people.json'))}
used={m['MkID'] for m in json.load(open('data/mk_site.json'))};code={c['KnsID']:c['SiteId'] for c in json.load(open('data/mk_codes.json'))}
want={i:n for i,n in people.items() if not os.path.exists(f'portraits/{i}.jpg')}
ids={code[i] for i in want if i in code}|{i for i in range(1085,1196) if i not in used}
def look(i):
    try:
        d=json.loads(get(f'https://knesset.gov.il/WebSiteApi/knessetapi/MKs/GetMkDetailsHeader?mkId={i}&languageKey=he'));return i,d.get('Name'),d.get('MkImage') or d.get('LobbyImage')
    except Exception:return i,None,None
with ThreadPoolExecutor(4) as x:R=[r for r in x.map(look,ids) if r[1]]
for i,n in want.items():
    c=[r for r in R if norm(r[1])<=norm(n) or norm(n)<=norm(r[1])]
    if len(c)!=1 or not c[0][2]:print('none',n,c);continue
    b=get(c[0][2]);raw=f'data/photos/{i}.img';open(raw,'wb').write(b)
    r=subprocess.run(['sips','-s','format','jpeg','-s','formatOptions','75','--resampleHeight','360',raw,'--out',f'portraits/{i}.jpg'],capture_output=True);print('ok' if r.returncode==0 else 'fail',i,n,c[0][:2])
