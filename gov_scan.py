"""Headlines for each minister and ministry since the government was sworn in, from Google News' public feed. Leads for content/news.json. Usage: gov_scan.py [days]"""
import json,os,sys,datetime as dt,urllib.request,urllib.parse,xml.etree.ElementTree as X,email.utils as U
from concurrent.futures import ThreadPoolExecutor
Q={'Eisenkot interior':'Eisenkot "interior minister" OR "religious services"','Yoram Cohen':'"Yoram Cohen" minister','Altschuler':'"Altschuler" education minister Israel','Farkash':'"Farkash-Hacohen" energy minister','Meridor':'"Shaul Meridor" economy minister','Shapira':'"Shira Shapira" minister','Ifergan':'"Ifergan" minister Israel science','Stern':'"Elazar Stern" agriculture','Gonen':'"Gonen" settlement minister Israel Tekuma','Ben-Horin':'"Ben-Horin" OR "Avisar" finance minister Israel','Terner':'"Terner" transportation minister Israel','Ginzburg':'"Ginzburg" health minister Israel','Liberman':'Liberman defense minister Israel','Forer':'"Forer" justice minister Israel','Kushnir':'"Kushnir" immigration minister Israel aliyah','Lapid':'Lapid foreign minister','Ben-Ari':'"Ben-Ari" tourism minister Israel','Tibon':'"Tibon" environmental protection minister','Golan':'"Yair Golan" national security OR internal security OR police minister','Lazimi':'"Lazimi" labor OR welfare minister','Kariv':'"Kariv" culture minister Israel','Rayten':'"Rayten" OR "Reiten" communications minister Israel','Goldknopf':'"Goldknopf" housing minister','Kushnir2':'"Alex Kushnir"','budget':'Israel 2027 state budget','Hamad Amar':'"Hamad Amar" deputy defense','Asher':'"Yaakov Asher" OR "Yakov Asher" deputy interior','Shefer':'"Nimrod Sheffer" OR "Nimrod Shefer" deputy','Abu Rokon':'"Abu Rokon" OR "Abu Rukun" deputy minister','cabinet':'Israel cabinet approves ministers Eisenkot government decision'}
AFTER=(dt.date.today()-dt.timedelta(days=int(sys.argv[1]) if len(sys.argv)>1 else 3)).isoformat();os.makedirs('data/scan',exist_ok=True)
def f(k):
    u='https://news.google.com/rss/search?'+urllib.parse.urlencode({'q':Q[k]+' after:'+AFTER,'hl':'en-US','gl':'US','ceid':'US:en'})
    try:r=X.fromstring(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=25).read())
    except Exception as e:return k,repr(e)
    return k,sorted([[U.parsedate_to_datetime(i.findtext('pubDate')).strftime('%Y-%m-%d'),i.findtext('title'),i.findtext('source'),i.findtext('link')] for i in r.iter('item')],reverse=True)
with ThreadPoolExecutor(4) as x:R=dict(x.map(f,Q))
json.dump(R,open('data/scan/gov.json','w'),ensure_ascii=False);seen=set()
for k,v in R.items():
    if isinstance(v,str):print(k,v);continue
    a=[h for h in v if h[1] not in seen][:14];seen|={h[1] for h in a};print('##',k,len(v));[print('  ',h[0][5:],h[1][:150]) for h in a]
