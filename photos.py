"""Fetch official Knesset portraits for MKs that don't have one yet, resized for the app."""
import json,os,re,subprocess,urllib.request
from concurrent.futures import ThreadPoolExecutor
get=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read()
os.makedirs('data/photos',exist_ok=True);os.makedirs('portraits',exist_ok=True)
M=json.loads(get('https://knesset.gov.il/WebSiteApi/knessetapi/MKs/GetMks?languageKey=en'))['Mks']
json.dump([{k:x[k] for k in ('MkID', 'LastName', 'FirstName', 'FullName', 'imgPath', 'faction_id', 'faction_name', 'FK_MKStatus', 'Knesset')} for x in M],open('data/mk_site.json','w'),ensure_ascii=False)   # leave out family details and phone numbers, which the app doesn't use
people={p['Id']:p['FirstName']+' '+p['LastName'] for p in json.load(open('data/people.json'))}
norm=lambda n:re.sub(r'[^א-ת ]','',n.replace('-',' ')).split()
site={}
for i,n in people.items():
    # match on the official Hebrew name: every word of the shorter form must appear in the longer one
    c=[m for m in M if set(norm(n))<=set(norm(m['FullName'])) or set(norm(m['FullName']))<=set(norm(n))]
    if len(c)==1:site[i]=c[0]
def one(i):
    out=f'portraits/{i}.jpg'
    if os.path.exists(out):return i,'have'
    m=site.get(i);u=m and m['imgPath']
    if not u or not u.startswith('https://fs.knesset.gov.il/'):return i,'no image'
    raw=f'data/photos/{i}'+('.png' if '.png' in u else '.jpg')
    b=get(u);
    if b[:4]!=b'\x89PNG' and b[:2]!=b'\xff\xd8':return i,'not an image'
    open(raw,'wb').write(b)
    r=subprocess.run(['sips','-s','format','jpeg','-s','formatOptions','75','--resampleHeight','360',raw,'--out',out],capture_output=True)
    return i,'ok' if r.returncode==0 else 'convert failed'
with ThreadPoolExecutor(4) as x:R=list(x.map(one,people))
from collections import Counter;print(Counter(r[1] for r in R),[(people[i],s) for i,s in R if s not in('ok','have')])
ids=[m['MkID'] for m in site.values()];print('duplicates',len(ids)-len(set(ids)),'unmatched on site',[m['FullName'] for m in M if m['MkID'] not in ids])
