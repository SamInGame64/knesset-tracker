{
const REPO='SamInGame64/knesset-tracker',GH='https://api.github.com/repos/'+REPO,$=i=>document.getElementById(i);
// every name from outside goes in as text, never as HTML
const el=(t,a={},...k)=>{const n=document.createElement(t);for(const[x,v]of Object.entries(a))x=='on'?Object.entries(v).forEach(([e,f])=>n.addEventListener(e,f)):x=='w'||x=='h'||x=='top'?n.style[{w:'width',h:'height',top:'top'}[x]]=v:v===true?n.setAttribute(x,''):v!==false&&v!=null&&n.setAttribute(x,v);n.append(...k.flat().filter(z=>z!=null));return n};
const num=x=>x.toLocaleString('en-GB'),pl=(n,a)=>`${num(n)} ${a}${n==1?'':'s'}`,day=(d,o={day:'numeric',month:'short'})=>new Date(d+'T12:00').toLocaleDateString('en-GB',o),when=t=>new Date(t).toLocaleString('en-GB',{weekday:'short',day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'});
const il=(t=new Date)=>new Intl.DateTimeFormat('en-CA',{timeZone:'Asia/Jerusalem'}).format(t),add=(d,n)=>{const x=new Date(d+'T12:00Z');x.setUTCDate(x.getUTCDate()+n);return x.toISOString().slice(0,10)},hour=()=>+new Intl.DateTimeFormat('en-GB',{timeZone:'Asia/Jerusalem',hour:'2-digit',hourCycle:'h23'}).format(new Date);
const st={get:k=>{try{return localStorage.getItem(k)}catch{return null}},set(k,v){try{v==null?localStorage.removeItem(k):localStorage.setItem(k,v)}catch{}}};
const get=async(u,o)=>{const r=await fetch(u,{cache:'no-store',...o});if(!r.ok)throw Object.assign(Error(u),{status:r.status});return r.json()};
let range=+st.get('kt-range')||30,sample=location.search=='?sample',key=st.get('kt-key'),counted=null;

// ---------- is everything working
const link=(h,t)=>el('a',{class:'l',href:h,target:'_blank',rel:'noopener'},t);
async function health(){
 const nope=()=>['','Couldn’t check just now. GitHub limits how often this page can ask; try again in an hour.'];
 const [live,runs,iss]=await Promise.allSettled([get('../content.json'),get(GH+'/actions/runs?per_page=60'),get(GH+'/issues?state=open&per_page=50')]);
 const R=[],wf=n=>runs.value.workflow_runs.find(r=>r.name==n&&r.status=='completed'&&!['cancelled','skipped'].includes(r.conclusion));
 if(live.status=='fulfilled'){const u=live.value.updated,t=il(),late=Math.round((new Date(t)-new Date(u))/864e5),due=hour()>=9;
  R.push(['Website','ok','Up, and its content loads.']);
  R.push(['Daily refresh',late<1||late==1&&!due?'ok':late<=1?'warn':'bad',`Information is up to ${day(u,{weekday:'long',day:'numeric',month:'long'})}. `+(late<1||late==1&&!due?'It refreshes at about 7 AM Israel time.':'This morning’s refresh didn’t reach the site.'),link('https://claude.ai/code/routines/trig_01C7BTBdW8xVbpRgVF1BLuSc','See runs')])
 }else R.push(['Website','bad','The site’s content didn’t load.']);
 if(runs.status=='fulfilled'){const s=wf('Site'),h=wf('Health');
  R.push(s?['Page tests and launch',s.conclusion=='success'?'ok':'bad',s.conclusion=='success'?`Last change passed, ${when(s.updated_at)}.`:`The change on ${when(s.updated_at)} failed, so the site is still showing the version before it.`,link(s.html_url,'Details')]:['Page tests and launch','','No runs yet.']);
  R.push(h?['Daily outside check',h.conclusion=='success'?'ok':'bad',(h.conclusion=='success'?'Site, security certificate and freshness all fine, ':'Found a problem, ')+when(h.updated_at)+'.',link(h.html_url,'Details')]:['Daily outside check','','Hasn’t run yet. It runs at about 10 AM Israel time.'])
 }else R.push(['Page tests and launch',...nope()],['Daily outside check',...nope()]);
 if(iss.status=='fulfilled'){const l=iss.value.filter(i=>!i.pull_request);R.push(['Mistake reports',l.length?'warn':'ok',l.length?`${pl(l.length,'report')} waiting. Newest: “${l[0].title.slice(0,90)}”`:'None waiting.',link(`https://github.com/${REPO}/issues`,'Open')])}else R.push(['Mistake reports',...nope()]);
 R.push(['Visitor counter',!COUNTER?'':counted==null?'':counted?'ok':'warn',!COUNTER?'Not connected yet.':counted==null?'Add your key below to check it.':counted?'Counting visits.':'No visits counted in the last 3 days.']);
 const bad=R.filter(r=>r[1]=='bad').length,warn=R.filter(r=>r[1]=='warn').length,unk=R.filter(r=>!r[1]).length;
 $('head').textContent=bad?`${pl(bad,'problem')} to fix`:warn?`${pl(warn,'thing')} to look at`:unk?'No problems found':'Everything is working';
 $('checks').replaceChildren(...R.map(([n,s,t,l])=>el('li',{},el('span',{class:'ic '+s,role:'img','aria-label':{ok:'Working',warn:'Look at this',bad:'Problem'}[s]||'Not known'},{ok:'✓',warn:'!',bad:'✕'}[s]||'–'),el('b',{},n),el('span',{},t),l||'')))}

// ---------- visitors
const isVisit=h=>h.event&&h.path.replace(/^\//,'')=='visit';
// GoatCounter allows 4 requests a second, and a refusal looks like a lost connection, so go slowly and try again
let last=0;const nap=ms=>new Promise(r=>setTimeout(r,ms)),old=me=>{if(me&&me!=turn)throw Error('replaced by a newer request')};
const gc=async(p,q,me)=>{for(let i=0;;i++){old(me);const at=Math.max(Date.now(),last+450);last=at;await nap(at-Date.now());old(me);
 try{return await get(`https://${COUNTER}.goatcounter.com/api/v0/${p}?${new URLSearchParams(q)}`,{headers:{Authorization:'Bearer '+key,'Content-Type':'application/json'}})}
 catch(x){if(i>2||x.status&&x.status!=429)throw x;last=Date.now()+900*(i+1)}}};
const SZ={phone:'Phones',largephone:'Large phones',tablet:'Tablets',desktop:'Computers',desktophd:'Computers with large screens',unknown:'Unknown'};
async function load(n,me){const gc2=(p,q)=>gc(p,q,me);
 const t=il(),from=add(t,1-n),prev=add(t,1-2*n),s=d=>d+'T00:00:00Z',end=s(add(t,1)),q={start:s(from),end};
 const top=await gc2('stats/hits',{...q,limit:100}),v=top.hits.find(isVisit),tot=await gc2('stats/total',q),blank={stats:[]};
 const ids=v&&{include_paths:v.path_id},long=v?await gc2('stats/hits',{start:s(prev),end,limit:1,...ids}):{hits:[]};
 const by={};for(const d of(long.hits[0]||blank).stats)by[d.day]=d.daily;
 const days=[...Array(n)].map((_,i)=>[add(from,i),by[add(from,i)]||0]),before=[...Array(n)].reduce((a,_,i)=>a+(by[add(prev,i)]||0),0);
 const [refs,loc,size]=[v?await gc2('stats/toprefs',{...q,...ids,limit:8}):blank,v?await gc2('stats/locations',{...q,...ids,limit:8}):blank,v?await gc2('stats/sizes',{...q,...ids}):blank];
 const pair=(x,none)=>x.stats.filter(r=>r.count).map(r=>[r.name||SZ[r.id]||none,r.count]);
 return{days,before,pages:tot.total-tot.total_events,top:top.hits.filter(h=>!h.event).slice(0,10).map(h=>[h.title||h.path,h.count,h.path.replace(/^\//,'#')]),
  acts:['search','follow','report'].map(k=>{const h=top.hits.find(h=>h.event&&h.path.replace(/^\//,'')==k);return[{search:'Used search',follow:'Followed something',report:'Opened the mistake form'}[k],h?h.count:0]}),refs:pair(refs,'Typed the address or opened a private link'),loc:pair(loc,'Unknown'),size:pair(size,'Unknown')}}
function pretend(n){const t=il(),f=i=>Math.round((14+i*.5)*(1+.35*Math.sin(i*1.7))),days=[...Array(n)].map((_,i)=>[add(t,i+1-n),f(i+90-n)]),sum=days.reduce((a,d)=>a+d[1],0),p=x=>Math.round(sum*x);
 return{days,before:p(.78),pages:p(3.4),top:[['Who’s in the Knesset',p(.9),'#mks'],['News',p(.5),'#news'],['Who runs the government',p(.34),'#government'],['Where every bill stands',p(.3),'#bills'],['Campaign promises',p(.16),'#promises']],acts:[['Used search',p(.2)],['Followed something',p(.06)],['Opened the mistake form',p(.01)]],refs:[['Typed the address or opened a private link',p(.6)],['Google',p(.2)],['Facebook',p(.12)]],loc:[['Israel',p(.66)],['United Kingdom',p(.18)],['United States',p(.11)]],size:[['Phones',p(.7)],['Computers',p(.3)]]}}
const tip=$('tip'),show=(n,d,v)=>{tip.replaceChildren(el('b',{},pl(v,'visit')),day(d,{weekday:'long',day:'numeric',month:'long'}));tip.hidden=false;const r=n.getBoundingClientRect(),w=tip.offsetWidth;tip.style.left=Math.max(8,Math.min(innerWidth-w-8,r.left+r.width/2-w/2))+'px';tip.style.top=Math.max(8,(n.firstChild||n).getBoundingClientRect().top-tip.offsetHeight-8)+'px'},hide=()=>tip.hidden=true;
function chart(D){const mx=Math.max(4,...D.map(d=>d[1])),p=10**Math.floor(Math.log10(mx/4)),step=Math.max(1,[1,2,2.5,5,10].map(k=>k*p).find(k=>k*4>=mx)),up=Math.ceil(step)*4;
 return el('div',{class:'plot',role:'group','aria-label':'Visits each day'},[1,2,3,4].map(i=>el('i',{top:(100-i*25)+'%'},el('span',{},num(up/4*i)))),el('div',{class:'cols'},D.map(([d,v])=>el('button',{type:'button','aria-label':`${day(d)}: ${pl(v,'visit')}`,on:{pointerenter:x=>show(x.currentTarget,d,v),focus:x=>show(x.currentTarget,d,v),pointerleave:hide,blur:hide}},el('u',{h:v/up*100+'%'})))),el('div',{class:'days'},el('span',{},day(D[0][0])),el('span',{},'Today')))}
const rows=(t,l,none)=>{const mx=Math.max(1,...l.map(r=>r[1]));return el('section',{},el('h2',{},t),l.some(r=>r[1])?el('div',{class:'rows'},l.map(([n,c,h])=>el('div',{},h?el('a',{class:'l',href:'../'+h},n):el('span',{},n),el('b',{},num(c)),el('s',{},el('u',{w:c/mx*100+'%'}))))):el('p',{class:'dim'},none||'Nothing yet.'))};
function draw(d){const sum=d.days.reduce((a,x)=>a+x[1],0),ch=d.before?Math.round((sum/d.before-1)*100):null,tile=(v,l,n,c)=>el('div',{},el('b',{},v),el('span',{},l),n&&el('span',{class:c||''},n));
 $('data').replaceChildren(el('div',{class:'tiles'},tile(num(d.days.at(-1)[1]),'visits today'),tile(num(sum),`visits in ${range} days`,ch==null?'No earlier period to compare yet':`${ch>0?'+':ch<0?'−':''}${Math.abs(ch)}% on the ${range} days before`,ch>0?'up':''),tile(num(d.pages),'pages opened'),tile(sum?(d.pages/sum).toFixed(1):'–','pages per visit')),
  el('h2',{},'Visits each day'),chart(d.days),el('details',{},el('summary',{},'See the numbers as a table'),el('table',{},el('tr',{},el('th',{},'Day'),el('th',{},'Visits')),[...d.days].reverse().map(x=>el('tr',{},el('td',{},day(x[0],{weekday:'short',day:'numeric',month:'short'})),el('td',{},num(x[1])))))),
  el('div',{class:'two'},rows('Most opened pages',d.top),rows('How people found you',d.refs),rows('Countries',d.loc),rows('Phone or computer',d.size),rows('What people did',d.acts)),
  el('p',{class:'dim'},'A visit covers about 8 hours, so someone who comes back the next day counts again. Visitors stay anonymous, so this can’t show how many different people there are. Ad blockers hide some visits.'))}
const why=x=>({401:'GoatCounter didn’t accept that key. Check you copied all of it.',403:'That key isn’t allowed to read statistics. Create a new one with “Read statistics” ticked.',429:'Too many requests. Wait a few seconds and try again.'}[x.status]||'Couldn’t reach GoatCounter. Check your connection, or turn off an ad blocker for this page.');
function setup(msg){$('range').hidden=true;
 const i=el('input',{type:'password',id:'k',autocomplete:'off',spellcheck:'false'}),go=async()=>{const k=i.value.trim();if(!k)return;key=k;try{await gc('stats/total',{})}catch(x){key=null;return setup(why(x))}st.set('kt-key',k);st.set('skipgc','t');visitors()};
 i.addEventListener('keydown',x=>{if(x.key=='Enter')go()});
 $('data').replaceChildren(el('div',{class:'setup'},COUNTER?[el('p',{},'Paste your GoatCounter key to see visitor numbers. It stays in this browser and is only ever sent to GoatCounter.'),el('label',{for:'k'},'Key'),i,el('button',{type:'button',on:{click:go}},'Show my numbers')]:el('p',{},'The visitor counter isn’t connected yet.'),msg&&el('p',{class:'err',role:'alert'},msg),el('p',{},el('a',{class:'l',href:'?sample'},'See this page with sample numbers'))))}
let turn=0;
async function visitors(){const me=++turn;
 if(!sample&&(!COUNTER||!key)){setup();return}
 $('range').hidden=false;$('range').querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.n==range));$('data').setAttribute('aria-busy','true');
 try{const d=sample?pretend(range):await load(range,me);if(me!=turn)return;draw(d);if(!sample){counted=d.days.slice(-3).some(x=>x[1]);health();
   const c=el('input',{type:'checkbox',id:'own',on:{change:x=>st.set('skipgc',x.target.checked?'t':null)}});c.checked=st.get('skipgc')=='t';
   $('data').append(el('label',{class:'opt'},c,'Don’t count my own visits from this browser'),el('p',{},el('button',{type:'button',class:'more',on:{click(){st.set('kt-key',null);key=null;counted=null;visitors();health()}}},'Forget my key on this device')))}}
 catch(x){if(me!=turn)return;if(x.status==401||x.status==403){key=null;st.set('kt-key',null);setup(why(x))}else $('data').replaceChildren(el('p',{class:'err',role:'alert'},why(x)),el('button',{type:'button',on:{click:visitors}},'Try again'))}
 if(me==turn)$('data').removeAttribute('aria-busy')}

// A light lock for anyone who stumbles on this page. Only a salted hash is stored here. Visitor numbers are protected separately, by the GoatCounter key.
const SALT='35197bfbee489037df754792872d0988',LOCK='176ebaf16ff27b00362375c56a6192566dd8debe8ac5eb8ca4b7fff996ccc0a0',hex=b=>[...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('');
const scramble=async w=>hex(await crypto.subtle.deriveBits({name:'PBKDF2',hash:'SHA-256',salt:Uint8Array.from(SALT.match(/../g),x=>parseInt(x,16)),iterations:600000},await crypto.subtle.importKey('raw',new TextEncoder().encode(w),'PBKDF2',false,['deriveBits']),256));
function open(){$('a').replaceChildren(el('h1',{id:'head'},'Checking…'),el('ul',{class:'checks',id:'checks'}),el('h2',{},'Visitors'),sample?el('p',{class:'sample'},'These visitor numbers are made up, to show how the page will look. ',el('a',{class:'l',href:'./'},'Go back to the real ones')):'',
 el('div',{class:'bar',id:'range',hidden:true},[7,30,90].map(n=>el('button',{type:'button','data-n':n,on:{click(){range=n;st.set('kt-range',n);visitors()}}},`${n} days`))),el('div',{id:'data'}));
health();visitors()}
function lock(){const i=el('input',{type:'password',id:'pw',autocomplete:'current-password'}),er=el('p',{class:'err',role:'alert'}),b=el('button',{type:'button'},'Open'),go=async()=>{if(!i.value||b.disabled)return;b.disabled=true;er.textContent='';const h=await scramble(i.value.trim());b.disabled=false;if(h==LOCK){st.set('kt-open',h);open()}else{er.textContent='That’s not the right password.';i.select()}};
 b.addEventListener('click',go);i.addEventListener('keydown',x=>{if(x.key=='Enter')go()});$('a').replaceChildren(el('h1',{},'Admin'),el('div',{class:'setup'},el('label',{for:'pw'},'Password'),i,b,er));i.focus()}
st.get('kt-open')==LOCK?open():lock();
}
