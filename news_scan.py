"""Headlines naming each MK since the election, from Google News' public feed (English edition). Leads for content/news.json, not shown as they are. Usage: news_scan.py [days]"""
import json,os,sys,datetime as dt,urllib.request,urllib.parse,xml.etree.ElementTree as X,email.utils as U
from concurrent.futures import ThreadPoolExecutor
AFTER=(dt.date.today()-dt.timedelta(days=int(sys.argv[1]) if len(sys.argv)>1 else 3)).isoformat();os.makedirs('data/scan',exist_ok=True)
M=[m for m in json.load(open('app/tracker.json'))['mks'] if m['cur']]
def f(m):
    u='https://news.google.com/rss/search?'+urllib.parse.urlencode({'q':f'"{m["n"]}" Knesset after:{AFTER}','hl':'en-US','gl':'US','ceid':'US:en'})
    try:r=X.fromstring(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=25).read())
    except Exception as e:return m['id'],repr(e)
    return m['id'],sorted([[U.parsedate_to_datetime(i.findtext('pubDate')).strftime('%Y-%m-%d'),i.findtext('title'),i.findtext('source'),i.findtext('link')] for i in r.iter('item')],reverse=True)
with ThreadPoolExecutor(4) as x:R=dict(x.map(f,M))
json.dump(R,open('data/scan/news.json','w'),ensure_ascii=False)
n={m['id']:m['n'] for m in M};print('errors',[v for v in R.values() if isinstance(v,str)][:3]);seen=set()
for i,v in R.items():
    if isinstance(v,str):continue
    a=[h for h in v if h[1] not in seen and n[i].split()[-1].lower() in h[1].lower()][:3];seen|={h[1] for h in a}
    print(f"{n[i]} [{len(v)}]",*[f"{h[0][5:]} {h[1][:130]}" for h in a],sep=' | ')
