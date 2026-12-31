#!/usr/bin/env python3
"""Main ledger rows. Each quote is looked up in the fetched text; the build stops if one is missing. Merges the part files into LEDGER.csv."""
import csv,re,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
COL='id,side,count_type,stage,chip,tier,place,value,unit,date,counts_what,url,accessed,quote,method,overlaps,confidence,sourcing'.split(',')
LOG={}
for l in open('SOURCES-OPENED.log'):
    p=l.rstrip('\n').split('\t')
    if len(p)>4: LOG[p[3]]=p[4]
rows=[]
def r(id,side,ct,st,chip,tier,place,val,unit,date,what,src,quote,m,ov='',conf='high',sou='first-hand'):
    n=lambda s: re.sub(r'[\s|]+','',s)
    t=n(open(f'extracts/{src}.txt',errors='replace').read())
    for q in quote.split(' ... '):
        if n(q) not in t: print('MISSING',id,src,q[:80]); global bad; bad=1
    rows.append(dict(zip(COL,[id,side,ct,st,chip,tier,place,val,unit,date,what,LOG.get(src,'?'),{'K':'2026-12-29','Y':'2026-12-31'}.get(id[0],'2026-12-28'),quote,m,ov,conf,sou])))
bad=0
F='DOCUMENTED'
r('N01','CN',F,'S1','NVIDIA, all products','T1-T4','CN-M+CN-HK',17108,'M USD','FY2025 (Feb 2024-Jan 2025)','revenue billed to China incl. Hong Kong','nvda-20250126','China (including Hong Kong) | 17,108','03','S1: contains H20')
r('N02','CN',F,'S1','NVIDIA, all products','T1-T4','CN-M+CN-HK',10306,'M USD','FY2024','revenue billed to China incl. Hong Kong','nvda-20240128','China (including Hong Kong) | 10,306','03','contains A800 H800')
r('N03','CN',F,'S1','NVIDIA data centre','T1-T2','CN-M+CN-HK','19 % (FY2023), 14 % (FY2024)','share','FY2023, FY2024','China share of data-centre revenue','nvda-20240128','from 19% in fiscal year 2023 to 14% in fiscal year 2024','03','part of N02')
r('N04','CN',F,'S1','NVIDIA H20 under licence','T1','CN-M+CN-HK',60,'M USD','Aug 2025-Jan 2026','H20 revenue under US licences','nvda-20260125','approximately $60 million in H20 revenue','03')
r('N05','WORLD',F,'S1','NVIDIA compute','T1-T2','WORLD',162361,'M USD','FY2026','data-centre compute revenue','nvda-20260125','Compute | 162,361','03')
r('N06','WORLD',F,'S1','NVIDIA data centre','T1-T2','WORLD',271879,'M USD','FY2027 first nine months','data-centre revenue','nvda-20261025','271,879','03')
r('N07','CN',F,'S1','NVIDIA Hopper (H200)','T1','CN-M+CN-HK',2400,'M USD','quarter to 25 Oct 2026','Hopper data-centre revenue to China','nvda-20261025','Data Center Hopper products revenue to China during the quarter was $2.4 billion','03')
r('N08','CN',F,'S1','NVIDIA H200','T1','CN-M+CN-HK','under 890','M USD','quarter to 26 Jul 2026','H200 shipments under licence, stated as under 1 % of data-centre revenue','nvda-20260726','Those shipments account for less than 1% of Data Center revenue','03')
r('N09','CN','CHECK','S1','NVIDIA, all products','T1-T4','CN HQ, worldwide',11050,'M USD','quarter to 25 Oct 2026','revenue from customers with headquarters in China: includes a large OEM that sells worldwide, so NOT China demand','nvda-20261025','China (including Hong Kong) is comprised of a large OEM','03','never used as China sales')
r('N10','US',F,'S1','NVIDIA data centre','T1-T2','US+Europe','76','% of data-centre revenue from Taiwan-headquartered customers','FY2026','end customers in the US and Europe','nvda-20260125','we estimate 76% of Data Center revenue from Taiwan-headquartered customers was attributed to end customers based in the United States and Europe','03')
r('N11','CN',F,'S1','NVIDIA H20','T1','CN',4500,'M USD','quarter to Apr 2025','charge for H20 that could not be shipped (not units in China)','nvda-20260125','we incurred a $4.5 billion charge in the first quarter of fiscal year 2026 associated with H20','03')
r('N12','CN',F,'S1','NVIDIA H20','T1','WORLD',4000,'M USD','May-Jul 2025 vs Feb-Apr 2025','fall in H20 sales','nvda-20250727','driven by a $4.0 billion reduction in H20 sales','03')
r('P01','CN','PRICE','S4','A800','T1','CN-M',10000,'USD per unit','2023','order of 1 B$ for about 100,000 A800','a800order','orders worth $1 billion to acquire about 100,000 A800 processors','05','inside N02','med: unnamed sources via FT','unnamed sources')
r('P02','CN','PRICE','S4','H20','T1','CN-M',100000,'CNY per unit','May 2024','distributor price of H20; 910B over 120,000','h20p2','approximately 100,000 yuan per unit','05','','med','named press, unnamed sources')
r('G01','WORLD',F,'S1','NVIDIA Hopper; Blackwell','T1','WORLD ex China','4,000,000 Hopper; 6,000,000 Blackwell counted as two GPUs per package','units','to Oct 2025','cumulative units stated by the CEO','np-gtc','with Hopper, Nvida sold four million GPUs ... already shipped 6 million of the Blackwells','03','S1 of N05','med: scope read from a trade press report','named press, CEO statement')
r('H01','CN',F,'S1','Ascend, all models','T1-T2','WORLD, mostly CN-M','over 1,000,000','units','2026 (statement 12 Dec 2026)','shipments of Ascend; model mix and unit not defined','hw-xu26','2026年昇腾出货量超过百万','03','contains H02','med: unit undefined, period ends after the as-of date')
r('H02','CN',F,'S5','Ascend 910C','T1','WORLD, mostly CN-M','over 384,000 if every set is full (1,000 sets x up to 384)','units','to 17 Sep 2026','Ascend 910C supernodes deployed','tn-960','more than 1,000 Ascend 910C supernodes have been deployed','05','inside H01 and 2025','med: sets may be smaller than 384')
r('H03','CN',F,'S5','Ascend 910C','T1','WORLD, mostly CN-M','over 300 sets','sets of up to 384','to 18 Sep 2025','supernodes deployed','hw-xu25',"we've deployed more than 300 Atlas 900 A3 SuperPoDs",'05','inside H02')
r('H05','CN',F,'S5','Ascend 910C','T1','WORLD, mostly CN-M','over 750 sets','sets of up to 384','to Jul 2026','supernodes deployed','hw-950sp','昇腾384超节点已在全球部署750+套','05','inside H02')
r('S11','BOTH','SPEC','','Ascend 910C','T1','',781,'TFLOP/s FP16 per unit','','300 PFLOPS over 384 chips','hw-xu25','packs up to 384 Ascend 910C chips ... delivering up to 300 PFLOPS','03')
r('S12','BOTH','SPEC','','Ascend 950','T1','','1 PFLOPS FP8 (FP16 not stated)','per unit','','low-precision peak','hw-xu25','deliver 1 PFLOPS in FP8','03')
r('T-H1','CN',F,'S1','T-Head Zhenwu','T1','mostly CN-M',560000,'units','to Apr/May 2026','cumulative shipments','thead56b','真武系列芯片已累计出货56万片','03','Alibaba own use and sales','med: model mix and FP16 not stated')
r('C02','CN',F,'S5','Sugon 8000, domestic cards','T1','CN-M',100000,'cards','Jul 2026','first all-domestic 100,000-card system, in operation in Zhengzhou','sugon100k','全国产10万卡人工智能超集群——曙光8000正式落成投用','07','','med: FP16 not stated','official press')
r('C01','US',F,'S5','GB200, GB300','T1','US','110,000 GB200 + 440,000 GB300','units','25 Sep 2026','Colossus 2 running, plus 220,000 GB300 stated for the week after','toms-xai','Colossus 2 is 110k GB200 and 440k GB300','07','inside NVIDIA revenue','med: statement by the owner on X; prospectus of June confirms 110,000 GB200 and the first 110,000 GB300')
r('M01','CN','CHECK','S5','all intelligent computing','T1-T4','CN-M',2592,'EFLOP/s, precision not stated','30 Sep 2026','national intelligent computing capacity','miit-sep','截至9月底，我国智能算力规模达2592EFLOPS','06','contains every chip in CN-M data centres','med: scope not published in detail','official')
r('M02','CN','CHECK','S5','all intelligent computing','T1-T4','CN-M',2185,'EFLOP/s FP16','30 Jun 2026','national intelligent computing capacity','miit-jun','我国智能算力规模达2185EFLOPS（FP16）','06','inside M01','med','official')
r('M03','CN','CHECK','S5','China Mobile','T1-T4','CN-M',112.7,'EFLOP/s FP16','30 Jun 2026','operator total','op-2026','智算总规模达11.27万PFLOPS(FP16)','06','inside M02','med','trade press citing the report')
r('B01','CN','AWARDED','S4','Ascend supernode cards','T1','CN-M',52160,'cards','16 Dec 2026 (after the as-of date)','China Mobile second supernode tender, about 510,900 CNY per card','cm-266','此次集采合计52160卡','05','inside H01 or 2027','high','named press on the public notice')
r('B02','CN','AWARDED','S4','Ascend supernode cards','T1','CN-M',20480,'cards','Oct 2026','China Mobile first supernode tender','cm-266','较第一批20480卡','05','inside H01 or 2027','high','named press on the public notice')
r('B03','CN','AWARDED','S4','Ascend servers','T1','CN-M',5705,'servers','2026','China Telecom supernode N series, all to Ascend partners','op-2026','智算超节点N系列5705台','05','inside H01 or 2027','med','trade press')
r('X01','CN','CHECK','S1','Blackwell','T1','CN-ABROAD',7.5,'B USD','to 2026','chips one Singapore firm supplied to data centres in Southeast Asia that Chinese firms use','crs','$7.5 billion worth of Blackwell chips to data centers in Southeast Asia accessed by PRC firms','08','same as E027','med','CRS report citing press')
r('S01','BOTH','SPEC','','A100','T1','',312,'TFLOP/s FP16 dense','','','sp-a100','312 TFLOPS | 624 TFLOPS*','03')
r('S02','BOTH','SPEC','','H100, H800','T1','',989.5,'TFLOP/s FP16 dense','','half of the 1,979 stated with sparsity','sp-h100','1,979 teraFLOPS','03')
r('S03','BOTH','SPEC','','H200','T1','',989.5,'TFLOP/s FP16 dense','','half of the 1,979 stated with sparsity; 4.8 TB/s','sp-h200','1,979 TFLOPS','03')
r('S04','BOTH','SPEC','','B200, GB200','T1','',2500,'TFLOP/s FP16 dense per GPU','','360 PFLOPS sparse over 72 GPUs, halved','sp-gb200','360 PFLOPS ... Dense is one-half sparse spec shown','03')
r('S05','BOTH','SPEC','','GB300','T1','',2500,'TFLOP/s FP16 dense per GPU','','360 PFLOPS sparse over 72 GPUs, halved','sp-gb300','360 PFLOPS','03')
r('S06','BOTH','SPEC','','Rubin','T1','',4000,'TFLOP/s FP16 dense per GPU','','22 TB/s','sp-vr2','| FP16/BF16² | 288 PFLOPS | 8 PFLOPS | 4 PFLOPS |','03')
r('S07','BOTH','SPEC','','MI300X','T1','',1300,'TFLOP/s FP16 dense','','','sp-mi300','1.3 PFLOPs','03')
r('S08','BOTH','SPEC','','MI355X','T1','',2500,'TFLOP/s FP16 dense','','','sp-mi355','2.5 PFLOPs','03')
r('H04','CN','CHECK','S0','Ascend, advanced','T1','CN-M','at most 200,000','units','2025 (statement June 2025)','US official statement on what Huawei can produce in 2025','h04b','capable of producing at most 200,000 Huawei Ascend chips','04','contradicts H03 trend and method 11','low: basis not given; interest of the speaker','official, via named press')
r('S10','BOTH','SPEC','','Ascend 910B','T1','','up to 400 (first 910: 320)','TFLOP/s FP16','','best of at least four 910B versions','s10','capable of 400 FP16 TFLOPS','03','','med: think-tank reading of vendor papers','named analysis')
r('N13','CN',F,'S1','AMD MI308','T1','CN-M',390,'M USD','Oct-Dec 2025','MI308 sales in China; about 100 M USD more guided for the next quarter','amdcn','$390 million in sales from the MI308 AI chip in China','03','','med','company statement via named press')
r('U073','WORLD',F,'S1','Broadcom XPU share','T1','WORLD',75,'% of AI revenue','quarter to 1 Nov 2026','custom accelerators as share of AI semiconductor revenue','avgoq4','accounting for approximately 75% of its AI semiconductor revenue','03','','med','company statement via named press')
r('N14','CN',F,'S1','NVIDIA H20','T1','CN-M+CN-HK, nearly all',4600,'M USD','quarter to 27 Apr 2025','H20 sales before the licence rule','nvda-20250427','Sales of our H20 products were $4.6 billion for the first quarter of fiscal year 2026','03')
r('N15','WORLD',F,'S1','NVIDIA data centre','T1-T2','WORLD','47,525 (FY2024); 15,005 (FY2023); 10,613 (FY2022)','M USD','FY2022-FY2024','data-centre revenue','nvda-20240128','Data Center | $ | 47,525 | $ | 15,005 | $ | 10,613','03')
r('N16','WORLD',F,'S1','NVIDIA data centre','T1-T2','WORLD',107610,'M USD','quarter to 25 Oct 2026','data-centre revenue','nvda-20261025','Data Center | $ | 107,610','03','inside N06')
r('N17','WORLD',F,'S1','NVIDIA compute','T1-T2','WORLD',111027,'M USD','FY2026 first nine months','data-centre compute revenue','nvda-20251026','111,027','03','inside N05')
r('R01','US','PARAM','','Llama 3.1 405B','','','3.8e25','FLOP','2024','training compute','llama3','3.8 × 1025','09')
r('R02','CN','PARAM','','DeepSeek-V3 on 2,048 H800','','CN-M',2.788,'M H800 GPU hours','2024','full training','dsv3','2.788M H800 GPU hours','09')
J='named press on market research'
r('K01','WORLD',F,'S1','desktop graphics cards, all makers','T4 (some T3)','WORLD','44.28 (2025); 34.7 (2024)','M boards','2024, 2025','boards shipped worldwide','jpr-aib25','44.28 million graphics cards in calendar 2025, up from 34.7 million units in 2024','10','K05 other years','med',J)
r('K02','WORLD',F,'S1','desktop graphics cards','T4 (some T3)','WORLD','about 31 (2023); nearly 38 (2022)','M boards','2022, 2023','boards shipped worldwide','aib-24','up from around 31 million in 2023 but down from nearly 38 million in 2022','10','','med',J)
r('K03','WORLD',F,'S1','discrete GPUs, desktop and laptop','T4 (some T3)','WORLD',20,'M GPUs','Apr-Jun 2026','estimate of the news site, not of the market researcher','jpr-q226','around 20 million discrete GPUs were sold by AMD, Intel, and Nvidia in Q2','10','contains K05 of that quarter','low','named press, own estimate')
r('K04','WORLD',F,'S1','desktop graphics cards','T4 (some T3)','WORLD','41.5 (2020); about 3 less in 2019','M boards','2019, 2020','boards shipped worldwide','aib-20','around 41.5 million discrete graphics cards for desktop PCs in 2020, which is about 3 million more than 2019','10','','med',J)
r('K05','WORLD',F,'S1','desktop graphics cards','T4 (some T3)','WORLD',24.3,'M boards','Jan-Jun 2026','boards shipped worldwide','aib-26','For the first half of 2026, 24.3 million desktop AIBs were shipped','10','','med',J)
r('K06','WORLD',F,'S1','desktop graphics cards','T4 (some T3)','WORLD',11.22,'M boards','Jul-Sep 2026','boards shipped worldwide','cn-aib3','当季全球台式机独立显卡出货量为1122万张','10','','med',J)
r('K07','CN',F,'S3','PCs, all kinds','T4 cross-check','CN-M',48.5,'M PCs','2022','desktops, laptops and workstations shipped','cpc5','reached 48.5 million units, a decline of 15% from 2021','10','','med',J)
r('K08','CN',F,'S3','PCs, all kinds','T4 cross-check','CN-M',41.2,'M PCs','2023','PCs shipped','cpc1','PC shipments in 2023 totaled 41.2 million units','10','','med',J)
r('K09','CN',F,'S3','PCs, all kinds','T4 cross-check','CN-M',39.7,'M PCs','2024','PCs shipped','cpc2','Full-year PC shipments fell 4% to 39.7 million units','10','','med',J)
r('K10','WORLD','PARAM','S6','Steam survey','T4','WORLD',21.90,'% of surveyed users','Nov 2026','users who set Simplified Chinese','steam-hw','Simplified Chinese 21.90%','10','','med: voluntary survey, jumps between months')
r('K12','BOTH','SPEC','','RTX 4090, RTX 3090 Ti, RTX 2080 Ti','T4','','330.3; 160; 113.8','TFLOP/s FP16 dense','','tensor peak without sparsity','ada-wp','Peak FP16 Tensor TFLOPS 113.8 160/3202 330.3/660.62','03')
r('K13','BOTH','SPEC','','RTX 5050, RTX 5060, RTX 5070, RTX 5090','T4','','52.6; 76.8; 123.5; 419.2','TFLOP/s FP16 dense','','tensor compute without sparsity','wk50','Tensor compute [sparse][d] | 52.6 [105.3] | 76.8 [153.5] | 94.9 [189.8] | 123.5 [246.9] | 177.4 [354.8] | 225.1 [450.2] | 419.2 [838.4]','03','','med: encyclopedia table','Wikipedia')
r('K14','BOTH','SPEC','','A10','T2','',125,'TFLOP/s FP16 dense','','','sp-a10','125 teraFLOPS | 250 teraFLOPS*','03')
r('K15','CN',F,'S1','Iluvatar, all boards','T1+T2','CN-M','7,800 (2022); 16,800 (2024); 15,700 (Jan-Jun 2025)','boards','2022 to Jun 2025','boards shipped, training and inference together','iluv2','2022年至2024年，公司出货量从7800片增至2024年的1.68万片。2025年上半年，公司出货量为1.57万片','03','','med','named press on the prospectus')
r('K16','CN',F,'S5','PCs in internet cafes and esports hotels','T4','CN-M',11.36,'M terminals','31 Dec 2025','terminals of the trade, by its association; nearly all need a gaming card, a few are cloud terminals','cafe1','行业终端保有量1136万台','10','inside the T4 estimate','med: association count, cards not stated','trade association via named press')
r('K17','WORLD',F,'S1','NVIDIA professional visualization','T3','WORLD','3,191; 1,878; 1,553','M USD','FY2026, FY2025, FY2024','revenue','nvda-20260125','Professional Visualization | 3,191 | 1,878 | 1,553','03')
r('K18','WORLD',F,'S1','NVIDIA gaming','T4 cross-check','WORLD','16,042; 11,350; 10,447','M USD','FY2026, FY2025, FY2024','revenue','nvda-20260125','Gaming | 16,042 | 11,350 | 10,447','03')
r('K19','WORLD',F,'S1','NVIDIA edge computing (gaming, workstation, cars and more)','T3+T4 cross-check','WORLD',21802,'M USD','FY2027 first nine months','revenue','nvda-20261025','Edge Computing | 8,234 | 5,791 | 21,802 | 16,388','03')
r('K20','BOTH','SPEC','','H100, A100','T1','','1000; 312 with FP16 and with FP32 accumulate','TFLOP/s FP16 dense','','shows that the training figures are on the FP32-accumulate basis too','hopper','Peak FP16 Tensor TFLOPS with FP32 Accumulate1 | 312/6242 | 1000/20002','03')
r('K21','BOTH','SPEC','','RTX 4090, RTX 3090 Ti, RTX 2080 Ti','T4','','165.2; 80; 56.9','TFLOP/s FP16 dense, FP32 accumulate','','basis used for gaming and workstation cards','ada-wp','Peak FP16 Tensor TFLOPS 56.9 80/1602 165.2/330.42 with FP32 Accumulate1','03','same cards as K12')
r('K22','CN','PARAM','S5','all AI servers','T1+T2','CN-M','sum over the last six years of AI servers shipped x average speed in that year','formula','Sep 2023','how the research institute of the ministry (CAICT) calculates national intelligent computing power','caict23','智能算力规模按照我国近 6 年 AI 服务器算力总量估算。我国智能算力=∑近六年（年 AI 服务器出货规模*当','06','method behind M01 and M02, if the ministry uses it','med: the ministry does not say that it uses this formula; the 2023 paper converts to FP32, the ministry states FP16','official institute')
r('K23','CN','CHECK','S5','all intelligent computing','T1-T4','CN-M',788,'EFLOP/s FP16','30 Jun 2025','national intelligent computing capacity','m788','截至6月底，我国在用算力中心机架总规模达1085万标准机架，智能算力规模达788EFLOPS（FP16）','06','earlier value of M01','med','official via Xinhua')
r('K24','CN','CHECK','S5','all intelligent computing','T1-T4','CN-M','over 1590','EFLOP/s, precision not stated','21 Jan 2026','national intelligent computing capacity','m1590','智能算力规模超过1590 EFLOPS','06','earlier value of M01','med','official via Xinhua')
# session of 31 December 2026
r('Y01','CN',F,'S1','NVIDIA H200 under licence','T1','CN-M+CN-HK','about 127000','chips','stated 17 Dec 2026','H200 sold to China under licence, sworn oral statement of the US Commerce Secretary; "just under 130,000" at another point; names no single delivery','luttr','They sold about 127,000 chips were sold under the H200 license ... only sold just under 130,000 of those chips','03','same chips as N07 and N08','high','transcript of the hearing')
r('Y02','CN','CHECK','S1','H200 and MI325X','T1','CN','over 879000','chips approved, not delivered','May 2026','approvals by the US licensing office, stated by a House committee','cnbc1119','approved the sale of more than 879,000 AI chips to Chinese companies','03','contains Y01','med','named press on a committee document')
r('Y03','CN','CHECK','S5','all intelligent computing','T1-T4','CN-M',1882,'EFLOP/s FP16','31 Mar 2026','national intelligent computing capacity','m1882','截至3月底，我国智能算力规模达1882 EFLOPS（FP16）','06','earlier value of M01','med','official, trade press')
r('Y04','CN','CHECK','S5','all intelligent computing','T1-T4','CN-M',2592,'EFLOP/s FP16','30 Sep 2026','same figure as M01, here with its precision; 52 sites of over 10,000 cards','prov5','全国智能算力规模达2592EFLOPS（FP16），同比增长146%，万卡以上智算设施建成52个','06','same as M01','med','head of a ministry institute, named press')
r('Y05','CN','CHECK','S5','all intelligent computing','T1-T4','CN-M',2185,'EFLOP/s FP16, in use','30 Jun 2026','the ministry institute calls the figure capacity in use, next to racks in use','peo912','在用标准机架达1556万架，在用智能算力规模达2185EFLOPS（FP16）','06','same as M02','high','official institute, party press')
r('Y06','CN','CHECK','S5','all intelligent computing, Hebei','T1-T4','CN-M',556.1,'EFLOP/s, in use','Jun 2026','Hebei province, first in the country, 2.504 million racks in use','heb3','河北省在用智算规模556.1EFLOPS ... 在用标准机架250.4万架，均位居全国第一','06','inside M02','high','named press on the institute report')
r('Y07','CN','CHECK','S5','all intelligent computing, regions','T1-T4','CN-M','east 55.9; centre 10.6; west 32.6; north-east 0.9','% of M02','30 Jun 2026','regional split of the national figure','miit-jun','其中东部、中部、西部、东北地区智算规模占全国比例分别是55.9%、10.6%、32.6%、0.9%','06','inside M02','high','official press conference')
r('Y08','CN','CHECK','S5','all intelligent computing, eight national hubs','T1-T4','CN-M',1388,'EFLOP/s, built','2025','87.3 % of the national total, which makes that total 1,590','idx26b','家枢纽（含十大集群）已建成智算规模达 1388EFLOPS，占全国总规 ... 模比重达 87.3%','06','inside K24','high','official institute')
r('Y09','CN','PARAM','S5','computing centres','-','CN-M','list of projects built, under construction and planned','survey','early 2025','how records reach the authorities: localities report every project upward','idx26b','设施系统性摸排工作，组织各地全面梳理上报已建、在建及拟建项目','06','','med','official institute; does not say that the national figure is the sum of this list')
r('Y10','CN','CHECK','S5','all intelligent computing','T1-T4','CN-M','1590 (2025); 9800 (target 2030)','EFLOP/s','five-year plan 2026-2030','base value and target of the national plan; no definition given','plan155','智能算力规模（每秒百亿亿次浮点运算） 1590 9800','06','1590 same as K24','high','official plan')
r('Y11','CN','CHECK','S5','China Unicom','T1-T4','CN-M','over 45','EFLOP/s, precision not stated','30 Jun 2026','operator total','op-2026','智算总规模超45EFLOPS','06','inside M02','med','trade press citing the report')
r('Y24','CN','CHECK','S5','China Telecom','T1-T4','CN-M','70.8 own; 118.8 with connected','EFLOP/s, precision not stated','30 Sep 2026','operator total','op-2026','智算总规模超118.8EFLOPS，其中自有70.8EFLOPS','06','own part inside M01; connected part belongs to others','med','trade press citing the report')
r('Y12','CN',F,'S2','Biren BR106','T1','CN-M','590 (2023); 9344 (2024); 2216 (first half 2025)','chips sold','2023 to Jun 2025','units sold per half-year or year','biren-prosp','BR106                  –         590    9,344      600    2,216','04','one of the four smaller makers','high')
r('Y13','CN',F,'S2','Biren, all computing products','T1','CN-M',1168.1,'M CNY','first half 2026','revenue','biren-ir2026','1,168,117      58,150','04','one of the four smaller makers','high')
r('Y14','CN','CHECK','','Moore Threads S6000, T1000','T1','CN-M',0,'units sold so far','29 Dec 2026','new training and inference chips announced; no sales revenue yet','mt-1229','该产品尚未形成销售收入','04','','high')
r('Y15','CN','CHECK','','Hygon DCU-4G','T1','CN-M','samples only','','15 Dec 2026','new chip in customer sampling; no revenue at scale yet','hygon-1215','目前处于客 ... 户送样及生态适配阶段 ... 该产品尚未形成规模化销售收入','04','','high')
fm=lambda x: f'{float(x):,.0f}'
GM=[t for t in csv.DictReader(open('data/gacc_monthly.csv')) if t['table']=='14' and t['period'] in('202610','202611')]
k=16
for t in GM:
    nm={'Central processing units':'processing units, HS 8471.50','Parts and accessories of automatic data processing machines':'parts and accessories, HS 8473.30','Automatic data processing machines and parts thereof':'computers and parts, total'}.get(t['line'])
    if not nm: continue
    q=t['line']+(' - - '+fm(t['value_kusd'])+' - '+fm(t['value_ytd_kusd']) if not t['qty'] else ' '+t['unit']+' '+' '.join(fm(t[c]) for c in('qty','value_kusd','qty_ytd','value_ytd_kusd')))
    r(f'Y{k}','CN','CHECK','S1',nm,'T1-T4','CN-M',round(float(t['value_ytd_kusd'])/1e3),'M USD',f"Jan to {t['period'][4:]}/2026",'imports of China from all origins, own monthly customs bulletin','gacc14-'+t['period'][2:],q,'02','holds AI chips, general servers, networking, memory','high'); k+=1
# customs rows straight from data/trade.csv
T=list(csv.DictReader(open('data/trade.csv'))); PN={'490':'Taiwan','458':'Malaysia','484':'Mexico'}
i=0
for y in range(2020,2026):
    for p,h in(('490','847180'),('490','847150'),('458','847150'),('484','847180')):
        for t in T:
            if t['series']=='CN imports by partner' and t['period']==str(y) and t['partner']==p and t['hs6']==h and float(t['value_usd'])>5e7:
                i+=1; v=float(t['value_usd']); q=float(t['qty'] or 0)
                rows.append(dict(zip(COL,[f'T{i:02d}','CN','DOCUMENTED','S2',f'HS {h[:4]}.{h[4:]}','T1-T4','CN-M',round(v/1e6,1),'M USD',str(y),f'China imports, origin {PN[p]}'+(f'; {q:,.0f} units, {v/q:,.0f} USD per unit' if q else ''),f'https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=156&period={y}&cmdCode={h}&flowCode=M&partnerCode={p}','2026-12-28',f"primaryValue {t['value_usd']}, qty {t['qty']}",'02','S2: contains N rows and diverted hardware','high for the value, low for what is inside','official'])))
import collections
c=collections.Counter(u['device'] for u in csv.DictReader(open('data/uuid_census.csv')) if u['china_only_model']=='1')
for k,(d,n) in enumerate(sorted(c.items())): rows.append(dict(zip(COL,[f'I{k+1:02d}','CN','PROVEN-a','S6',d,'T1','China-market model, place not shown',n,'distinct board UUIDs','to Dec 2026','boards of a model sold only into China, by UUID in public GitHub posts','https://api.github.com/search/issues (queries in data/uuid_census_queries.json)','2026-12-28','see data/uuid_census.csv','01','UUIDs de-duplicated','high for distinct boards','first-hand logs'])))
rows.append(dict(zip(COL,['I10','CN','PROVEN-a','S6','B300 (reports as L20D)','T1','48 located in CN-M, 42 not located',90,'distinct board UUIDs','Oct 2026','boards in a public benchmark record of one company','https://github.com/ninjahawk/china-gpu-tracker','2026-12-28','At least 90 physically distinct NVIDIA B300 GPUs','01','UUIDs de-duplicated','high','own census'])))
rows.append(dict(zip(COL,['I11','CN','PROVEN-a','S6','H200 (reports as H20D, H20Z, L20X)','T1','not located',13,'distinct board UUIDs','to Dec 2026','boards under China-market names in public issues','https://github.com/ninjahawk/china-gpu-tracker','2026-12-28','results by GPU class, H200 row','01','UUIDs de-duplicated','high','own census'])))
if os.path.exists('data/uuid_census_tiers.csv'):
    c=collections.Counter()
    for u in csv.DictReader(open('data/uuid_census_tiers.csv')):
        d=u['device']
        t='T3' if re.search(r'Quadro|A6000|A5000|A4000|A2000|Ada|PRO',d) else 'T4' if re.search(r'GeForce|^RTX [2345]0|^GTX',d) else 'T2' if re.search(r'T4|V100|P40|P4|P100|A10|A30|L4|L20|L40|A40|A16|A2$',d) and not re.search('A100|A800',d) else None
        if t and u['chinese_text']=='1': c[t]+=1
    for k,t in enumerate(('T2','T3','T4')): rows.append(dict(zip(COL,[f'I{k+21}','CN','PROVEN-a','S6','NVIDIA, several models',t,'post in Chinese, place not shown',c[t],'distinct board UUIDs','to Dec 2026','boards by UUID in public GitHub posts written in Chinese','https://api.github.com/search/issues (queries in data/uuid_census_tiers_queries.json)','2026-12-29','see data/uuid_census_tiers.csv','01','UUIDs de-duplicated','med: Chinese text does not prove the place','first-hand logs']))); print(t,c[t])
if bad: sys.exit('quotes missing, ledger not written')
for f in('ledger_domestic.csv','ledger_us_enf.csv'): rows+=list(csv.DictReader(open(f)))
ids=[x['id'] for x in rows]; assert len(ids)==len(set(ids)),[i for i in ids if ids.count(i)>1]
w=csv.DictWriter(open('LEDGER.csv','w'),COL); w.writeheader(); w.writerows(rows)
print(len(rows),'rows',collections.Counter(x['count_type'] for x in rows)); print('no url:',[x['id'] for x in rows if not x['url'].startswith('http')][:20])
