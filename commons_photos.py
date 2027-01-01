"""Portraits missing from the Knesset site, from Wikimedia Commons (CC BY-SA 4.0). Credits go to data/photo_credits.json and are shown in the app."""
import json,urllib.request,urllib.parse,re,time,os
UA={'User-Agent':'Mozilla/5.0'};get=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
F={30743:'Yair Golan (SHL 9404) (cropped2).jpg',30121:'Oded Forer (SHL 8651).jpg',30106:'Naama lazimi.jpg',30807:'Gilad Kariv.png',30808:'Efrat Rayten.jpg',30741:'Фото главы финансовой комиссии Кнессета, депутата Алекса Кушнира.jpg',30683:'חילי טרופר - חוסן לישראל.jpg',31007:'Moran Zer Katzenstein 2026 (cropped).jpg'}
d=json.loads(get('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',prop='imageinfo',iiprop='url|extmetadata',iiurlwidth=500,titles='|'.join('File:'+f for f in F.values())))))
P={p['title'][5:]:p['imageinfo'][0] for p in d['query']['pages'].values()};out={}
for i,f in F.items():
    x=P[f];lic=x['extmetadata']['LicenseShortName']['value'];assert lic.startswith('CC BY'),(f,lic)
    u=x['thumburl'];assert urllib.parse.urlparse(u).hostname.endswith('wikimedia.org')
    b=get(u);assert b[:4]==b'\x89PNG' or b[:2]==b'\xff\xd8';open(f'data/commons/{i}.img','wb').write(b);time.sleep(.5)
    out[i]=[re.sub(r'<[^>]+>|\s*\(.*?\)','',x['extmetadata']['Artist']['value']).strip(),lic,x['descriptionurl']]
json.dump(out,open('data/photo_credits.json','w'),ensure_ascii=False);print(out)
