"""Pull the whole current Knesset from the official open-data API into data/. Vote rolls are cached, so reruns only fetch new or recently updated votes."""
import json,os,urllib.request,urllib.parse,time
from concurrent.futures import ThreadPoolExecutor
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
os.makedirs('data/rolls',exist_ok=True)
sv=lambda n,x:json.dump(x,open(f'data/{n}.json','w'),ensure_ascii=False)
cur=get('KNS_KnessetDates',filter='IsCurrent eq true')[0];K=cur['KnessetNum'];S=cur['PlenumStart'][:10]
with ThreadPoolExecutor(4) as x:   # small cap: be polite to the server
    J=dict(positions=x.submit(get,'KNS_PersonToPosition',filter=f'KnessetNum eq {K}'),position_names=x.submit(get,'KNS_Position'),status=x.submit(get,'KNS_Status'),
      votes=x.submit(get,'KNS_PlenumVote',filter=f'VoteDateTime ge {S}T00:00:00Z',orderby='VoteDateTime'),
      committees=x.submit(get,'KNS_Committee',filter=f'KnessetNum eq {K}'),
      committee_sessions=x.submit(get,'KNS_CommitteeSession',filter=f'KnessetNum eq {K}',orderby='StartDate'),
      plenum=x.submit(get,'KNS_PlenumSession',filter=f'KnessetNum eq {K}',orderby='StartDate'))
    J['all_bills']=x.submit(get,'KNS_Bill',filter=f'KnessetNum eq {K}');J['all_initiators']=x.submit(get,'KNS_BillInitiator',filter=f'KNS_Bill/KnessetNum eq {K}')
    D={k:f.result() for k,f in J.items()}
    for k,v in D.items():sv(k,v)
    def roll(v):
        p=f"data/rolls/{v['Id']}.json"
        if os.path.exists(p):
            c=json.load(open(p))
            if c['upd']==v['LastUpdatedDate'] and c['r']:return 0
        json.dump({'upd':v['LastUpdatedDate'],'r':[[r['MkId'],r['ResultCode'],r['ResultDesc']] for r in get('KNS_PlenumVoteResult',filter=f"VoteID eq {v['Id']}")]},open(p,'w'),ensure_ascii=False);return 1
    n=sum(x.map(roll,D['votes']))
    ch=lambda l,k=15:[l[i:i+k] for i in range(0,len(l),k)]
    items=sorted({v['ItemID'] for v in D['votes'] if v['ItemID']})
    bills=[b for r in x.map(lambda c:get('KNS_Bill',filter=' or '.join(f'Id eq {i}' for i in c)),ch(items)) for b in r];sv('voted_bills',bills)
    sv('initiators',[b for r in x.map(lambda c:get('KNS_BillInitiator',filter=' or '.join(f'BillID eq {i}' for i in c)),ch([b['Id'] for b in bills])) for b in r])
    ids=sorted({p['PersonID'] for p in D['positions']})
    sv('people',[b for r in x.map(lambda c:get('KNS_Person',filter=' or '.join(f'Id eq {i}' for i in c)),ch(ids)) for b in r])
    cs=[c['Id'] for c in D['committee_sessions']]
    sv('committee_items',[b for r in x.map(lambda c:get('KNS_CmtSessionItem',filter=' or '.join(f'CommitteeSessionID eq {i}' for i in c)),ch(cs,20)) for b in r])
    sv('plenum_items',[b for r in x.map(lambda s:get('KNS_PlmSessionItem',filter=f"PlenumSessionID eq {s['Id']}"),D['plenum']) for b in r])
    known={b['Id'] for b in D['all_bills']};old=sorted({i['ItemID'] for n in('committee_items','plenum_items') for i in json.load(open(f'data/{n}.json')) if i['ItemID'] and i['ItemID'] not in known and ('הצעת חוק' in (i.get('Name') or ''))})
    sv('carried',[b for r in x.map(lambda c:get('KNS_Bill',filter=' or '.join(f'Id eq {i}' for i in c)),ch(old)) for b in r])
old=[b['Id'] for b in json.load(open('data/carried.json'))];sv('carried_initiators',[b for c in [old[i:i+15] for i in range(0,len(old),15)] for b in get('KNS_BillInitiator',filter=' or '.join(f'BillID eq {i}' for i in c))])
print({k:len(v) for k,v in D.items()},'new rolls',n,'bills',len(bills),'people',len(ids))
