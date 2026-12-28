import csv,collections,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
R=list(csv.DictReader(open('data/trade.csv'))); f=lambda x: float(x or 0)
print('CN imports, world: year hs6 $B, M units, $/unit, $/kg')
for r in R:
    if r['series']=='CN imports by partner' and r['partner']=='0': print(r['period'],r['hs6'],round(f(r['value_usd'])/1e9,2),round(f(r['qty'])/1e6,2),round(f(r['value_usd'])/max(f(r['qty']),1)),round(f(r['value_usd'])/max(f(r['net_kg']),1)))
t=collections.defaultdict(list)
for r in R:
    if r['series']=='CN imports by partner' and r['partner']!='0' and r['hs6']!='854231': t[r['period'],r['hs6']].append((f(r['value_usd'])/1e9,r['partner'],round(f(r['value_usd'])/max(f(r['qty']),1))))
for k in sorted(t): print(k,[(round(a,2),b,c) for a,b,c in sorted(t[k],reverse=True)[:5]])
for r in R:
    if 'exports' in r['series'] and f(r['value_usd'])>2e8: print(r['series'],'to',r['partner'],r['period'],r['hs6'],round(f(r['value_usd'])/1e9,2))
m=collections.defaultdict(dict)
for r in R:
    if 'monthly' in r['series']: m[r['period']][r['hs6']]=round(f(r['value_usd'])/1e9,2)
for k in sorted(m): print(k,m[k])
