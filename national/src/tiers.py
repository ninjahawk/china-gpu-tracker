#!/usr/bin/env python3
"""Tiers T2 inference, T3 workstation, T4 gaming (PREREG amendment 10). Runs estimate.py first and uses its draws, so T1 stays as it is.
Units in thousands, FP16 dense in PFLOP/s per unit. Writes data/tiers.json. R = ledger ids, A = ASSUMPTION."""
import io,contextlib,json
with contextlib.redirect_stdout(io.StringIO()):
    import estimate as e
from estimate import np,N,ln,tri,q,INP
n0=set(INP); ASOF=2026.83
half4=tri('gaming and workstation cards: age at which half are gone',5,7,10,'A'); halfL=tri('laptop GPUs: age at which half are gone',4,5.5,7.5,'A'); half2=tri('inference cards: age at which half are gone',5,6.5,9,'A')
S=lambda h,y: 1/(1+np.exp((np.maximum(ASOF-(y+.5),0)-h)/(.2*h)))
# ---------------- T4 gaming
aib={2013:50,2014:44,2015:44,2016:50,2017:52,2018:45,2019:38.5,2020:41.5,2021:50,2022:38,2023:31,2024:34.7,2025:44.28,2026:24.3+11.22+3.5}  # R K01-K06; to 2018 and 2021 A
early=tri('world boards to 2018, factor',.85,1,1.12,'A'); nb=tri('laptop GPUs per year, world, million',20,28,38,'A; R K03 K05: about 20 M discrete in one quarter of which 12.5 M boards')
shA=tri('China share of world boards',.15,.22,.32,'A; R K10: 21.9 % of Steam users read Simplified Chinese'); shN=tri('China share of world laptop GPUs',.15,.21,.28,'A'); pro=tri('share of boards that are gaming cards',.88,.94,.98,'A')
A4=sum(aib[y]*(early if y<2019 else 1)*pro*shA*S(half4,y)+nb*(.85 if y==2026 else 1)*shN*S(halfL,y) for y in aib)*1e3
pc={y:52 for y in range(2013,2021)}; pc.update({2021:57,2022:48.5,2023:41.2,2024:39.7,2025:41,2026:31})  # R K07-K09; others A
dg=tri('Chinese PCs with a discrete GPU',.25,.35,.45,'A'); diy=tri('self-built PCs and later upgrades on top',1,1.15,1.35,'A')
B4=sum(pc[y]*S(half4,y) for y in pc)*dg*diy*1e3
gr={2015:2.8,2016:4.06,2017:5.51,2018:6.246,2019:5.518,2020:7.759,2021:12.462,2022:9.067,2023:10.447,2024:11.35,2025:16.042,2026:21.802*.72}
C4=sum(gr[y]*S(half4,y) for y in gr)*tri('China share of NVIDIA gaming revenue',.2,.3,.4,'A')/tri('NVIDIA gaming revenue per GPU, k$',.13,.18,.24,'A')/tri('NVIDIA share of units',.75,.82,.88,'A')*1e3
med=[float(np.median(x)) for x in(A4,B4,C4)]; far=max(med)/min(med)>2
x4=np.choose(e.rng.integers(0,3,N),[A4,B4,C4]) if far else A4
T4=x4*ln('T4 error factor',.65,1.54,'A, PREREG amendment 11'); f4=tri('mean FP16 PF, gaming card',.01,.025,.045,'A from R K13 K21, on the basis of the H100 figure (R K20)')
# ---------------- T3 workstation
pv={2018:1.130,2019:1.212,2020:1.053,2021:2.111,2022:1.544,2023:1.553,2024:1.878,2025:3.191,2026:3.0}; pv[2016]=.83; pv[2017]=.93
T3=sum(pv[y]*S(half4,y) for y in pv)*1e3*tri('China share of NVIDIA professional revenue',.12,.2,.3,'A')/tri('NVIDIA professional revenue per card, k$',.5,.9,2,'A')*tri('other makers on top',1.05,1.12,1.25,'A')*e.ml*ln('T3 error factor',.65,1.54,'A, PREREG amendment 11'); f3=tri('mean FP16 PF, workstation card',.015,.035,.07,'A')
# ---------------- T2 inference
p2=tri('NVIDIA revenue per inference card, k$',2,3.5,6,'A'); net=tri('networking and software share of China data-centre revenue',.08,.14,.22,'A')
rest=lambda t: np.clip(1-t-net,0,1); fy=17.108-e.nondc
nv2=(2.9*2*.21*.7*S(half2,2019)+e.dc2122*rest(e.t1a)*S(half2,2021)+.19*15.005*rest(e.t1a)*S(half2,2022))*1e3/p2
nv2=nv2+(.14*47.525*np.clip(1-e.fy24/(.14*47.525)-net,0,1)*S(half2,2023)+fy*np.clip(1-e.h20s-net,.02,1)*S(half2,2024)+ln('NVIDIA inference cards to China 2025-26, B$',.2,2.5,'A'))*1e3/p2
asc=(ln('Ascend 310 cards to 2023, k',120,700,'A')*S(half2,2021)+(1-e.t1)*tri('part of the Ascend rest that is inference cards',.2,.5,.9,'A')*(e.a24+e.a25+e.a26))
enf=(24.661*S(half2,2023)+38.045*S(half2,2024)+66.33+ln('Enflame Jan-Oct 2026, k',90,190,'A from R D rows revenue and price'))
oth=ln('Cambricon cloud cards to 2023, Kunlun 1 and 2, k',40,150,'A')
er2=ln('T2 error factor',.65,1.54,'A, PREREG amendment 11'); er2=er2*e.ml; T2=(nv2+asc+enf+oth)*er2
F2=(nv2*tri('mean FP16 PF, NVIDIA inference card',.05,.08,.12,'A; T4 to A10')+asc*tri('mean FP16 PF, Ascend 310 card',.01,.06,.12,'A')+enf*tri('mean FP16 PF, Enflame',.06,.12,.2,'A')+oth*.1)*er2
F3,F4=T3*f3,T4*f4; tot=e.cnU+T2+T3+T4; mix4=np.choose(np.random.default_rng(7).integers(0,3,N),[A4,B4,C4])
# same basis as the institute's published formula: everything shipped in the last six years, T1 and T2, nothing retired, all of the last quarter
gross1=sum(e.C[k][0]*e.C[k][2]*e.mc*(1 if k=='H200 licensed' else e.ml) for k in e.C)
G=gross1+F2/np.clip(S(half2,2023),.3,1)
sens=lambda y:[[round(c,2),k,s] for c,k,s in e.sens(y)[:8]]
o={'asof':'2026-10-31','T1_k':q(e.cnU),'T2_k':q(T2),'T3_k':q(T3),'T4_k':q(T4),'total_k':q(tot),'T1_EF':q(e.cnF),'T2_EF':q(F2),'T3_EF':q(F3),'T4_EF':q(F4),'T4_if_routes_mixed_k':q(mix4),
 'T2_nvidia_k':q(nv2*er2),'T2_ascend310_k':q(asc*er2),'T2_enflame_k':q(enf*er2),'T2_other_k':q(oth*er2),'T4_routes_median_k':med,'T4_mixture':bool(far),'T4_routes':{k:q(v) for k,v in zip(('boards and laptops shipped','PCs sold in China','NVIDIA revenue'),(A4,B4,C4))},
 'T1_T2_EF':q(e.cnF+F2),'six_year_gross_EF':q(G),'six_year_gross_share_above_ministry':float(np.mean(G>2592)),'sensitivity_total':sens(tot),'sensitivity_T2':sens(T2),'inputs':{k:{'low':v[1],'high':v[2],'form':v[3],'basis':v[4]} for k,v in INP.items() if k not in n0}}
if __name__=='__main__':
    json.dump(o,open('data/tiers.json','w'),indent=1,ensure_ascii=False)
    for k,v in o.items():
        if k!='inputs': print(k,[round(x,2) if isinstance(x,float) else x for x in v] if isinstance(v,list) else v)
