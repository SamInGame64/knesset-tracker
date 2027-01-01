"""Government data from the official open-data API into data/: who holds each ministry, MKs' formal questions, regulations."""
import json,re,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor
import time
B='https://knesset.gov.il/OdataV4/ParliamentInfo/'
def get(e,**q):
    u=B+e+'?'+urllib.parse.urlencode({'$'+k:v for k,v in q.items()},quote_via=urllib.parse.quote);o=[]
    while u:
        for a in range(3):
            try:d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=40));break
            except Exception:
                if a==2:raise
                time.sleep(1+a)
        o+=d['value'];u=d.get('@odata.nextLink')
        if u:assert urllib.parse.urlparse(u).hostname=='knesset.gov.il'
    return o
K=26
sv=lambda n,x:json.dump(x,open(f'data/{n}.json','w'),ensure_ascii=False)
ch=lambda l,k=15:[l[i:i+k] for i in range(0,len(l),k)]
if __name__=='__main__':
    with ThreadPoolExecutor(4) as x:
        J=dict(gov_positions=x.submit(get,'KNS_PersonToPosition',filter=f'KnessetNum eq {K} and GovMinistryID ne null'),
          ministries=x.submit(get,'KNS_GovMinistry',filter='IsActive eq true'),queries=x.submit(get,'KNS_Query',filter=f'KnessetNum eq {K}'),
          seclaw=x.submit(get,'KNS_SecondaryLaw',filter=f'KnessetNum eq {K}'))
        D={k:f.result() for k,f in J.items()};[sv(k,v) for k,v in D.items()]
        ids=sorted({p['PersonID'] for p in D['gov_positions']})
        sv('gov_people',[b for r in x.map(lambda c:get('KNS_Person',filter=' or '.join(f'Id eq {i}' for i in c)),ch(ids)) for b in r])
        sl=[s['Id'] for s in D['seclaw']]
        R=[b for r in x.map(lambda c:get('KNS_SecLawRegulator',filter=' or '.join(f'SecondaryLawID eq {i}' for i in c)),ch(sl)) for b in r];sv('seclaw_reg',R)
    print({k:len(v) for k,v in D.items()},'people',len(ids),'reg',len(R))
