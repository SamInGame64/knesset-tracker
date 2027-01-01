"""Adds to the app: every submitted bill with an English title (app/bills.json), each moving bill's journey, committee desks, topics and short news (into app/content.json).
Run after write_content.py. Stops if a new bill title has no English entry in titles_en.json."""
import json,re,sys,collections,datetime as dt
J=lambda p:json.load(open(p))
C=J('app/content.json');T=J('app/tracker.json');ALL=J('data/all_bills.json');CAR=J('data/carried.json');TE=J('titles_en.json');TODAY=C['updated']
cl=lambda n:re.sub(r'\s+',' ',re.sub(r',?\s*התש[^\s,]*["״”]?[^\s]*$','',re.sub(r'^הצעת חוק[- ]?','',n.strip()))).strip(' ,')
src=open('write_content.py').read();BID=eval('dict'+re.search(r'^BID=dict(\(.*\))$',src,re.M)[1]);SL={i:k for k,v in BID.items() for i in v}
L=collections.defaultdict(list)
for q in J('data/all_initiators.json')+J('data/initiators.json')+J('data/carried_initiators.json'):
    if q['IsInitiator']:L[q['BillID']].append((q['Ordinal'],q['PersonID']))
L={k:[p for _,p in sorted(set(v))] for k,v in L.items()}
day=lambda x:x['StartDate'][:10]
PL={s['Id']:day(s) for s in J('data/plenum.json')};CS={s['Id']:s for s in J('data/committee_sessions.json')};CN={c['Id']:c for c in J('data/committees.json')};ST={s['Id']:s['Desc'] for s in J('data/status.json')}
P=collections.defaultdict(list);K=collections.defaultdict(list)
for i in J('data/plenum_items.json'):P[i['ItemID']].append((PL[i['PlenumSessionID']],ST.get(i['StatusID'],'')))
for i in J('data/committee_items.json'):
    s=CS[i['CommitteeSessionID']]
    if s['StatusDesc']!='מבוטלת':K[i['ItemID']].append((day(s),s['CommitteeID']))
# ---- all submitted bills
titles,ix,rows,miss=[],{},[],set()
for b in ALL:
    k=SL.get(b['Id']);n=cl(b['Name'])
    if k:continue                       # the bills that moved have their own full entry
    if n not in TE:miss.add(n);continue
    if n not in ix:ix[n]=len(titles);titles.append([TE[n][1],n,TE[n][0]])
    s={104:'w',177:'d'}.get(b['StatusID'])
    if not s or (s=='d' and b['PostponementReasonDesc']!='חה"כ המציע מונה לתפקיד בממשלה'):miss.add(f"STATUS {b['Id']} {b['StatusID']} {n}");continue
    rows.append([b['Id'],ix[n],s,min(d for d,_ in P[b['Id']]),L[b['Id']]])
if miss:sys.exit('Needs an English entry first:\n'+'\n'.join(sorted(miss)))
json.dump(dict(titles=titles,bills=rows),open('app/bills.json','w'),ensure_ascii=False,separators=(',',':'))
# ---- journeys. pos: 0 submitted, 1 first vote, 2 committee, 3 first reading, 4 committee again, 5 final votes, 6 law
TP=dict(pm='C',inquiry='C',police='P',hamas='A',tefillin='R',fund='M',ag='C',judges='C',media='O',arrests='S',muezzin='R',bodies='A',parking='T',kits='P',contracts='P',securit='M',smoking='M')
POS=dict(pm=2,police=2,hamas=2,tefillin=2,inquiry=2,arrests=1,muezzin=1,bodies=1,parking=3,kits=4,contracts=4,securit=4,smoking=4,fund=6,ag=6,judges=6,media=6)
STATE=dict(pm='stuck',police='stuck',hamas='stuck',tefillin='stuck',inquiry='stopped',arrests='stopped',muezzin='stopped',bodies='stopped',parking='moving',kits='moving',contracts='moving',securit='moving',smoking='moving',fund='law',ag='law',judges='law',media='law')
HOUSE=4308;DESK=dict(pm=HOUSE,police=HOUSE,hamas=HOUSE,tefillin=HOUSE,kits=4305)
NEXT=dict(pm=4305,police=4305);SP={4288:'Arrangements Committee'}
byid={b['Id']:b for b in ALL+CAR}
for b in C['bills']:
    k=b['id'];ids=BID[k];b['tp']=TP[k];b['gov']=byid[ids[0]]['SubTypeID']==53;b['spons']=b['spons'] or [p for i in ids for p in L.get(i,[])];b['pos']=POS[k];b['state']=STATE[k];b['ids']=ids;b['desk']=DESK.get(k)
    for i in ids:   # the hand-set stage must agree with the official status
        s=byid[i]['StatusID'];ok={118:6,141:3,106:2,120:4,175:4}.get(s,None);assert ok is None and s==177 or ok==POS[k],(k,i,s)
    ev=[]
    p=sorted({x for i in ids for x in P[i]});c=sorted({x for i in ids for x in K[i] if x[0]<=TODAY})
    f=lambda t:[d for d,s in p if t in s]
    if f('הונחה על שולחן הכנסת לדיון מוקדם'):ev.append([min(f('הונחה על שולחן הכנסת לדיון מוקדם')),'Reached the Knesset floor',None,1,0])
    pre=f('במליאה לדיון מוקדם');first=f('לקראת הקריאה הראשונה');fin=f('לקראת קריאה שלישית')
    if pre:ev.append([max(pre),'Rejected at the first vote' if POS[k]==1 else 'Passed the first vote',None,1,1])
    g1,g2=[],[]
    for d,q in c:
        if q in SP or q==HOUSE:continue          # scheduling and rule waivers, not work on the text
        (g2 if first and d>min(first) or (first and d==min(first)) else g1).append((d,q))
    for g,ps in((g1,2),(g2,4)):
        if g:
            q=g[0][1];n=T and next((x['n'] for x in C['committees'] if x['id']==q),None);ev.append([g[0][0],(n+' Committee' if n else 'A special committee set up for it'),g[-1][0],len({d for d,_ in g}),ps,q])
    if first and POS[k]!=3:ev.append([min(first),'Passed first reading',None,1,3])
    if k=='parking':ev.append([f('הונחה על שולחן הכנסת לקריאה ראשונה')[0],'Tabled for first reading',None,1,3])
    if any('רציפות' in s for _,s in p):ev.append([max(d for d,s in p if 'רציפות' in s),'Request to carry on from the last Knesset',None,1,4])
    vd=[v['d'] for v in T['votes'] if v['b']==k and v['k']=='Bill']
    if fin:ev.append([max([max(fin)]+vd),'Final votes, now law',None,1,6])
    ev.sort(key=lambda e:(e[4],e[0]));b['ev']=ev
    done=[d for d,_ in p if d<=TODAY]+[d for d,_ in c];b['last']=max(done+vd) if done else byid[ids[0]]['LastUpdatedDate'][:10]
    if k in('kits',):b['last']=byid[ids[0]]['LastUpdatedDate'][:10]
    # days since the last real step, for bills sitting in a committee
    if b['state']=='stuck':b['wait']=(dt.date.fromisoformat(TODAY)-dt.date.fromisoformat(max(pre))).days;b['since']=max(pre)
    b['nextc']=NEXT.get(k)
# ---- where bills got stuck in the last Knesset (108/113: being prepared in committee when it ended)
O=J('data/last_knesset.json');name={c['Id']:c['Name'].strip() for c in O['committees']};old=collections.Counter()
for x in O['bills']:
    if x['StatusID'] in(108,113):old[name.get(x['CommitteeID'],'')]+=1
law=collections.Counter(name.get(x['CommitteeID'],'') for x in O['bills'] if x['StatusID']==118)
now={c['Id']:c['Name'].strip() for c in J('data/committees.json')};AREA={4289:'S',4290:'M',4305:'C',4308:'',4317:'P',4296:'MTE',4314:'WL',4304:'H',4306:'D',4316:'BE',4321:'F',4310:''}
for c in C['committees']:
    n=now[c['id']];c['old']=[old.get(n,0),law.get(n,0)] if n in old or n in law else None;c['area']=AREA.get(c['id'],'')
C['lastk']=dict(total=len(O['bills']),law=sum(x['StatusID']==118 for x in O['bills']),stuck=sum(old.values()),first=sum(x['StatusID']==104 for x in O['bills']))
# ---- topics
C['topics']={'draft':'Drafting the ultra-Orthodox','arab':'Arab parties and the government','oct7':'The October 7 inquiry','courts':'Courts and judges','protest':'Protests and threats','unity':'Unity government talks','likud':"Netanyahu's hold on Likud",'security':'Iran, Syria and Qatar','gov':'Forming the government','seats':'Appointments and seats','religion':'Religion and state','media':'Media and online rows','money':'Money and prices'}
TAG=[('Pindrus trade blows','gov'),('Barkat defies','courts likud'),('bereaved families have','oct7'),('Old posts','media arab'),('War-damage','money'),('hand their seats','seats'),('loses, then wins','gov'),('through deception','draft'),('takes responsibility','oct7'),('Syrian buffer','security'),('Arrests after threats','protest'),('protest violence','protest'),('no-confidence','gov'),('deputy speakers','seats arab'),('Committees finally','seats arab'),('draft plan','draft'),('broadcasting law','media'),('1929','arab money'),('attorney general','courts'),('October 7 inquiry','oct7'),('Eisenkot replaces','gov'),('Tropper','gov arab'),('reservist clashes','arab'),('thrown out','media'),('muezzin','religion'),('refuseniks','draft')]
C['feed']=[x for x in C['feed'] if not x.get('s') and not x.get('g')]
for x in C['feed']:
    t=[v for k,v in TAG if k in x['h']];assert t,x['h'];x['tp']=t[0].split()
for x in J('data/briefs.json'):C['feed'].append(dict(d=x['d'],k='In brief',h=x['h'],b=[],why=None,mk=x['mk'],bill=None,com=None,vote=None,src=x['src'],clip=False,tp=[x['tp']],s=1))
C['feed']+=J('data/gov_feed.json')
# ---- news added by later refreshes: content/news.json, people by name
ID={m['n']:m['id'] for m in T['mks']};old={x['h'] for x in C['feed']};bad=[]
for x in J('content/news.json'):
    e=[f'unknown person {n}' for n in x.get('mk',[]) if n not in ID]+[f'unknown topic {t}' for t in x.get('tp',[]) if t not in C['topics']]+(['headline already used'] if x['h'] in old else [])
    if not re.fullmatch(r'20\d\d-\d\d-\d\d',x['d']) or x['d']>TODAY:e.append('bad date')
    if not x.get('src') or any(not u.startswith('https://') for _,u in x['src']):e.append('needs an https source')
    if e:bad.append(x['h'][:60]+': '+', '.join(e));continue
    old.add(x['h']);b=x.get('b',[])
    y=dict(d=x['d'],k=x['k'] if b else 'In brief',h=x['h'],b=b,why=x.get('why'),mk=[ID[n] for n in x.get('mk',[])],bill=x.get('bill'),com=x.get('com'),vote=x.get('vote'),src=x['src'],clip=False,tp=x.get('tp',[]),g=1)
    if not b:y['s']=1;y['t']=1   # t: a full headline, shown as it is and not as "Name: ..."
    if x.get('mn'):y['mn']=x['mn']
    C['feed'].append(y)
if bad:sys.exit('Fix content/news.json:\n'+'\n'.join(bad))
C['feed'].sort(key=lambda x:(x['d'],not x.get('s'),not x.get('g')),reverse=True)
C['tbill']={'courts':['ag','judges'],'oct7':['inquiry'],'draft':['arrests'],'media':['media'],'religion':['muezzin','tefillin'],'arab':['hamas'],'likud':['pm'],'protest':['police'],'money':['fund','parking','securit','smoking']}
json.dump(C,open('app/content.json','w'),ensure_ascii=False,separators=(',',':'))
print('bills',len(rows),'titles',len(titles),'lastk',C['lastk'],{c['n']:c['old'] for c in C['committees']})
for b in C['bills']:print(b['id'],b['pos'],b['state'],b.get('wait'),b['last'],b['ev'])
