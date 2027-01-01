"""Turn data/ into app/tracker.json: English names, attendance, rebellions, promise checks, committee seats."""
import json,collections,sys,os,base64
L=lambda n:json.load(open(f'data/{n}.json'));J=lambda n:json.load(open(n))
nm=J('names.json');VE=J('votes_en.json');PR=J('promises.json');P=L('positions');miss=[]
person={}
for p in L('people'):
    h=p['FirstName']+' '+p['LastName']
    if h not in nm['mks']:miss.append('MK '+h)
    person[p['Id']]=(nm['mks'].get(h,h),h)
def party(h):
    for k,v in nm['parties'].items():
        if h.startswith(k):return v
    miss.append('PARTY '+h);return h
D=lambda x:(x or '9999')[:10]
seat=collections.defaultdict(list)
for p in P:
    if p['PositionID']==54:seat[p['PersonID']].append((D(p['StartDate']),D(p['FinishDate']),party(p['FactionName'])))
def at(i,d,strict=False):
    for s,f,x in sorted(seat[i],reverse=True):
        if (s<d<f) if strict else (s<=d<=f):return x
# The Knesset register still lists everyone elected on Together under that name. Press reports say the list split on 5 December,
# so from then on people are grouped by the party they actually sit with. `at` stays the official list, used for whose campaign promise it was.
SPLIT='2026-12-05';AFF={}
for i in(30927,30693,30928,30990,30924,30925,31005,31006):AFF[i]='Yashar'
for i in(23594,30102,30686,30691,30926,30854,30776):AFF[i]='Yesh Atid'
AFF[23511]='Bennett 2026'
def aff(i,d):
    x=at(i,d);return AFF[i] if x=='Together' and d>=SPLIT else x
C={'בעד':'f','נגד':'a','נמנע':'n','נוכח':'p'}
V=sorted({v['Id']:v for v in L('votes')}.values(),key=lambda v:(v['VoteDateTime'],v['Id']))
def amend(v):
    s=(v['VoteTitle'] or '')+(v['VoteSubject'] or '')+(v['ForOptionDesc'] or '');return 'הסתייגות' in s or 'קריאה שנייה' in s
S0=min(D(p['StartDate']) for p in P if p['PositionID']==54)
mk={i:dict(v={},miss=[],out=[],reb=[],kn=0,ke=0,an=0,ae=0,ar=0) for i in seat};out=[]
for v in V:
    r={x[0]:C[x[2]] for x in json.load(open(f"data/rolls/{v['Id']}.json"))['r'] if x[2] in C}
    if not r:continue
    d=D(v['VoteDateTime']);A=amend(v);vid=str(v['Id'])
    if not A and vid not in VE:miss.append(f"VOTE {vid} {d} {v['VoteTitle']}");continue
    sit=[i for i in seat if at(i,d)];size=collections.Counter(aff(i,d) for i in sit);here=collections.Counter(aff(i,d) for i in r if at(i,d))
    pc=collections.defaultdict(collections.Counter)
    for i,c in r.items():pc[aff(i,d)][c]+=1
    nc=not A and VE[vid][1]=='No confidence'
    for i in sit:
        m=mk[i];pt=aff(i,d)
        # a vote counts towards attendance only if at least half the MK's party took part (one-person parties: half the house)
        turn=len(r)/len(sit) if size[pt]==1 else here[pt]/size[pt]
        if i in r:
            m['an' if A else 'kn']+=1;m['ae' if A else 'ke']+=1;c=r[i];o={'f':'a','a':'f'}.get(c)
            broke=bool(o) and pc[pt][o]>pc[pt][c]
            if nc and c=='f' and here[pt]/size[pt]<.25 and size[pt]>1:broke=True
            if A:m['ar']+=broke
            else:
                m['v'][vid]=c
                if broke:m['reb'].append(vid)
        elif turn>=.5 and (d==S0 or at(i,d,True)):
            m['ae' if A else 'ke']+=1
            if not A:m['miss'].append(vid)
        elif not A and at(i,d):m['out'].append(vid)  # their party mostly stayed away, so it isn't an absence
    if not A:
        t=collections.Counter(r.values());e=VE[vid];res='passed' if (t['f']>=61 if nc else t['f']>t['a']) else 'failed'
        if vid=='46731':res='failed'
        out.append(dict(id=vid,d=d,t=e[0],k=e[1],b=e[2],f=t['f'],a=t['a'],n=t['n'],p=t['p'],r=res,he=v['VoteTitle'],nc=nc,by={k:[x['f'],x['a'],x['n']+x['p'],size[k]] for k,x in pc.items() if k}|{k:[0,0,0,n] for k,n in size.items() if k not in pc}))
JOB={'ראש הממשלה':'Prime Minister'}
MIN={"משרד הפנים":"interior","המשרד לשירותי דת":"religious services","משרד החינוך":"education","משרד האנרגיה והתשתיות":"energy","משרד הכלכלה והתעשייה":"economy","משרד המורשת, החוסן הלאומי והלכידות החברתית":"heritage and social cohesion","משרד החדשנות, המדע והטכנולוגיה":"science and innovation","משרד החקלאות וביטחון המזון":"agriculture","משרד המנהלות וההתיישבות":"settlement","משרד האוצר":"finance","משרד התחבורה והבטיחות בדרכים":"transport","משרד הבריאות":"health","משרד הביטחון":"defense","משרד המשפטים":"justice","משרד העלייה, הקליטה והתפוצות":"immigration and diaspora","משרד החוץ":"foreign","משרד התיירות":"tourism","השרה המקשרת בין הממשלה לכנסת":None,"המשרד להגנת הסביבה":"environment","המשרד לביטחון פנים":"public security","משרד העבודה והרווחה":"labor and welfare","משרד התרבות והספורט":"culture and sport","משרד התקשורת":"communications","משרד הבינוי והשיכון":"housing","משרד ראש הממשלה":"PMO"}
jobs=collections.defaultdict(list)
for p in P:
    if not p['IsCurrent']:continue
    i,q,g=p['PersonID'],p['PositionID'],p['GovMinistryName'];j=None
    if q==45:j='Prime Minister'
    elif q==50:j='Deputy Prime Minister'
    elif q==51:j='Acting Prime Minister'
    elif q==122:j='Speaker of the Knesset'
    elif q==131:j='Leader of the Opposition'
    elif q in(70,71):j='Deputy speaker'
    elif q==48:j='Party whip'
    elif g:
        if g not in MIN:miss.append('MINISTRY '+g);continue
        if MIN[g] and MIN[g]!='PMO':j=(MIN[g]+' minister').capitalize() if q in(39,57) else 'Deputy '+MIN[g]+' minister'
        elif MIN[g]=='PMO' and q not in(39,57):j="Deputy minister, Prime Minister's Office"
    if j and j not in jobs[i]:jobs[i].append(j)
seats=collections.defaultdict(dict)
for p in P:
    if p['CommitteeID'] and p['IsCurrent'] and p['PositionID'] in(41,42,66,67):
        role={41:'Chair',67:'Substitute'}.get(p['PositionID'],'Member');old=seats[p['CommitteeID']].get(p['PersonID'])
        if old!='Chair' and not(old=='Member' and role=='Substitute'):seats[p['CommitteeID']][p['PersonID']]=role
OPP={'Likud','Shas','Religious Zionist Party','Otzma Yehudit','Zehut'};OUT={"Ra'am",'Joint List'}
SIDE={23511:'opp',563:'opp',30954:'opp'}  # broke from their lists and voted against the government
LEAD,SIG=collections.Counter(),collections.Counter()
for q in L('all_initiators'):
    if q['IsInitiator']:SIG[q['PersonID']]+=1;LEAD[q['PersonID']]+=q['Ordinal']==1
# portraits travel in 8 bundles of base64 images; a page only downloads the bundles it shows
NEWF={int(i) for i in json.load(open('data/photo_credits.json'))}   # Commons photos go last, so the older bundles barely change
FACE=sorted((int(f[:-4]) for f in os.listdir('portraits') if f.endswith('.jpg')),key=lambda i:(i in NEWF,i));PACK={i:k%8+1 for k,i in enumerate(FACE)}
for k in range(1,9):json.dump({i:base64.b64encode(open(f'portraits/{i}.jpg','rb').read()).decode() for i in FACE if PACK[i]==k},open(f'app/faces-{k}.json','w'))
M=[]
for i,m in mk.items():
    s=sorted(seat[i]);pt=aff(i,min(s[-1][1],'2099-01-01')) if s[-1][1][:4]!='9999' else (AFF.get(i,s[-1][2]) if s[-1][2]=='Together' else s[-1][2]);was=s[-1][2] if s[-1][2]!=pt else None;cur=s[-1][1]=='9999-12-31' or s[-1][1]=='9999'
    pr=[]
    for q in PR:
        for vid,want in q['votes'].items():
            d=next(o['d'] for o in out if o['id']==vid);w=at(i,d)
            if w not in q['by']:continue
            c=m['v'].get(vid)
            if c is None:
                if vid in m['miss']:pr.append([q['id'],vid,'missed'])
                continue
            if q.get('person') and q['person']!=i:continue   # a leader's own words are only held against that leader
            ok=(c=='f')==(want=='for') if c in 'fa' else None
            st='kept' if ok else 'missed' if ok is None else 'broken' if q.get('person')==i and not q.get('disputed') else 'disputed'
            if q['id']=='likuddraft' and st=='kept':continue
            pr.append([q['id'],vid,st])
    M.append(dict(id=i,n=person[i][0],he=person[i][1],p=pt,side=SIDE.get(i,'opp' if pt in OPP else 'out' if pt in OUT else 'gov'),cur=cur,since=s[0][0],was=was if s[0][0]<SPLIT else None,bills=[LEAD[i],SIG[i]],img=PACK.get(i,0),until=None if cur else s[-1][1],jobs=jobs[i],
      com=[[c,r[i]] for c,r in seats.items() if i in r],pr=pr,**m))
# ministers who were never MKs in this Knesset still get a page (nk=1)
for i in {p['PersonID'] for p in L('gov_positions') if p['IsCurrent']}-set(mk):
    M.append(dict(id=i,n=person[i][0],he=person[i][1],p={30741:'Yisrael Beytenu'}[i],side='gov',cur=False,nk=1,since=None,was=None,bills=[0,0],img=PACK.get(i,0),until='2000-01-01',jobs=jobs[i],com=[],pr=[],v={},miss=[],out=[],reb=[],kn=0,ke=0,an=0,ae=0,ar=0))
if miss:sys.exit('Needs an English entry first:\n'+'\n'.join(sorted(set(miss))))
json.dump(dict(mks=M,votes=out[::-1],promises=PR,split=SPLIT,amendments=sum(map(amend,V)),since=S0,seats={c:[[i,r] for i,r in x.items()] for c,x in seats.items()}),open('app/tracker.json','w'),ensure_ascii=False,separators=(',',':'))
if __name__=='__main__':
    cur=[m for m in M if m['cur']];print('MKs',len(cur),'former',len(M)-len(cur),'votes',len(out),'amend',sum(map(amend,V)))
    print('rebels',[(m['n'],m['reb']) for m in M if m['reb']]);print('amend rebels',sorted([(m['ar'],m['n']) for m in M if m['ar']])[::-1][:8])
    print('st',collections.Counter(x[2] for m in M for x in m['pr']),'broken',[(m['n'],x) for m in M for x in m['pr'] if x[2]=='broken'])
    for m in sorted(cur,key=lambda m:m['kn']/max(1,m['ke']))[:14]:print(m['n'],m['p'],f"{m['kn']}/{m['ke']} amend {m['an']}/{m['ae']}",m['jobs'])
    print('full',sum(m['kn']==m['ke'] for m in cur),'zero-elig',[m['n'] for m in cur if m['ke']==0])
