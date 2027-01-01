"""Refresh everything. Usage: python3 refresh.py pull | build | check | all
pull  = official data into data/ (and recent headlines into data/scan/, as leads)
build = rebuild app/*.json; lists everything that still needs English, in one go
check = compare the result with the last committed version and refuse anything that looks wrong"""
import json,re,subprocess as sp,sys
from concurrent.futures import ThreadPoolExecutor
def run(*cmds):
    o='';ok=True
    for c in cmds:
        r=sp.run([sys.executable,*c.split()],capture_output=True,text=True);o+=r.stdout[-6000:]+r.stderr[-3000:]
        if r.returncode:ok=False;break
    return ok,o
def pull():
    jobs={'bills, votes, people':['pull_all.py'],'government and questions':['pull_gov.py','pull_questions.py'],'MK headlines':['news_scan.py'],'ministry headlines':['gov_scan.py']}
    with ThreadPoolExecutor(4) as x:R=dict(zip(jobs,x.map(lambda j:run(*j),jobs.values())))
    for k,(ok,o) in R.items():print('OK  ' if ok else 'FAIL',k,'' if ok else '\n'+o[-1500:])
    need=all(R[k][0] for k in list(jobs)[:2]);print('Official data:','complete' if need else 'FAILED, do not build');return need
def build():
    bad=[]
    for s in('compute.py','write_content.py','build_bills.py','write_questions.py','write_gov.py'):   # carry on after a failure so every gap shows at once
        ok,o=run(s);print('OK  ' if ok else 'FAIL',s)
        if not ok:bad.append(s);print(o[-5000:])
    return not bad
def check():
    E=[];new=lambda n:json.load(open(f'app/{n}.json'))
    def old(n):
        r=sp.run(['git','show',f'HEAD:app/{n}.json'],capture_output=True,text=True);return json.loads(r.stdout) if r.returncode==0 else None
    T,C,B,G=map(new,('tracker','content','bills','gov'));oT,oC,oB,oG=map(old,('tracker','content','bills','gov'));ids={m['id'] for m in T['mks']}
    def ck(ok,t):
        if not ok:E.append(t)
    n=sum(m['cur'] for m in T['mks']);ck(118<=n<=120,f'{n} sitting MKs')
    ck(len(G['min'])==24 or oG and len(G['min'])==len(oG['min']),'number of ministries changed');ck(all(k['min'] for k in G['min']),'a ministry has no minister')
    if oT:
        ck({v['id'] for v in oT['votes']}<={v['id'] for v in T['votes']},'votes disappeared');ck(len(B['bills'])>=.97*len(oB['bills']),f"bills fell from {len(oB['bills'])} to {len(B['bills'])}")
        gone={x['h'] for x in oC['feed']}-{x['h'] for x in C['feed']};ck(not gone,f'news disappeared: {list(gone)[:3]}');ck({q['he'] for q in oG['q']}<={q['he'] for q in G['q']},'questions disappeared')
        was={m['id']:m for m in oT['mks']}
        for m in T['mks']:
            o=was.get(m['id'])
            if o:ck(m['ke']>=o['ke'] and m['kn']>=o['kn'],f"{m['n']}: attendance went backwards")
    ck(len(B['titles'])==len(G['sub']),'ministry sorting is out of step with the bills')
    for v in T['votes']:ck(0<=v['f']+v['a']+v['n']+v['p']<=120,f"vote {v['id']} has too many voters")
    for x in C['feed']:
        ck(not x.get('s') or x.get('t') or x['mk'],f"short item names nobody and would break its page: {x['h']}")
        ck(set(x['tp'])<=set(C['topics']) and set(x.get('mn') or [])<={k['id'] for k in G['min']},f"unknown topic or ministry: {x['h']}")
        ck(set(x['mk'])<=ids,f"unknown person in: {x['h']}");ck(x['src'] and all(u.startswith('http') for _,u in x['src']),f"no source: {x['h']}");ck(x['d']<=C['updated'],f"future news: {x['h']}")
    heb=re.compile('[\u0590-\u05ff]')
    def walk(o,p=''):   # Hebrew may only appear in the original titles and in credits
        if isinstance(o,dict):
            for k,v in o.items():
                if k not in('he','src','cr'):walk(v,p+'.'+k)
        elif isinstance(o,list):[walk(v,p) for v in o]
        elif isinstance(o,str) and heb.search(o):E.append(f'Hebrew text in {p}: {o[:60]}')
    walk(dict(votes=T['votes'],names=[m['n'] for m in T['mks']],feed=C['feed'],ahead=C['ahead'],titles=[t[0] for t in B['titles']],gov=G))
    r=sp.run(['node','--check','app/app.js'],capture_output=True,text=True);ck(r.returncode==0,'app.js does not parse')
    if oT:print(f"Votes {len(oT['votes'])} -> {len(T['votes'])}, bills {len(oB['bills'])} -> {len(B['bills'])}, news {len(oC['feed'])} -> {len(C['feed'])}, questions {len(oG['q'])} -> {len(G['q'])}, coming up {len(oC['ahead'])} -> {len(C['ahead'])}")
    print('CHECK PASSED' if not E else 'CHECK FAILED\n'+'\n'.join(E[:40]));return not E
if __name__=='__main__':
    w=sys.argv[1] if len(sys.argv)>1 else 'all';F=dict(pull=pull,build=build,check=check)
    sys.exit(0 if all(F[s]() for s in (F if w=='all' else [w])) else 1)
