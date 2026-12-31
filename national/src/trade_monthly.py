#!/usr/bin/env python3
"""Monthly mirror data, UN Comtrade public preview: exports of Hong Kong, Malaysia, the US and Singapore to China (and to Hong Kong) under HS 8471.50 and 8471.80, 2024 to the newest month. Writes data/trade_monthly.csv"""
import json,urllib.request,time,csv,os
from datetime import datetime
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
rows=[]
for y,m in [(y,m) for y in(2024,2025,2026) for m in range(1,13)][:34]:
    u=f'https://comtradeapi.un.org/public/v1/preview/C/M/HS?reporterCode=344,458,842,702&period={y}{m:02d}&cmdCode=847150,847180&flowCode=X&partnerCode=156,344&customsCode=C00&motCode=0&partner2Code=0'
    d=[]
    for k in range(4):
        try: d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 research'}),timeout=60)).get('data') or []; break
        except Exception: time.sleep(12)
    open('SOURCES-OPENED.log','a').write(f"{datetime.now():%F %T}\t{len(d)} rows\t-\tcomtrade\t{u}\n")
    rows+=[[r['period'],r['reporterCode'],r['partnerCode'],r['cmdCode'],r['qty'],r['primaryValue']] for r in d]; time.sleep(3)
w=csv.writer(open('data/trade_monthly.csv','w')); w.writerow('period reporter partner hs6 qty value_usd'.split()); w.writerows(rows); print(len(rows))
