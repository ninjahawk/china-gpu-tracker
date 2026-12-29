#!/usr/bin/env python3
"""UUID census of NVIDIA boards sold only into China (A800, H800, H20, B40/RTX PRO 6000D) and of
A100/H100/H200/B-class boards in Chinese-language posts, from public GitHub issues, PRs and code.
Needs an authenticated `gh`; GH env var gives the command (default "gh"). UUIDs are kept only as sha256 prefix."""
import json,os,re,subprocess,time,urllib.parse,csv,hashlib,shlex,sys
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
GH=shlex.split(os.environ.get('GH','gh'))
U=r'GPU-([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})'
L=re.compile(r'GPU\s+\d+:\s*(?:NVIDIA\s+|Tesla\s+)?([A-Za-z0-9\- ]+?)\s*\(UUID:\s*'+U+r'\)'); ANY=re.compile(U); ZH=re.compile(r'[一-鿿]{4,}')
CN=('A800','H800','H20','6000D'); T1=('A100','H100','H200','B200','B300','GB200','GB300')
def gh(path,acc=None):
    c=GH+['api',path]+(['-H',acc] if acc else [])
    if GH[0]=='ssh': c=GH[:2]+[' '.join(shlex.quote(x) for x in c[2:])]
    r=subprocess.run(c,capture_output=True,text=True,timeout=90); time.sleep(3)
    try: return json.loads(r.stdout)
    except Exception: return {'err':(r.stderr or r.stdout)[:200]}
TIERS=os.environ.get('TIERS'); OUT='data/uuid_census_tiers' if TIERS else 'data/uuid_census'
found={}
def take(text,url,name=''):
    zh=bool(ZH.search(text))
    for m in L.finditer(text): found.setdefault(m[2].lower(),(m[1].strip(),zh,url))
    if 'nvidia-smi -q' in text or 'Product Name' in text:
        cur=''
        for ln in text.splitlines():
            p=re.search(r'Product Name\s*:\s*(.+)',ln); cur=p[1].strip().replace('NVIDIA ','') if p else cur
            q=re.search(r'GPU UUID\s*:\s*'+U,ln)
            if q and cur: found.setdefault(q[1].lower(),(cur,zh,url))
Q=[]
for n in('A800-SXM4-80GB','A800 80GB PCIe','H800','H20','RTX 6000D','L20Y'): Q.append(f'"NVIDIA {n}" UUID')
for n in('A100-SXM4-80GB','A100-SXM4-40GB','H100 80GB HBM3','H200','B200','B300','GB200','GB300'): Q+= [f'"NVIDIA {n}" UUID 显卡',f'"NVIDIA {n}" "UUID: GPU" 环境 报错',f'"NVIDIA {n}" "UUID: GPU" 运行']
if TIERS:
    Q=[f'"NVIDIA {n}" "UUID: GPU" {w}' for n in('GeForce RTX 3090','GeForce RTX 4090','GeForce RTX 3060','GeForce RTX 4060','GeForce RTX 5090','GeForce RTX 3080','GeForce GTX 1080 Ti','GeForce RTX 2080 Ti','RTX A6000','RTX A5000','RTX 6000 Ada Generation','Quadro','Tesla T4','Tesla V100','Tesla P40','A10','L20','L40S') for w in('显卡','报错','运行')]
log=[]
for q in Q:
    for p in range(1,6):
        d=gh('search/issues?'+urllib.parse.urlencode({'q':q,'per_page':100,'page':p}))
        it=d.get('items',[]); log.append((q,p,d.get('total_count'),len(it),d.get('err','')))
        for i in it: take(i.get('body') or '',i['html_url'])
        if len(it)<100: break
for n in(() if TIERS else ('A800-SXM4-80GB','H800','H20','H20-3e','A800 80GB PCIe')):
    q=f'"NVIDIA {n} (UUID"'
    for p in(1,2,3):
        d=gh('search/code?'+urllib.parse.urlencode({'q':q,'per_page':100,'page':p}),'Accept: application/vnd.github.text-match+json'); it=d.get('items',[]); log.append((q,p,d.get('total_count'),len(it),d.get('err','')))
        for i in it:
            for t in i.get('text_matches',[]): take(t.get('fragment',''),i['html_url'])
        time.sleep(5)
        if len(it)<100: break
os.makedirs('data',exist_ok=True)
w=csv.writer(open(OUT+'.csv','w')); w.writerow(['uuid_sha256_16','device','chinese_text','china_only_model','url'])
c={}
for u,(d,z,url) in sorted(found.items(),key=lambda x:x[1]):
    only=any(re.search(r'\b'+k,d) for k in CN) or 'L20Y' in d
    w.writerow([hashlib.sha256(u.encode()).hexdigest()[:16],d,int(z),int(only),url]); k=(d,z); c[k]=c.get(k,0)+1
json.dump(log,open(OUT+'_queries.json','w'),ensure_ascii=False,indent=0)
for k in sorted(c): print(k,c[k])
print('queries',len(log),[l for l in log if l[4]][:3])
