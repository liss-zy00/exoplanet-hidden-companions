import pandas as pd,json,subprocess,urllib.parse,os
from concurrent.futures import ThreadPoolExecutor
s=pd.read_csv('dados/fora.csv',dtype={'dr3':str})
def g(h):
    o='dados/exo/'+h.replace(' ','_')+'.json'
    if not os.path.exists(o):
        subprocess.run(['curl','-sL','-m','25','-o',o,'https://exofop.ipac.caltech.edu/tess/target.php?id='+urllib.parse.quote(h)+'&json'])
    try: return h,json.load(open(o,encoding='utf-8'))
    except Exception as e: return h,None
with ThreadPoolExecutor(4) as x: r=dict(x.map(g,s.hostname))
for _,l in s.sort_values('dG').iterrows():
    d=r[l.hostname]
    if d is None: print(l.pl_name,'sem ficha'); continue
    c=[(q['sep'],q['pa'],(q['filt'] or '')[:4],q['dmag'],(q['odate'] or '')[:4]) for q in d.get('stellar_companions') or []]
    im=[((q['itel'] or '')[:8],(q['idate'] or '')[:4]) for q in d.get('imaging') or []]
    print(f"{l.pl_name:14s} sep {l.sep:.2f} dG {l.dG:.2f} | achadas {c[:5]} | fotos {len(im)} {sorted(set(im))[:4]}")
