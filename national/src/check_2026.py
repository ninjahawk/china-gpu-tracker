#!/usr/bin/env python3
"""Checks for the 2026 customs input: the bulletin's lines against Comtrade, Hong Kong's export records, and growth against the ministry's figure. Writes data/check_2026.json. Nothing here enters the estimate."""
import csv,json,os,collections
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
G=[r for r in csv.DictReader(open('data/gacc_monthly.csv')) if r['table']=='14']; Y=lambda p:{r['line']:float(r['value_ytd_kusd'])/1e6 for r in G if r['period']==p}
C=collections.defaultdict(float); F=collections.defaultdict(float)
for r in csv.DictReader(open('data/trade.csv')):
    v=float(r['value_usd'] or 0)/1e9
    if r['series'].startswith('CN imports'):
        if r['partner']=='0': C[r['period'],r['hs6']]+=v
        elif r['partner'] in('490','458','484','842'): F[r['period'],r['hs6']]+=v
o={'bulletin_vs_comtrade_BUSD':{}}
for p in('202212','202312','202412','202512'):
    t=Y(p); y=p[:4]; tot=t['Automatic data processing machines and parts thereof']; rest=2*tot-sum(t.values())
    o['bulletin_vs_comtrade_BUSD'][y]={'8471.50 bulletin':round(t['Central processing units'],2),'8471.50 comtrade':round(C[y,'847150'],2),'8473.30 bulletin':round(t['Parts and accessories of automatic data processing machines'],2),'8473.30 comtrade':round(C[y,'847330'],2),'rest line':round(rest,2),'8471.80 comtrade':round(C[y,'847180'],2),'small codes':round(rest-C[y,'847180'],2),'four-origin share':round((F[y,'847150']+F[y,'847180'])/(C[y,'847150']+C[y,'847180']),3)}
def two(p): t=Y(p); return t['Central processing units']+2*t['Automatic data processing machines and parts thereof']-sum(t.values())
o['both_codes_plus_small_BUSD']={p:round(two(p),1) for p in('202509','202510','202512','202609','202610','202611')}
hk=collections.defaultdict(float); mon=collections.defaultdict(float)
for r in csv.DictReader(open('data/trade_monthly.csv')):
    if r['reporter']=='344' and r['partner']=='156': hk[r['period'][:4]]+=float(r['value_usd'])/1e9; mon[r['period']]+=float(r['value_usd'])/1e9
o['HK_exports_to_China_both_codes_BUSD']={k:round(v,2) for k,v in hk.items()}; o['HK_last_month']=max(mon); o['HK_same_months_without_March']={y:round(sum(v for k,v in mon.items() if k[:4]==y and k[4:]<=max(mon)[4:] and k[4:]!='03'),2) for y in('2025','2026')}; o['HK_same_months_2025']=round(sum(v for k,v in mon.items() if k[:4]=='2025' and k[4:]<=max(mon)[4:]),2)
j=json.load(open('data/estimate.json')); b=j['by_chip']; m=lambda k:b[k]['EF'][1]
new=m('Ascend 2026 to Oct')+m('H200 licensed')+m('NVIDIA, not sold under licence')*j['diverted_2026_BUSD'][1]/j['diverted_BUSD'][1]+.6*m('Cambricon cloud')+.5*m('MetaX, Moore Threads, Biren, Iluvatar')+.4*m('Hygon DCU')+.4*m('Kunlunxin P800')+.4*m('T-Head Zhenwu')
o['growth_2026_EF']={'ours, Jan-Oct 2026, middle values, shares of 2026 for five makers assumed':round(new),'ministry, over 1590 (Jan 2026) to 2592 (Sep 2026)':2592-1590}
json.dump(o,open('data/check_2026.json','w'),indent=1); print(json.dumps(o,indent=0))
