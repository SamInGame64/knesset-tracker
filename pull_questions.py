"""Full wording of MKs' questions, and the plenum transcripts for the days they were answered."""
import json,urllib.request,urllib.parse,re,zipfile,io,os
from xml.etree import ElementTree as X
from concurrent.futures import ThreadPoolExecutor
B='https://knesset.gov.il/OdataV4/ParliamentInfo/'
def raw(u):return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read()
def g(u):
    r=json.loads(raw(B+u));return r if isinstance(r,list) else r['value']
def text(b):
    W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
    r=X.fromstring(zipfile.ZipFile(io.BytesIO(b)).read('word/document.xml'))
    return '\n'.join(t for p in r.iter(W+'p') if (t:=''.join(x.text or '' for x in p.iter(W+'t')).strip()))
Q=json.load(open('data/queries.json'))
def docs(q):return g('KNS_DocumentQuery?'+urllib.parse.urlencode({'$filter':f"QueryID eq {q['Id']}"}))
def one(q):
    o=[]
    for d in docs(q):
        d={k.lower():v for k,v in d.items()}
        if d['filepath'].endswith('.docx'):o.append([d['grouptypedesc'],d['filepath'].replace('.docx','.pdf'),text(raw(d['filepath']))])
    return str(q['Id']),o
if __name__=='__main__':
    with ThreadPoolExecutor(4) as x:R=dict(x.map(one,Q))
    json.dump(R,open('data/question_texts.json','w'),ensure_ascii=False,indent=1)
    for q in Q:print('\n#####',q['Id'],q['StatusID'],[a[0] for a in R[str(q['Id'])]]);[print(a[2]) for a in R[str(q['Id'])]]
