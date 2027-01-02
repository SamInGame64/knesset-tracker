"""Ministries, ministers, MKs' questions and regulations -> app/gov.json, plus ministry news -> data/gov_feed.json (merged by build_bills.py).
Who holds what comes from data/gov_positions.json (pull_gov.py). Wording, subject sorting and English titles are ours."""
import json,re,sys,collections
J=lambda p:json.load(open(p))
T=J('app/tracker.json');NM=J('names.json')['mks'];B=J('app/bills.json');MK={m['id']:m for m in T['mks']};ID={m['n']:m['id'] for m in T['mks']}
POS=J('data/gov_positions.json')
# id, official id, name, what it runs, who checks it, who ran it before, right now
M=[
('pmo',1479,"Prime Minister's Office",'Sets the agenda for the whole government and oversees the Shin Bet and the Mossad.',[4289,4319],[965],"Gadi Eisenkot has launched new strikes on Iran together with the US, and says the campaign may be long."),
('defense',1490,'Defense','Runs the army and the defense industries. It also handles civil affairs in the West Bank and care for wounded veterans.',[4289,4291],[468],"Israel and the US are striking Iran again. Avigdor Liberman has given Hamas until mid-April to disarm. The coalition deal raises defense spending to 185 billion shekels a year, up from 143 billion in 2026."),
('foreign',1493,'Foreign Affairs','Runs the embassies and Israel’s relations with other countries.',[4289],[1027],"Yair Lapid has called the ambassador to the UAE home and is weighing whether to replace him."),
('finance',1487,'Finance','Writes the state budget and sets taxes. Every other ministry needs its approval to spend.',[4290],[30055],"Preparing a single budget for 2027 and 2028. If the Knesset doesn’t pass it by early May, the government falls."),
('justice',1491,'Justice','Runs the courts’ administration, state prosecutors and the legal side of government.',[4305],[12951],"Oded Forer is setting up two teams: one on completing a constitution, and one with 90 days to find ways to speed up the courts."),
('police',1496,'Public Security','Responsible for the police, prisons and firefighters.',[4317],[30811],"Yair Golan is setting up a committee of ministers to fight crime in Arab communities, with a five-year plan to follow."),
('interior',1501,'Interior','Oversees local councils, planning, ID cards, citizenship and elections.',[4316],[1027],"Held by the prime minister so it can be handed to Shas if it joins the government. Ya’akov Asher of United Torah Judaism is the deputy."),
('education',1480,'Education','Runs schools, preschools and daycare supervision, and funds universities.',[4306],[30057],"Adi Altschuler has told schools to hold lessons on preventing violence."),
('health',1489,'Health','Oversees hospitals, the health funds and which drugs the state pays for.',[4304],[556],"Eitan Ginzburg says the priority is closing the gap in care between central Israel and the rest of the country."),
('economy',1482,'Economy and Industry','Covers trade, industry, competition and imports. It has just taken over state companies and regulation from other ministries.',[4296],[30700],"Shaul Meridor chairs a new committee of 11 ministers on the cost of living."),
('transport',1488,'Transport and Road Safety','Runs roads, buses, trains, airports and ports.',[4296],[12959],"Keren Terner and the finance minister have cancelled January’s rise in bus fares. New management for Israel Railways is next."),
('housing',1500,'Construction and Housing','Plans new housing and runs public housing and rent aid.',[4296],[556],"Yitzhak Goldknopf is back in a job held until 2025, and is pressing the cabinet to keep its promises on the draft."),
('labor',1497,'Labor and Welfare','Covers jobs, daycare subsidies, social services and national insurance policy.',[4314],[12951,556],"Naama Lazimi is working on a multi-year plan against poverty."),
('energy',1481,'Energy and Infrastructure','Covers electricity, natural gas and water.',[4296],[30083],"Orit Farkash-Hacohen has ordered a 45-day review of how much gas Israel needs before it exports more."),
('comms',1499,'Communications','Covers phone and internet companies, TV regulation and the post.',[4296],[30704],"Efrat Rayten has asked the TV regulator to act on incitement on air."),
('culture',1498,'Culture and Sport','Funds museums, theatre, film and sport.',[4306],[30058],"Gilad Kariv has scrapped the state film awards ceremony created by the last minister."),
('aliyah',1492,'Immigration and Diaspora','Brings in and settles new immigrants, and handles ties with Jews abroad. It merges two older ministries.',[4315],[30717,30786],"Alex Kushnir is due to present a plan by the end of March for a million immigrants over ten years."),
('env',1495,'Environmental Protection','Covers pollution, waste, nature and climate.',[4316],[30718],"Noam Tibon has dropped the last government’s plan to ring a prison with crocodiles, and wants to bring back the tax on disposable tableware."),
('agri',1485,'Agriculture and Food Security','Covers farming, food supply and animal health.',[4296],[4395],"Reform of the dairy market is back on the table."),
('tourism',1494,'Tourism','Promotes Israel abroad and supports hotels and sites.',[4296],[556],"Trying to rebuild visitor numbers after the war. About 1.2 million tourists came in 2026."),
('settle',1486,'Settlement and Recovery Directorates','Runs the Tekuma directorate near Gaza and the Tnufa directorate in the north, and settlement policy.',[],[23551],"299 million shekels of planned cuts have been cancelled: 158 million for the Gaza border area and 141 million for the north."),
('science',1484,'Innovation, Science and Technology','Funds research and the space agency.',[4306],[1025],None),
('heritage',1483,'Heritage and Social Cohesion','Looks after historic sites. Its role now includes national resilience and bringing social groups together.',[4306],[30857],None),
('religion',1502,'Religious Services','Runs religious councils, ritual baths and burial, and works with the Chief Rabbinate.',[4316],[12951],"Also held by the prime minister so it can be handed to Shas if it joins the government."),
]
OID={m[1]:m[0] for m in M};MID={m[0] for m in M}
DEP={40,59,285079,285080};cur=[p for p in POS if p['IsCurrent'] and p['GovMinistryID'] in OID]
unknown={p['GovMinistryName'] for p in POS if p['IsCurrent']}-{p['GovMinistryName'] for p in cur};assert unknown=={'השרה המקשרת בין הממשלה לכנסת'},unknown
mins=collections.defaultdict(list);deps=collections.defaultdict(list)
for p in cur:
    l=(deps if p['PositionID'] in DEP else mins)[OID[p['GovMinistryID']]]
    if p['PositionID']==51 or p['PersonID']==30743 and p['GovMinistryID']==1479:continue   # acting PM and deputy PM are titles, not a seat in the PMO
    if p['PersonID'] not in l:l.append(p['PersonID'])
mins['pmo'].sort(key=lambda i:i!=30836)
for k in MID:assert mins[k] and (k=='pmo' or len(mins[k])==1),(k,mins[k])
BIO={30836:'Commanded the army from 2015 to 2019 and sat in the war cabinet in 2023 and 2024.',30957:'Led the Shin Bet from 2011 to 2016. New to politics.',30958:'An educator who founded the Krembo Wings youth movement. New to politics.',30685:'A former tourism, strategic affairs and science minister.',30959:'Ran the Finance Ministry’s budget department and the Energy Ministry. New to politics.',30962:'An architect and planner who was deputy head of the Heritage Ministry. Lost a son, Aner, on October 7.',30960:'Ran the Labor Ministry as acting director-general from 2023 to 2025. New to politics.',23591:'A retired general who headed the army’s manpower branch. Former intelligence minister.',30961:'Led the Drom HaSharon regional council from 2018 to 2026. New to politics.',30925:'Ran the Communications Ministry from 2020 to 2023. The first woman to be finance minister.',30924:'Ran the Transport Ministry and then the Finance Ministry as a civil servant. New to politics.',30693:'A former mayor of Ra’anana and communications minister.',427:'An MK since 1999. Has already been defense, finance and foreign minister.',30121:'A former agriculture minister who once ran the Immigration Ministry.',30741:'An MK from 2019 to 2022 who chaired the Finance Committee. Moved to Israel from Ukraine as a teenager and later ran the Immigration Ministry.',23594:'A former TV host who founded Yesh Atid. Prime minister in 2022.',30102:'An MK since 2015, apart from a break from 2019 to 2021. Also the government’s link to the Knesset.',30926:'A retired general. Drove south on October 7 to rescue family members.',30743:'A former deputy chief of the army who leads The Democrats. Also a deputy prime minister.',30106:'A former Haifa city councillor and an MK from 2021. Prominent in the protests against the last government.',30807:'A lawyer and Reform rabbi who led the Reform Movement in Israel.',30808:'A lawyer and former actor and TV host. An MK from 2021.',30846:'Led United Torah Judaism. Was also housing minister from 2022 to 2025.',
23641:'A former mayor of Bnei Brak who leads United Torah Judaism.',12938:'A Druze politician and an MK from 2009.',31003:'A former air force chief of staff who later ran Israel Aerospace Industries.',30964:'A retired Druze general who ran civil affairs in the territories.',30965:'Served in the Shin Bet and the Mossad, and ran security training for young people.',30953:'Ran the education department of Bnei Brak council.',30990:'A public relations specialist who held senior staff jobs in the transport and defense ministries.'}
SEAT={30924:[31006],30925:[30776],30743:[31007],30957:[31008],30846:[30671],30121:[30722],12938:[31009],30958:[31004],23594:[31005,30854],30926:[31005,30854],30106:[31001,31002,31003],30807:[31001,31002,31003],30808:[31001,31002,31003]}
for i,l in SEAT.items():
    for x in l:assert abs(int(MK[x]['since'][8:])-int(MK[i]['until'][8:]))<=1 and MK[x]['since'][:7]==MK[i]['until'][:7],(i,x,MK[x]['since'],MK[i]['until'])
people={}
for p in cur:
    i=p['PersonID'];assert i in MK,i
    q=people.setdefault(i,dict(since=p['StartDate'][:10],bio=BIO[i],dep=i not in {x for l in mins.values() for x in l},mn=[],rep=SEAT.get(i,[])))
for k,_ in [(m[0],0) for m in M]:
    for i in mins[k]+deps[k]:people[i]['mn'].append(k)
# ---- waiting bills by ministry: first rule that fits wins, else the subject's usual home. '' = the Knesset's own affairs or no single ministry
R=[l.split('|',2) for l in r'''
*|transport|public transport|Shabbat$.*transport|airport|buses|bus drivers|public bus|parking|vehicle|toll roads?|road tolls|car parks|off-road|ride sharing|two vehicles|flights
*|police|protection rackets|police|illegal guns|licensed guns|farm crime|prison|prisoners|personalised|firefighters|racist riot
*|health|surrogacy|sperm|egg donation|abortion|conversion therapy|medicine|medical interns|hospital stay|safe disposal
R|defense|army|military
R|aliyah|law of return
R|interior|population registry|shabbat business
R|finance|savings funds|company car
R|energy|water
R||temple mount
C||knesset|\bMKs?\b|MK's|prime minister|october 7|war$|inquiry|splitting a party|electi|voting age|for voting|vetting|future generations|nation-state|basic law: (the decl|free|entrench)|president|shin bet|zionism|opposition in local
C|interior|council|ID cards|addresses for voting|mayor
C|aliyah|immigration to israel
C|finance|accountant|state companies
C|labor|benefits are removed
P|transport|damaged car
P|comms|SIM|jammers
P|health|health workers
P|education|universities
P|justice|time limit|offence|penalt|court|legal|victim|minors from|sentence|incitement|hate crime|crimes|prostitution|evidence|money laundering|criminal charges|organised crime|sex|assault|extort
M|economy|price|factories|packaging|appliances|baby|monopol|food|shoppers|warranty|deal|delivery|ticket|toys|buyers|contracts|service lines|service plans|expiry|products|special sales|online purchases|cancelling|phone for older|human on the phone|investment aid|small firms|ownership rules|voucher|customs|online|non-hebrew
M|interior|council
M|justice|debt|seiz|seizing|receivers|bounced|trace|arrest orders|don't collect fines|interest on fines|fines must|charges on fines
B|interior|permit|planning|demolition|building violations|apartments|connect utilities|dangerous buildings|building rights|lifts
B|settle|kiryat shmona|border communities|negev
B|finance|tax|absentee
B|justice|estate agent|right to housing
E|agri|farm|milk|poultry|groundnut|live |fishing|agriculture|animal|sheep
E|env|recycl|environment|climate|waste|trees|coastal|oil|disposable|risk|pollution|car batteries
F|interior|registry|mayor|planning|wiretap.*|accessible public toilets|council tax|druze and circ
F|comms|wiretap
F|finance|budget|citizens' fund|state suppliers
F|labor|parental leave|pay gap|workplaces|job discrimination|sexual harassment|harassment|polygamous|sign language|domestic violence|economic abuse|protection orders|murders
F|culture|culture funding
F|housing|public housing|discrimination in housing
F|education|early childhood
F||knesset|arabic an official|aramean
F|justice|.
V|defense|soldier|fallen|veteran|combat|military|security staff|injury|wounded|burial
V|settle|tnufa|recovery authority
V|pmo|hostage
V|labor|.
A|settle|new communities|settlement|golan heights$
A|defense|gaza|west bank|judea|annex|attackers' (bodies|homes)|combatants|administrative detention|humanitarian
A|police|prison
A|education|students
A|culture|antiquities
A|finance|funds|money|financial|withh|deduct
A|interior|citizenship|family unification
A|justice|petition|benefits|liability|pardon|sanctions|report|terror
A||.
O|comms|broadcast|tv and radio|online|social media|phone masts|identity on|media
O|culture|sport|film|fans|football|athlete|centres?$|museums|memorials|national sites|begin
O|interior|identity documents|winter time|jerusalem day a day
O|agri|dog
O|justice|copyright|defamation|online spaces
O|science|outer space
O|defense|army radio
O|heritage|commemorat|state day|memory|recognition|day for|anthem|ben-gurion|day against|peace|democracy day|awareness
S|labor|daycare|time off|maternity|unemployment|partners|job|minimum wage
S|education|student|tuition|medical|study grants
S|housing|housing|rental|rent help|land
S|finance|tax|utilities|tenders|national insurance
S|foreign|qatar
S|pmo|security cabinet|national security|policy options|devil's
S|justice|legal deadlines|incitement
S|interior|shelters
D|science|technology
D|labor|daycare
W|finance|children's long-term savings|child savings|notice before collecting
W|aliyah|immigrants
W|pmo|emergency messages
L|finance|sick-day fund|police and prison
L|defense|army pay
H|labor|refund taxi|home births
H|justice|sex crimes
'''.strip().split('\n')]
HOME=dict(S='defense',C='justice',P='police',M='finance',H='health',W='labor',D='education',L='labor',R='religion',B='housing',T='transport',E='energy',F='justice',V='labor',A='defense',O='culture')
FIX={'Make safe rooms a condition for daycare licences':'education','Let parents see daycare footage without a court order':'education','Daycares must have a safe room':'education','Tougher penalties for daycare offences':'education','Tighter supervision of daycare centres':'education','Deduct mortgage interest and help home buyers':'finance','No VAT on period products':'finance','Tax credit for donated food':'finance','Ban work permits for Palestinian Authority residents':'interior','Make-up of the Judicial Selection Committee':'justice','Rules for the Judicial Selection Committee':'justice','Let the Knesset override the courts':'justice','Basic law: free expression and association':'justice','Courts: limits concerning MKs':'justice','Regulate the draft status of yeshiva students':'defense','Compensation fund for farm crime':'agri','Preferred work in northern and southern border towns':'labor','Lower insurance payments for employers who hire immigrants':'labor','Recognise immigrants\' work experience':'labor','Compensation for firefighters and staff':'labor','Limit medical interns\' hours':'labor','Share patient information to prevent harm':'health','Grant for home births':'labor','Health insurance: lift limits on lone residents who were abroad':'health','Hospital stay benefit for self-employed people':'labor','Fund uncovered medicine for children of parents on income support':'health','Let councils enforce traffic laws':'transport','Link police and prison staff pay to army pay':'police','Job seekers\' access to public transport':'transport','Bar the Red Cross from prisons':'police','Publish the names of released security prisoners':'justice','No pardons for security prisoners serving life':'justice','Free public transport for Holocaust survivors and Prisoners of Zion':'transport','Exempt disabled veterans from national insurance':'defense','Ban restraining prisoners in medical facilities':'police','Pause debt cases for released prisoners':'justice','Military prisoners\' petitions':'defense','No VAT on medicine':'finance','No VAT on life-extending drugs outside the state list':'finance','Compensation for victims of hate attacks':'labor','Undo the minister\'s control of police investigations':'justice','State jobs: preference for people who served':'pmo','Fire workers for sexual harassment':'labor','Lower the age for work grants':'finance','Extra benefits with the work grant':'finance','Pay work grants automatically':'finance','Emergency powers changes':'pmo','Assaulting public bus drivers':'transport','Assaulting a bus driver':'transport','Water discounts for places of worship':'energy','Cheaper electricity for older immigrants':'energy','Shabbat settings for water pumps':'energy','Basic law: the Golan Heights':'','Compensation for long waits on service lines':'economy','Tougher penalties for sports violence and a ban on face coverings':'police','Security patrols by local councils':'police','Train investigators of sex crimes and domestic violence':'police','Assault training for police and legal staff':'police','Transfer of evidence kits':'police','Database to fight paedophilia':'police','Identity documents':'interior','A commission for future generations':''}
def home(tp,t):
    if t in FIX:return FIX[t]
    for a,k,rx in R:
        if a in('*',tp) and re.search(r'(?:'+rx+')',t,re.I) and not(a=='*' and tp in'CA' and k=='police' and 'prison' not in t.lower()):return k
    return HOME[tp]
sub=[home(t[2],t[0]) for t in B['titles']];assert set(sub)<=MID|{''}
FULL=dict(pm='justice',inquiry='pmo',police='justice',hamas='',tefillin='religion',fund='finance',ag='justice',judges='justice',media='comms',arrests='defense',muezzin='env',bodies='defense',parking='transport',kits='police',contracts='police',securit='finance',smoking='finance')
ALSO=dict(police='police',pm='')
# ---- MKs' formal questions
QE={2248219:'Closing the public car park at the Yitzhak Rabin border crossing',2248389:'Filling in part of the sea for the naval port in Eilat',2248393:'Concrete blocks closing roads in Arab towns',2248394:'Cancelled bus routes in Fureidis',2248395:'Closing the Jordan River crossing on Saturdays',2248410:'Scabies outbreak in prisons',2248411:'Protecting journalists',2248412:'Marking a day against racism in schools',2248413:'Attack on MK Limor Son Har-Melech at a Jerusalem protest',2248424:'Violence against protesters',2248437:'Racist violence against Arab bus drivers',2248439:'Rabies outbreak',2248471:'Delays in taking on trainee psychologists',2248472:'How long the ministry takes to answer teachers',2248474:'Police violence against Arab citizens',2248478:'What Yoram Cohen’s job in the government is',2248502:'Release of a suspect who drew a knife at a Tel Aviv protest',2248526:'Closing the post office in Tarshiha',2248553:'Full closure on the village of Ras al-Ahmar',2248585:'Foreign minister’s flight to the UAE on a private jet',2248701:'The search for missing teenager Moishi Kleinerman',2248715:'Calls for death to Arabs: what the government and police are doing',2248756:'Mass arrests of minors at right-wing protests'}
QT=J('data/questions_en.json');Q=[]
for i,x in J('content/questions.json').items():QE[int(i)]=x['t']
need=[f"QUESTION {q['Id']} {q['Name'].strip()}" for q in J('data/queries.json') if q['Id'] not in QE]
if need:sys.exit('Needs an English entry in content/questions.json:\n'+'\n'.join(need))
for q in J('data/queries.json'):
    if q['Id'] not in QE:sys.exit(f"Needs English: question {q['Id']} {q['Name']}")
    st={6:'wait',9:'done',12:'set'}[q['StatusID']]
    Q.append(dict(t=QE[q['Id']],he=q['Name'].strip(),by=q['PersonID'],mn=OID[q['GovMinistryID']],d=q['SubmitDate'][:10],st=st,due=(q.get('ReplyDatePlanned') or '')[:10],ans=(q.get('ReplyMinisterDate') or '')[:10],u=q['TypeID']==50,**QT[str(q['Id'])]))
    assert q['PersonID'] in MK
Q.sort(key=lambda q:q['d'],reverse=True)
# ---- orders and regulations a ministry needs the Knesset to approve
GE=[('finance',[2244627],'Minimum tax for large multinational companies'),('finance',[2248448],'The Securities Authority’s budget for 2027'),('finance',[2248751],'Extending a temporary national insurance rule'),('tourism',[2247550],'Extra investment aid for hotels in special areas'),('defense',[2248092],'Emergency call-up of reservists'),('defense',[2248750],'Extending the special home front situation'),('defense',[2247346,2247586,2247587,2247966],'Four secret reports on cyber and camera powers'),('comms',[2248982],'Payments into the postal and telecoms incentive fund for 2026'),('justice',[2248691,2248778],'Two yearly reports on how criminal law changes are used'),('economy',[2248290],'How to privatise Israel Aerospace Industries'),('economy',[2248754],'Moving the regulation authority from the Prime Minister’s Office to this ministry')]
SL={s['Id']:s for s in J('data/seclaw.json')};G=[]
for k,ids,t in GE:
    s={SL[i]['StatusName'] for i in ids};assert len(s)==1;x=SL[ids[0]]
    G.append(dict(mn=k,t=t,st={'הושלם טיפול':'done','לדיון בוועדה':'com','הונח על שולחן הוועדה':'tab'}[s.pop()],com=x['CommitteeID'],d=(x.get('CommitteeApprovalDate') or '')[:10]))
PROM=dict(pmo=['inquiry'],defense=['draft'],justice=['courts','agbind','term','indict','policeind'])
AH=dict(transport=['public transport prices','bus drivers'],education=['daycare','teachers','Early childhood'],labor=['October 7','insurance rule','toddlers'],comms=['telecoms'],police=['protest','Police','arrests'],justice=['courts','Police investigations','evidence kits','unfit'],aliyah=['French Jews','Bnei Menashe','Russian speakers'],interior=['local councils'],defense=['soldiers','Closed session'],env=['Earthquake'],finance=['from the fund'],economy=['cyberattacks'])
CR=J('data/photo_credits.json')
json.dump(dict(min=[dict(id=m[0],n=m[2],what=m[3],com=m[4],prev=[[i,MK[i]['n'] if i in MK else PV] for i in m[5] for PV in [{30718:'Idit Silman',30717:'Ofir Sofer',4395:'Avi Dichter'}.get(i)]],now=m[6],min=mins[m[0]],dep=deps[m[0]],prom=PROM.get(m[0],[]),ah=AH.get(m[0],[])) for m in M],ppl=people,sub=sub,full=FULL,also={k:v for k,v in ALSO.items() if v},q=Q,reg=G,cr=CR),open('app/gov.json','w'),ensure_ascii=False,separators=(',',':'))
if __name__=='__main__':
    pr=[i for i,_ in [(i,0) for m in M for i in m[5]] if i not in MK];print('not in tracker',pr)
    n=[i for i in people if not people[i]['dep']];print('ministers',len(n),'no seat',[MK[i]['n'] for i in n if not MK[i]['cur']],'deputies',[MK[i]['n'] for i in people if people[i]['dep']])
    g=collections.defaultdict(list)
    for t,k in zip(B['titles'],sub):g[k].append((t[2],t[0]))
    for k in sorted(g):print('\n##',k or 'NONE',len(g[k]),'; '.join(t for a,t in g[k] if HOME[a]!=k))
