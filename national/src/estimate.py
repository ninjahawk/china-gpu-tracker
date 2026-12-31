#!/usr/bin/env python3
"""National estimate, version 1. Monte Carlo over stated distributions; R = ledger ids, A = ASSUMPTION.
Writes data/estimate.json and data/estimate.md. As-of 31 Oct 2026. Units in thousands, FP16 dense in PFLOP/s per unit, EF = EFLOP/s."""
import numpy as np, json, os, csv
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
N=200_000; rng=np.random.default_rng(20261228); Z=1.2815515655; INP={}
def ln(k,p10,p90,src):               # lognormal by its 10/90 points
    m,s=(np.log(p10)+np.log(p90))/2,(np.log(p90)-np.log(p10))/(2*Z); x=np.exp(m+s*rng.standard_normal(N)); INP[k]=(x,p10,p90,'lognormal 10/90',src); return x
def tri(k,a,b,c,src): x=rng.triangular(a,b,c,N); INP[k]=(x,a,c,f'triangular mode {b}',src); return x
def q(x): return [float(v) for v in np.percentile(x,[10,50,90])]
# ---- specs, dense FP16 PF and memory TB/s
SP={'A100':(.312,2.0),'H100':(.9895,3.35),'H20':(.148,4.0),'H200':(.9895,4.8),'B200':(2.5,8.0),'R200':(4.0,22.0),'MI308':(None,None)}
ret=tri('retirement per year',.03,.06,.12,'A'); lag=tri('share of last quarter installed',.5,.75,1,'A')
sv=lambda age: np.exp(-ret*age)
# ================= CHINA, mainland =================
C={}   # name -> (gross units k, age years, FP16 PF, mem TB/s, by-year key)
t1a=tri('T1 share of China data-centre revenue FY21-23',.35,.5,.65,'A')
dc2122=tri('China share of data-centre revenue FY21-22',.15,.21,.26,'A; R N03 covers FY23-24 only')*(6.696+10.613)
a100p=tri('A100/A800 price to NVIDIA, k$',8.5,10.5,13,'R P01 for A800')
C['A100 (2020-Jan 2023)']=((dc2122+.19*15.005)*1e3*t1a/a100p,4.6,.312,2.0)
fy24=.14*47.525*tri('T1 chip share of China data-centre revenue FY24, networking out',.6,.75,.88,'A')
sa=tri('A800+A100 share of that',.2,.35,.55,'A'); h800p=tri('H800/H100 price, k$',21,26,32,'A')
C['A800 (FY24)']=(fy24*sa*1e3/a100p,3.2,.312,2.0); C['H800, H100 legal (FY24)']=(fy24*(1-sa)*1e3/h800p,3.1,.9895,3.35)
nondc=tri('China revenue outside data centre FY25, B$',3.0,4.1,5.8,'A from R N01,N02')
h20s=tri('H20 share of China data-centre revenue FY25',.7,.85,.93,'A'); h20p=tri('H20 price to NVIDIA, k$',9,11,13,'R P02')
C['H20']=(((17.108-nondc)*h20s+4.6+.06)*1e3/h20p,1.9,.148,4.0)
h2v=tri('Hopper to China to Jul 2026, B$',.1,.4,.85,'R N08')+2.4; h2=tri('H200 sold under licence, k',100,127,135,'R Y01'); cnm=tri('share of licensed H200 inside mainland',.1,.35,.8,'A, press says most must stay outside')
C['H200 licensed']=(h2*cnm*(.3+.7*lag),.2,.9895,4.8)
C['AMD MI308']=((.39+.10)*1e3/tri('MI308 price, k$',9,12,15,'A'),.8,tri('MI308 FP16 PF',.15,.25,.8,'A'),4.0)
TR=[t for t in csv.DictReader(open('data/trade.csv')) if t['series']=='CN imports by partner' and (t['hs6'],t['partner']) in {('847180','490'),('847150','490'),('847150','458'),('847180','484'),('847150','484'),('847150','842'),('847180','842')}]
yr=lambda y: sum(float(t['value_usd']) for t in TR if t['period']==str(y))/1e9
base=sum(yr(y) for y in(2020,2021,2022))/3; excess=sum(yr(y)-base for y in(2023,2024,2025))
markup=tri('customs value over NVIDIA price for legal chips',1,1.15,1.4,'A')
legal=(fy24+(17.108-nondc)*h20s+4.6+.39)*markup
ais=tri('AI share of the unexplained customs excess',.08,.4,.85,'A')
# PREREG amendment 13: January to October 2026 from China's own monthly bulletin (all origins)
G={t['line']:float(t['value_ytd_kusd'])/1e6 for t in csv.DictReader(open('data/gacc_monthly.csv')) if t['table']=='14' and t['period']=='202610'}
g50=G['Central processing units']; gtot=G['Automatic data processing machines and parts thereof']; grest=2*gtot-sum(G.values())
v26=(g50+grest-tri('small codes inside the rest line, B$ a year',1.0,1.4,1.8,'R 2022-2025')*10/12)*tri('share of the four origins 2026',.40,.55,.70,'A, PREREG amendment 15; Comtrade 0.69 in 2024, 0.65 in 2025')
ex26=v26-base*10/12; sm26=np.maximum(ex26-(h2v*cnm+.10)*markup,0)*ais
if os.environ.get('LOWAI2026'): sm26=sm26*.6
if os.environ.get('OLD2026'): sm26=ln('diverted hardware Jan-Oct 2026, B$',.8,7,'A; no customs data for 2026')
smo=np.maximum(excess-legal,0)*ais; smv=smo+sm26
smp=ln('diverted price per GPU with server, k$',35,83,'R E018 E033 E034')
C['NVIDIA, not sold under licence']=((smo*sv(1.8)+sm26*(.7+.3*lag)*sv(.4))/sv(1.6)*1e3/smp,1.6,tri('their mean FP16 PF',.9,1.4,1.9,'A'),5.5)
# domestic
a26=1000*tri('Ascend 2026 above the stated million',1,1.1,1.3,'R H01')*tri('part shipped by 31 Oct',.7,.79,.86,'A')*(.8+.2*lag)
t1=tri('T1 packages per stated Ascend unit',.5,.85,1,'A; H01 does not define its unit')
a25=ln('Ascend 2025, k',220,750,'A, between R H03 (300 sets by Sep) and R H04 (US official: at most 200k)'); a24=ln('Ascend 2024, k',150,480,'A'); a23=ln('Ascend to 2023, k',60,220,'A')
C['Ascend to 2024']=((a23+a24)*t1,2.7,tri('FP16 PF 910B',.3,.34,.4,'R S10 partly'),1.6)
C['Ascend 2025']=(a25*t1,1.3,tri('mean FP16 PF 2025',.36,.48,.65,'A from R S11'),2.2)
C['Ascend 2026 to Oct']=(a26*t1,.4,tri('mean FP16 PF 2026',.42,.56,.72,'A from R S11'),2.6)
C['T-Head Zhenwu']=(560+ln('Zhenwu May-Oct 2026, k',80,320,'A'),1.0,ln('mean FP16 PF Zhenwu',.125,.32,'A, vendor gives none'),2.7)
fx=7.1
C['Cambricon cloud']=(40+(6477+9526*tri('Cambricon 2026 to Oct over 9 months',1.0,1.08,1.15,'A'))/tri('Cambricon price per card, kCNY',42,57,80,'R D rows 2025: revenue/units'),.8,tri('mean FP16 PF Cambricon',.25,.4,.75,'A'),2.4)
C['Kunlunxin P800']=(ln('Kunlunxin P800, k',90,280,'A; 32k cluster on record'),1.0,.345,1.8)
C['Hygon DCU']=(ln('Hygon DCU T1, k',150,500,'A; 100k-card system on record R C02'),1.0,tri('mean FP16 PF DCU',.19,.3,.5,'A'),1.6)
C['MetaX, Moore Threads, Biren, Iluvatar']=(ln('four smaller makers, k',170,420,'R D rows to 2025; 2026 from revenue'),.7,tri('mean FP16 PF small makers',.125,.2,.4,'A'),1.5)
mc=ln('China model error (missed channels, bias)',.72,1.39,'A, PREREG amendment 8'); mu=ln('US model error',.80,1.25,'A, PREREG amendment 7')
if os.environ.get('NOFACTOR'): mc=mu=np.ones(N)
ml=tri('share of China-booked and Chinese-made chips inside the mainland',.85,.95,1,'A')
U={k:v[0]*sv(v[1])*mc*(1 if k=='H200 licensed' else ml) for k,v in C.items()}; out_=sum(U[k]*(1/ml-1) for k in U if k!='H200 licensed'); outF=sum(U[k]*C[k][2]*(1/ml-1) for k in U if k!='H200 licensed'); F={k:U[k]*C[k][2]/1e3*1e0 for k in C}   # k units*PF=1e18 -> EF
for k in F: F[k]=U[k]*C[k][2]          # thousand units x PF = EF
H=.9895; geo={k:U[k]*np.sqrt(C[k][2]/H*C[k][3]/3.35) for k in C}; mem={k:U[k]*C[k][3]/3.35 for k in C}
cnU,cnF=sum(U.values()),sum(F.values()); cnG,cnMem=sum(geo.values()),sum(mem.values())
hk=h2*(1-cnm)*(.3+.7*lag); ab=ln('Chinese-controlled abroad, k GPUs',90,550,'A; anchor CRS: 7.5 B$ through one firm'); abF=ab*tri('mean FP16 PF abroad',1.2,2.0,2.5,'A')
cwU,cwF=cnU+hk+ab+out_,cnF+hk*H+abF+outF
# ================= UNITED STATES =================
us=tri('share of NVIDIA ex-China units inside the US',.52,.63,.74,'A from R U066-U070, N10'); usown=tri('US-controlled share worldwide',.68,.78,.87,'A from R N10')
hop=4000*tri('Hopper units, stated 4 M, scope',.7,.95,1.05,'R G01'); a1=ln('A100 ex China, k',900,2000,'A from R N rows')
bw1=3000*tri('Blackwell packages to Oct 2025, stated 6 M dies',.92,1,1.05,'R G01')
cs=tri('compute share of data-centre revenue FY27',.79,.83,.87,'A, FY26 was 83.8% (R N05)')
rub=(107.610*cs)*tri('Rubin share of Q3 FY27 compute',.05,.2,.4,'A'); rk=rub*1e3/tri('Rubin price per GPU, k$',48,58,75,'A')
bp=tri('Blackwell compute revenue per package, k$',32,37,44,'A, fits R G01')
q3=(107.610*cs-rub-2.4); early=(162.361-111.027)+(271.879-107.610)*cs
b2=early*.96*1e3/bp; b3=q3*1e3/bp
nvF=lambda s: s*(a1*.312*sv(4.3)+hop*H*sv(2.4)+bw1*2.5*sv(1.5)+b2*2.5*sv(.6)+b3*2.5*lag+rk*4*lag)
nvU=lambda s: s*(a1*sv(4.3)+hop*sv(2.4)+bw1*sv(1.5)+b2*sv(.6)+(b3+rk)*lag)
nvM=lambda s: s*(a1*2*sv(4.3)+hop*3.7*sv(2.4)+bw1*8*sv(1.5)+b2*8*sv(.6)+b3*8*lag+rk*22*lag)/3.35
avgo=3.8+12.2+20.1+58.2
tp=avgo*tri('XPU share of Broadcom AI revenue',.6,.7,.76,'R U rows, call: 75% in last quarter')*tri('Google share of that',.7,.83,.92,'A')*1e3/ln('Broadcom revenue per TPU, k$',6,14,'A'); tpf=tri('mean BF16 PF per TPU',.8,1.3,1.9,'A from R U041-U045')
g_us=tri('share of Google and AWS chips in the US',.65,.76,.9,'R U067 U070')
tr=ln('Trainium2/3, k',1500,3800,'R U033-U034 plus A for 2026'); amd=ln('AMD MI300-MI355 revenue ex China, B$',14,26,'A')*1e3/tri('AMD price, k$',15,20,26,'A')
oth=ln('Maia, MTIA and others, k',200,1000,'A')
cuU=lambda s,g: (tp+tr)*sv(1)*(.85+.15*lag)*g+amd*sv(1)*s+oth*g; cuF=lambda s,g: ((tp*tpf+tr*.667)*(.85+.15*lag)*g+amd*1.9*s)*sv(1)+oth*.8*g
usU,usF=(nvU(us)+cuU(us,g_us))*mu,(nvF(us)+cuF(us,g_us))*mu; uwU,uwF=(nvU(usown)+cuU(usown,1.))*mu,(nvF(usown)+cuF(usown,1.))*mu
usMem=(nvM(us)+((tp*4.0+tr*3.3)*g_us+amd*6*us+oth*2*g_us)*sv(1)/3.35)*mu
M1=usF/cnF; M1w=uwF/cwF; Mmem=usMem/cnMem; Mgeo=np.sqrt(M1*Mmem)
# ================= largest single cluster =================
own=rng.random(N)<.75   # A: 75 % that the owner's September count is right, else only what the June prospectus states
cl_us=np.where(own,(110+440)*2.5+220*2.5*tri('GB300 third block running by 31 Oct',0,.6,1,'R C01'),220*2.5); 
cl_us=cl_us*tri('share of Colossus 2 usable as one run',.4,.8,1,'A')
cl_cn=100*tri('FP16 PF per card, Sugon 8000',.19,.3,.5,'A; vendor gives none')*tri('share usable as one run (CN)',.4,.8,1,'A')
alt=ln('unrecorded larger Chinese cluster, EF',15,90,'A; scenario only, no record states one') #'other Chinese cluster (Ascend or NVIDIA), EF',15,90,'A; no record states one')
M2=cl_us/cl_cn; M2alt=cl_us/np.maximum(cl_cn,alt)
# ================= output =================
out={'asof':'2026-10-31','china_units_k':q(cnU),'china_EF_fp16':q(cnF),'china_H100e_k':q(cnF/H),'china_H100e_geo_k':q(cnG),'china_H100e_mem_k':q(cnMem),'hk_units_k':q(hk),'abroad_units_k':q(ab),'controlled_units_k':q(cwU),'controlled_EF':q(cwF),
 'us_units_k':q(usU),'us_EF_fp16':q(usF),'us_H100e_k':q(usF/H),'us_controlled_EF':q(uwF),'M1':q(M1),'M1_controlled':q(M1w),'M1_memory':q(Mmem),'M1_geo':q(Mgeo),'M2':q(M2),'M2_if_unrecorded_larger_cluster':q(M2alt),'customs_excess_2023_25_BUSD':[excess]*3,'diverted_BUSD':q(smv),'diverted_2026_BUSD':q(sm26),'imports_2026_four_origins_BUSD':q(v26),'imports_2026_excess_BUSD':q(ex26),'DeepSeek_V3_days_us':q(2.788e6*H/(cl_us*1e3*24)),'DeepSeek_V3_days_cn':q(2.788e6*H/(cl_cn*1e3*24)),'cluster_us_EF':q(cl_us),'cluster_cn_EF':q(cl_cn),
 'by_chip':{k:{'units_k':q(U[k]),'EF':q(F[k])} for k in C},'us_nvidia_EF':q(nvF(us)*mu),'us_custom_EF':q(cuF(us,g_us)*mu),
 'domestic_units_k':q(sum(U[k] for k in list(C)[7:])),'domestic_share_EF':q(sum(F[k] for k in list(C)[7:])/cnF)}
L=3.8e25 # Llama 3.1 405B, stated in its paper
for n,x,e in(('all',usF,cnF),('one',cl_us,cl_cn)):
    out[f'days_llama_{n}_us']=q(L/(x*1e18*.35*86400)); out[f'days_llama_{n}_cn']=q(L/(e*1e18*.35*86400))
def rk_(x): return np.argsort(np.argsort(x))
def sens(y): r=rk_(y); return sorted(((float(np.corrcoef(rk_(v[0]),r)[0,1]),k,v[4]) for k,v in INP.items()),key=lambda t:-abs(t[0]))[:12]
S={'china_units':sens(cnU),'china_EF':sens(cnF),'M1':sens(M1),'M2':sens(M2)}
va=lambda y:[sum(c*c for c,k,s in S[y] if s.startswith('A')),sum(c*c for c,k,s in S[y])]
out['sensitivity']={k:[[round(c,2),n,s] for c,n,s in v] for k,v in S.items()}; out['assumption_share_of_top_variance']={k:round(va(k)[0]/va(k)[1],2) for k in S}
out['inputs']={k:{'low':v[1],'high':v[2],'form':v[3],'basis':v[4]} for k,v in INP.items()}
sfx='_nofactor' if os.environ.get('NOFACTOR') else '_old2026' if os.environ.get('OLD2026') else '_lowai2026' if os.environ.get('LOWAI2026') else ''
json.dump(out,open(f'data/estimate{sfx}.json','w'),indent=1,ensure_ascii=False)
f=lambda v: ' / '.join(f'{x:,.0f}' if abs(x)>=20 else f'{x:,.2f}' for x in v)
md=['| quantity | 10 % / median / 90 % |','|---|---|']+[f'| {k} | {f(v)} |' for k,v in out.items() if isinstance(v,list) and len(v)==3 and isinstance(v[0],float)]
md+=['','| chip family (mainland) | units, thousand | EFLOP/s FP16 |','|---|---|---|']+[f"| {k} | {f(v['units_k'])} | {f(v['EF'])} |" for k,v in out['by_chip'].items()]
md+=['']+[f'**{y}**: '+'; '.join(f'{n} {c:+.2f} [{s[:1]}]' for c,n,s in v[:7]) for y,v in S.items()]+['',str(out['assumption_share_of_top_variance'])]
open(f'data/estimate{sfx}.md','w').write('\n'.join(md)); print('\n'.join(md))
