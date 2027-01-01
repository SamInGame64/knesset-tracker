"""Every bill of the last Knesset (id, name, status, committee), to show where bills got stuck. That Knesset is over, so run once."""
import json,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor
B='https://knesset.gov.il/OdataV4/ParliamentInfo/'
def g(p):
    for a in range(3):
        try:return json.load(urllib.request.urlopen(urllib.request.Request(B+urllib.parse.quote(p,safe='?$=&/(),'),headers={'User-Agent':'Mozilla/5.0'}),timeout=40))
        except Exception:
            if a==2:raise
n=g('KNS_Bill?$filter=KnessetNum eq 25&$count=true&$top=1&$select=Id')['@odata.count']
with ThreadPoolExecutor(4) as x:
    r=[b for p in x.map(lambda s:g(f'KNS_Bill?$filter=KnessetNum eq 25&$orderby=Id&$select=Id,StatusID,CommitteeID,SubTypeID,LastUpdatedDate&$top=100&$skip={s}')['value'],range(0,n,100)) for b in p]
c=[b for s in range(0,1000,100) for b in g(f'KNS_Committee?$filter=KnessetNum eq 25&$orderby=Id&$select=Id,Name,CommitteeTypeDesc,ParentCommitteeID&$top=100&$skip={s}')['value']]
assert len({b['Id'] for b in r})==n,(len(r),n)
json.dump(dict(bills=r,committees=c),open('data/last_knesset.json','w'),ensure_ascii=False);print(n,len(c))
