import json, random, hashlib, urllib.parse, urllib.request, os, csv
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
COMMIT='7f7ecc7e1eaca78107e3affe7cb5abd9427e139a'
CLASSES=['Tomato___healthy','Tomato___Early_blight','Tomato___Late_blight']
rng=random.Random(1074); os.makedirs('img',exist_ok=True)
def url(c,f): return f"https://raw.githubusercontent.com/spMohanty/PlantVillage-Dataset/{COMMIT}/raw/color/{urllib.parse.quote(c)}/{urllib.parse.quote(f)}"
def get(item):
    c,f=item; p=f"img/{c}/{f}"; os.makedirs(os.path.dirname(p),exist_ok=True)
    if not os.path.exists(p):
        for _ in range(3):
            try: urllib.request.urlretrieve(url(c,f),p); break
            except Exception as e: err=e
    b=open(p,'rb').read(); im=Image.open(p); im.load()
    return dict(cls=c,file=f,w=im.size[0],h=im.size[1],mode=im.mode,fmt=im.format,size=len(b),md5=hashlib.md5(b).hexdigest(),url=url(c,f))
rows=[]
for c in CLASSES:
    files=sorted(x['path'] for x in json.load(open(f'trees/tree_{c}.json'))['tree'] if x['type']=='blob')
    order=files[:]; rng.shuffle(order)
    chosen=[]; seen=set(); i=0
    while len(chosen)<300:
        batch=order[i:i+300-len(chosen)]; i+=len(batch)
        with ThreadPoolExecutor(16) as ex: res=list(ex.map(get,[(c,f) for f in batch]))
        for r in res:
            if r['md5'] in seen: print('dup',r['file']); continue
            seen.add(r['md5']); chosen.append(r)
    print(c,len(files),'chosen',len(chosen))
    idx=list(range(300)); rng.shuffle(idx)
    split={k:('train' if n<210 else 'val' if n<255 else 'test') for n,k in enumerate(idx)}
    for k,r in enumerate(chosen): r['split']=split[k]; rows.append(r)
md5s=[r['md5'] for r in rows]; print('total',len(rows),'unique md5',len(set(md5s)))
from collections import Counter
print(Counter((r['w'],r['h'],r['mode'],r['fmt']) for r in rows))
print(Counter((r['cls'],r['split']) for r in rows))
json.dump(rows,open('rows.json','w'))
