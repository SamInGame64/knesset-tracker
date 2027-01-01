"""Square 112px faces for the chamber, all in one file (portraits/ -> app/thumbs.json)."""
import os,subprocess,json,base64,tempfile
from concurrent.futures import ThreadPoolExecutor
P=sorted(f[:-4] for f in os.listdir('portraits') if f.endswith('.jpg'));t=tempfile.mkdtemp()
def strip(b):   # drop colour profiles and other metadata, which weigh more than the picture
    o,i=b[:2],2
    while b[i+1]!=0xDA:
        n=2+int.from_bytes(b[i+2:i+4],'big')
        if not(0xE1<=b[i+1]<=0xEF or b[i+1]==0xFE):o+=b[i:i+n]
        i+=n
    return o+b[i:]
def f(i):
    o=f'{t}/{i}.jpg'
    w=int(subprocess.run(['sips','-g','pixelWidth',f'portraits/{i}.jpg'],check=True,capture_output=True,text=True).stdout.split()[-1]);k=min(w,272)   # some portraits are narrower
    subprocess.run(['sips','-c',str(k),str(k),'--cropOffset','14',str((w-k)//2),f'portraits/{i}.jpg','--out',o],check=True,capture_output=True)
    subprocess.run(['sips','-Z','112','-s','format','jpeg','-s','formatOptions','55',o],check=True,capture_output=True)
    return i,base64.b64encode(strip(open(o,'rb').read())).decode()
with ThreadPoolExecutor(4) as x:R=dict(x.map(f,P))
json.dump(R,open('app/thumbs.json','w'),separators=(',',':'));print(len(R),os.path.getsize('app/thumbs.json'),t)
