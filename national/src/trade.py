#!/usr/bin/env python3
"""UN Comtrade public preview: value and quantity of the HS6 codes AI hardware moves under. Writes data/trade.csv"""
import json,urllib.request,time,csv,os,sys
from datetime import datetime
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); os.makedirs('data',exist_ok=True)
CODES='847150,847180,847330,854231'
def get(freq,rep,period,partner,flow,codes=CODES):
    u=f'https://comtradeapi.un.org/public/v1/preview/C/{freq}/HS?reporterCode={rep}&period={period}&cmdCode={codes}&flowCode={flow}&customsCode=C00&motCode=0&partner2Code=0'+(f'&partnerCode={partner}' if partner is not None else '')
    for k in range(3):
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 research'}),timeout=60)); break
        except Exception as e: d={'data':[],'error':str(e)}; time.sleep(10)
    open('SOURCES-OPENED.log','a').write(f"{datetime.now():%F %T}\t{len(d.get('data') or [])} rows\t-\tcomtrade\t{u}\n"); time.sleep(3)
    return d.get('data') or []
rows=[]
def add(ds,tag):
    for r in ds: rows.append([tag,r['freqCode'],r['period'],r['reporterCode'],r['partnerCode'],r['flowCode'],r['cmdCode'],r['qty'],r['netWgt'],r['primaryValue']])
for y in range(2020,2026): add(get('A',156,y,None,'M'),'CN imports by partner')
for rep,n in((344,'HK'),(490,'TW'),(702,'SG'),(458,'MY'),(842,'US')):
    for y in range(2022,2026): add(get('A',rep,y,'156' if rep==344 else '156,344','X'),f'{n} exports')
for p in[f'{y}{m:02d}' for y in(2025,2026) for m in range(1,13)][:22]: add(get('M',156,p,0,'M'),'CN imports monthly')
w=csv.writer(open('data/trade.csv','w')); w.writerow('series freq period reporter partner flow hs6 qty net_kg value_usd'.split()); w.writerows(rows); print(len(rows))
