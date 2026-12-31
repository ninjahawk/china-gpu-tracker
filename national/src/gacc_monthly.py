#!/usr/bin/env python3
"""China's own monthly customs bulletin (all origins): table 14 (computer lines of the commodity table) and table 16
(HS chapters 84 and 85 by origin). Every month 2025 and 2026, plus the year-to-date column of December 2022 to 2024.
Writes data/gacc_monthly.csv; values in thousand USD as printed. Raw pages are kept in raw/."""
import re,html,csv,os,subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
B='http://english.customs.gov.cn/'
M='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
def get(u,n):
    if not os.path.exists('raw/'+n): subprocess.run(['bash','src/get.sh',u,n],check=False,stdout=subprocess.DEVNULL)
    return open('raw/'+n,errors='replace').read() if os.path.exists('raw/'+n) else ''
def rows(t): return [[' '.join(html.unescape(re.sub('<.*?>','',c,flags=re.S)).replace('\xa0',' ').split()) for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',r,re.S)] for r in re.findall(r'<tr[^>]*>(.*?)</tr>',t,re.S)]
def num(s):
    s=s.replace(',','').replace(' ',''); return '' if s in('','-') else float(s)
out=[]
for y in (2022,2023,2024,2025,2026):
    idx=get(B+('statics/report/monthly.html' if y==2026 else f'statics/report/monthly{y}.html'),'gacc-idx-%d'%y)
    for tab in ('14','16'):
        i=max(idx.find(f'（{tab}）'),idx.find(f'({tab})')); cell=idx[i:idx.find('</tr>',i)]
        if i<0: print('no table',tab,y); continue
        for u,m in re.findall(r'(?i)href="?([^">\s]*statics/[0-9a-f-]{36}\.html)"?[^>]*>\s*(\w{3})',cell):
            if m not in M: continue
            k=M.index(m)+1
            if y<2025 and k!=12: continue
            if u.startswith('/'): u=B+u.lstrip('/')
            t=rows(get(u,f'gacc{tab}-{y%100}{k:02d}')); p=f'{y}{k:02d}'; n=0
            if tab=='14':
                on=False
                for r in t:
                    if not r: continue
                    if r[0].startswith('Automatic data processing machines and'): on=True
                    if on and len(r)>=6: out.append([p,'14',r[0],'all',r[1]]+([num(x) for x in r[2:4]]*2 if len(r)<8 else [num(x) for x in r[2:6]])); n+=1
                    if on and r[0].startswith('Parts and acc'): break
            else:
                h=next((r for r in t if r and r[0].startswith('Sec')),None)
                for r in t:
                    if h and r and r[0] in('84','85'):
                        for j,c in enumerate(h[1:]):
                            if any(s in c for s in('Taiwan','Malaysia','Mexico','United States','Korea','Hong Kong','Viet','Japan')):
                                out.append([p,'16','HS '+r[0],c.replace('，',', '),'','',*( (num(r[1+j]),'',num(r[1+j])) if len(r)==len(h) else (num(r[1+2*j]),'',num(r[2+2*j])) )]); n+=1
            if not n: print('nothing parsed',tab,p,u)
w=csv.writer(open('data/gacc_monthly.csv','w')); w.writerow('period table line origin unit qty value_kusd qty_ytd value_ytd_kusd'.split()); w.writerows(out); print(len(out),'rows')
