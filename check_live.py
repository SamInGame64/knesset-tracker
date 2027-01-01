"""Look at the live site from outside: does it load, is it fresh, is the certificate valid? Usage: python3 check_live.py"""
import json,socket,ssl,sys,time,urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from zoneinfo import ZoneInfo
D='knessettracker.com';E=[]
def get(p):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(f'https://{D}/{p}',headers={'User-Agent':'site-check'}),timeout=15) as r:return r.read()
        except Exception as x:e=x;time.sleep(3)
    E.append(f'/{p} did not load: {e}')
F=['','app.js','app.css','counter.js','admin/','content.json','tracker.json','gov.json','bills.json','thumbs.json']+[f'faces-{i}.json' for i in range(1,9)]
with ThreadPoolExecutor(4) as x:R=dict(zip(F,x.map(get,F)))
for f,b in R.items():
    if b and f.endswith('.json'):
        try:json.loads(b)
        except ValueError:E.append(f'/{f} is damaged')
if R['content.json'] and not E:
    u=json.loads(R['content.json'])['updated'];n=datetime.now(ZoneInfo('Asia/Jerusalem'));late=(n.date()-datetime.fromisoformat(u).date()).days;print('Information up to',u)
    if late>(0 if n.hour>=9 else 1):E.append(f'the daily refresh did not reach the site: information is from {u}')
try:
    with ssl.create_default_context().wrap_socket(socket.create_connection((D,443),15),server_hostname=D) as s:left=int((ssl.cert_time_to_seconds(s.getpeercert()['notAfter'])-time.time())/86400)
    print('Certificate valid for',left,'days')
    if left<10:E.append(f'the security certificate runs out in {left} days')
except OSError as x:E.append(f'secure connection failed: {x}')
print('LIVE SITE OK' if not E else 'LIVE SITE PROBLEM\n'+'\n'.join(E));sys.exit(bool(E))
