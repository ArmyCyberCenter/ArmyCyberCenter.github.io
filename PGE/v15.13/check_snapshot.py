"""Check the thirty-five public tables in this v15.13 folder. Python 3.10+, no network.
Snapshot checks validate the extract and declared relationships. They cannot
authenticate the underlying submissions. Compare the register with e-GP.
"""
from pathlib import Path
from collections import Counter,defaultdict
import csv,hashlib,datetime,re,json
here=Path(__file__).resolve().parent
def verify(b,label):
    if not b:raise ValueError(label)
def sha(a):return hashlib.sha256(a).hexdigest()
content_hashes={
    "account_checks": "1157b5a149ab763ec3d9f68959abf1ec59a12ab0c02f11e3f780165f900e4370",
    "agreements": "998e7d268066d2699246d5cd4263eb1376bed2ee7e205cf246b6c0a742b89767",
    "annual": "5dfa32bc472348206004cb34642ff93a2742b084bc9295f2415c88a2af71aa54",
    "attachment_checks": "8d32c85afab4de54c33825f856ac4cf726b2ea4a38c15000d66ca5e84435eeda",
    "benchmark": "f79c79e0e399c8aa4804352cbdf2e3f6dece18baa510c89a94841a57258d8b99",
    "bids": "21d8cd094e63f9b603867f5386f541b5199b81a95e65d68b46bc3d8ce425f22e",
    "collector_checks": "b7873dafe3287e4106f939449ad68a043ca7c0cf388eb1ac81f4a0a42cffce53",
    "conflicts": "653f9754aa88b5dac343db0f75328bd492af10d0850cea3ab0d052cdfa428883",
    "context": "81903e866525dcdc12f6dc73327c92d8165d045d1a02bc259c45d5a1ef489a4b",
    "direction_checks": "2bc4aa643087142d5e63905c94489aeed131fb4c3706e8ed2d96d69f1aae612b",
    "drafts": "7de48a35e1ba9182941dcb1581b5dea8b8dc5fbb767c5f7ee29627057da445b3",
    "estimate_lines": "ced3259632fb6d01fc5e6aeb3c7c30632b56e3249e29df1a74422e079cbf1132",
    "field_audit": "95e0570128fc804bde11c1e3f06b1bcf8d4f928d9b080b13b2f5fef08f6ef961",
    "followup": "0f4916477f5a6f3ab1e7593b2853e2ef94dd6f144ebbf087cdf64b39f6878231",
    "gaps": "10fdd3690c69e1863db229ae77a89b5f774598e2a441ecb32b8cee13b9abfa75",
    "k_months": "4f6e7ae6a90aafab485c53512f284c7c7e9c41a9660527e8e46f160bce675e00",
    "k_ranges": "3bfcc0d05de463b7f0a4249117cebc6adaa609ad59687fc36bb5249025529b50",
    "k_rules": "8d38c98a06f32e5dd24e11e37b262202f53554dfd43ebc7d1ef8e5bd638d4b48",
    "nearby": "9b7b52786b9979300f918d542255088755c9601a76fa1a82e318672d51e8861e",
    "office_periods": "370b88dd9c0f03f4f88885202ec06178aff6805e2926f1b63c12a2e680b47f93",
    "office_trace": "f4c565faac1bce26382d3608cacec08e170d7c5ade19f31dec78f2f798cbe66e",
    "offset_limits": "1fa23ac586160928a36c60d8305e3d32ac0c539172dd86c0ae877b96c72b69d3",
    "progress": "93c2555ab49f33134b2bd42e575a8839c703a01657d6e498e527b711fa0bbeae",
    "quantity_tests": "47eae1f0cd231ded20546c79aa527f46f4c2768dfa3cb03ba4153041c83b5327",
    "recovery": "337a2a87e44049df9487030772e36a7098755fd83132efabcb3399a728c85555",
    "registers": "e6ecd2d7dc18ea57a37cfa1bc7fc04f0aa29eb13b04fdebd2f98e12adaf9098c",
    "report_check": "a26e5d6a7ec7ddfed267b9abfc913515ca14f6d88d34d769a9f66bb19706bc4b",
    "row_checks": "6ce97f581052c0a4cb44fa3fd0acb38e3e00fbfafce7d1bbbbff9b9210c1528b",
    "row_order": "d61ebb733834e9bdf17c9f057d2f37634a941bc9c59411f2f0809d7f91057527",
    "stage_blocks": "a8b335517d540ac2c2e61c57a15603773e21d273e7c3d70e75ac113e00afd273",
    "stage_check": "c17618f81dfbdb299a8c844d230b9c43d8e0c9e72904cb4a29d566ba3446cbe1",
    "stage_inputs": "0e2407d521ed84c160769ec3ae2847d375b42661b00bf23e76f46129aa46aafc",
    "stage_order": "6720436f3c572ea6d2dfcfcacb9f76c11d874f0080a63e98eff24925ee85caa6",
    "verified": "523d4f6cf9e1a502b980a28834cae27f82fb650aa4bb131c9cd468584e05ae18",
    "whole_fits": "b69f1a237842e768875ac06b82749eefe403f730252e463a76a1862fa699aa39"
}
def table(n):
    where=here/(n+'.csv')
    verify(sha(where.read_bytes().replace(b'\r\n',b'\n'))==content_hashes[n],n+' content differs')
    with where.open(encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f);data=list(reader)
        verify(len(set(reader.fieldnames))==len(reader.fieldnames),n+' duplicate columns')
    for r in data:
        verify(None not in r and None not in r.values() and ((r.get('unit') in ('Khorat','Udon') and re.fullmatch(r'20\d\d-\d\d',r['period'])) if n in ('office_periods','account_checks','offset_limits','office_trace') else (r['case_ref'] in ('Sa_Kaeo','Toner','C1','C2','C3','C4','C5')) if n=='row_checks' else bool(re.fullmatch(r'20\d\d-\d\d',r['month'])) if n=='k_months' else bool(r['section'] and r['variable_weights']) if n=='k_rules' else re.fullmatch(r'\d{11}',r['id'])),n+' shape')
        verify(not any(re.match(r'^\s*[=+@-]',x)for x in r.values()),n+' spreadsheet syntax')
    return data
def keyed(n):
    raw=table(n);d={r['id']:r for r in raw}
    verify(len(raw)==len(d),n+' duplicate ID')
    return d
b=keyed('benchmark');l=keyed('verified');q=keyed('recovery');g=keyed('gaps');c=keyed('conflicts');r=keyed('registers')
a=table('context');e=table('bids')
verify((len(b),len(l),len(q),len(c),len(a))==(695,157,372,6,8),'cohort')
verify(q.keys()=={i for i,u in b.items() if u['source']!='ACT'},'recovery frame')
verify(g.keys()=={i for i,u in b.items() if u['listed']==''},'unresolved identity')
verify(r.keys()=={i for i,u in b.items() if u['source']=='EGP'},'official sources')
verify(len(g)+len(r)==274 and not g.keys()&r.keys(),'partition')
verify(c.keys()<=r.keys() and not c.keys()&g.keys(),'historical six')
verify({u['id']for u in a if u['role']=='market_inquiry'}==c.keys() and all(not u['listed'] and not u['pair'] for u in a),'price inquiries')
by=defaultdict(list)
for u in e:
    k=u['id']
    verify(k in q and u['source']==b[k]['source'] and u['alias'] in ('PGE','B','other'),k+' offer source')
    by[k].append(u)
for k,v in b.items():
    verify(int(v['satang'])>0 and v['method'] in ('EB','SEL') and v['winner']in ('PGE','B','other'),k+' contract')
    p,peer,both=[v[t]for t in ('pge','peer','pair')]
    if k in g:
        verify(not any([p,peer,both,v['source']]) and not by.get(k) and q[k]['decision']=='UNKNOWN',k+' unknown')
        verify(g[k]['stage']=='UNKNOWN' and g[k]['method']==v['method'] and g[k]['fy']==v['fy'] and int(g[k]['archive_count'])==int(g[k]['archive_readable'])+int(g[k]['archive_missing']),k+' archive')
        continue
    verify(v['stage']=='listed' and int(v['listed'])>0 and p in ('True','False') and peer in ('True','False') and str(p==peer=='True')==both,k+' membership')
    if k in q:
        z=by[k];labels=[x['alias']for x in z]
        verify(q[k]['decision']==v['source'] and all(q[k][f]==v[f]for f in ('listed','fy','method','pge','peer')),k+' mirrors')
        verify(sorted(int(x['slot'])for x in z)==list(range(1,int(v['listed'])+1)),k+' numbered slots')
        verify([str(s in labels)for s in ('PGE','B')]==[p,peer],k+' aliases')
    if k in r:
        u=r[k]
        verify(u['listed']==v['listed'] and u['dga_satang']==v['satang'] and u['method']==v['method'] and u['fy']==v['fy'],k+' official comparison')
        verify((not u['passed'] or 0<=int(u['passed'])<=int(u['listed'])) and 2550<int(u['egp_fy'])<2580,k+' evaluations')
        datetime.date.fromisoformat(u['submission_date'])
        verify(u['source_url']=='https://process5.gprocurement.go.th/egp-agpc01-web/announcement' and re.fullmatch('[a-f0-9]{64}',u['sha256']),k+' provenance')
        verify(int(u['award_satang'])>0 and (u['basis']=='equal')==(u['dga_satang']==u['award_satang']),k+' unit check')
for k,z in l.items():
    if z['buyer']=='กรมสรรพสามิต' and z['method'] in ('EB','SEL'):
        verify(k in b and all(b[k][j]==z[j]for j in ('listed','source','pge','peer','winner','method')),k+' legacy view')
verify(sum(int(z['satang'])for z in l.values()if z['winner']=='PGE')==234042160000,'legacy award sum')
verify(371600177+3140688823==int(r['67109033360']['award_satang']) and r['67109033360']['basis']=='member','venture scope')
verify({k:int(r[k]['listed'])for k in c}=={'67089364949':2,'67099422829':3,'67099551533':2,'67099551787':3,'68099400450':2,'68099469706':3},'six receipt counts')
verify(r["62087576777"]["listed"]=="8" and q["62087576777"]["price_check"]=="cross_document","eight-filing evidence")
verify(r["62087576777"]["sha256"]=="67c806768632818711cddd1a56702905f903643ad8092a0d48d9313bd374299e","opening summary digest")
verify({u["winner"]for u in b.values()if not u["listed"]}<={"other"},"all focal awards covered")
verify(sum(v["winner"]!="other" for v in b.values())==97,"award cohort")
composite={k for k in r if q[k]['price_check']=='cross_document'}
verify(composite=={'66037298094','62087576777'} and all(b[k]['pge']==b[k]['peer']=='False' for k in composite),'two separate cross-document controls')
verify(r['66037298094']['listed']==r['66037298094']['passed']=='2' and r['66037298094']['award_satang']=='1572880000','second count')
verify(not g and len(r)==274 and sum(x['pair']=='True' for x in b.values())==45,'complete project-level scope')
verify(len(r)-57+len(g)==217,"v15.5 partition")
for src in ['ACT' ,'DGA','XLSX','EGP','']:
    rows=[v for v in b.values() if v['source']==src]
    print(src or 'Unresolved',len(rows),'projects,',sum(t['pair']=='True'for t in rows),'observed overlaps')
print('Cumulative e-GP filing rows',sum(int(x['listed'])for x in r.values()),'assessed',sum(int(x['listed'])for x in r.values() if x['passed']),'passed',sum(int(x['passed'])for x in r.values() if x['passed']))
print('PASS',len(b)-len(g),'usable lists among',len(b),'projects and',len(g),'unknowns')

annual=keyed('annual')
verify(len(annual)==17 and sum(int(x['printed_names']) for x in annual.values())==59,'annual report rows')
for k,t in annual.items():
    verify(b[k]['method']=='EB' and t['report'].startswith('https://www.excise.go.th/'),k+' annual reference')
    z='buyer_only' if k in g else ('count_and_labels_agree' if all((b[k]['listed']==t['printed_names'],b[k]['pge']==t['printed_PGE'],b[k]['peer']==t['printed_B'])) else 'different')
    verify(t['comparison']==z,k+' separate comparison')
print('PASS   annual list comparison kept separate')

A=keyed('agreements')
verify(len(A)==20 and sum(int(v['root_rows']) for v in A.values())==29,'contract display scope')
verify(set(A)=={k for k,v in r.items() if v['basis']=='other'}-{'63017545442'},'previously identified cohort')
groups=Counter()
residual={}
for k,x in A.items():
    z=r[k]
    verify(all(z[n]==x[n] for n in ('method','fy','egp_fy','award_satang','dga_satang')),k+' frozen roles')
    verify(datetime.date.fromisoformat(x['notice_date'])<=datetime.date.fromisoformat(x['contract_date']),k+' order')
    verify(x['scope'] in ('member','conflict','contract') and re.fullmatch('[0-9a-f]{64}',x['capture']),k+' code')
    d,contract,award,notice=map(int,(x['dga_satang'],x['contract_satang'],x['award_satang'],x['notice_satang']))
    verify(all(a>0 for a in (d,contract,award,notice)) and d!=award,k+' estimates')
    if x['scope']=='member':
        verify(contract==award==notice and contract==int(x['other_member_satang'])+d and x['root_rows']=='3',k+' member partition')
    else:
        verify(not x['other_member_satang'],k+' not a member decomposition')
        if x['scope']=='contract':
            verify(d==contract,k+' contract linked')
        else:
            verify(contract!=d and contract!=award,k+' differing contract')
            residual[k]=d-contract
    groups[x['scope']]+=1
verify(groups=={'member':4,'contract':14,'conflict':2},'stage counts')
verify(residual=={'61077369414':8592683,'63107292670':57461372},'outstanding signed differences in satang')
verify(sum(int(x['other_member_satang'] or 0) for x in A.values())==13356190000,'member totals')
verify([k for k,x in A.items() if x['notice_satang']!=x['award_satang']]==['65107013923'],'notice exception')
print('PASS   20 project controls and 29 contract rows. Two contract differences remain open.')
print('These checks test transcribed amounts. They cannot establish the reasons for changes or any actual disbursement.')
F=keyed('field_audit')
T=keyed('followup')
verify(len(F)==328 and len(T)==4,'case audit counts')
verify(set(F)=={k for k,v in b.items() if {'2561','2562','2564','2566'}&set(v['fy'].split('|'))},'fixed fiscal slice')
verify(Counter(x['contract_fields'] for x in F.values())=={'month':92,'multi':4,'zero':1,'exact':231},'reference categories')
verify(sum(int(z['archive_rows']) for z in F.values())==336,'contract row counts')
for k,y in F.items():
    verify(y['same_date_amount_bag']==y['same_status_bag']=='1' and 0<int(y['archive_rows'])==int(y['detail_rows']),k+' dates, status, amounts')
    verify(int(y['contract_total_satang'])==int(y['archive_project_satang']),k+' line total')
    verify((y['same_project_total']=='1')==(int(y['detail_project_satang'])==int(y['archive_project_satang'])),k+' basis')
    verify((y['contract_fields']=='multi')==(int(y['archive_rows'])>1),k+' multiplicity')
verify([k for k,y in F.items() if y['same_project_total']=='0']==['63027145391'],'cross-year case')
z=F['63027145391']
verify(2417500000+493300000+int(z['contract_total_satang'])==int(z['detail_project_satang'])==2949980000,'fiscal scope bridge')
for k,v in T.items():
    verify(v['resolution']=='open' and v['archive_satang']==v['dga_satang']==F[k]['contract_total_satang'],k+' archive')
    verify(v['reference_pattern']==F[k]['contract_fields'] and int(v['archive_sequence'])==int(F[k]['first_sequence']),k+' reference pattern')
    verify(re.fullmatch('[a-f0-9]{64}',v['archive_file_hash']),k+' archive digest')
    if v['issue']=='amount':
        verify(v['egp_satang']==A[k]['contract_satang'] and int(v['balance_satang'])==residual[k],k+' exact residual')
    else:
        verify(k in composite and v['issue']=='receipt' and v['blank_assigned']=='no' and int(v['matched_nonempty'])+1==int(r[k]['listed']),k+' receipt')
verify({k for k in T if T[k]['issue']=='amount'}==set(residual),'same outstanding projects')
z=T['63107292670']
verify(int(z['earlier_budget_satang'])+int(z['annual_budget_satang'])==1703340000,'two-year budget')
verify(int(z['annual_budget_satang'])-int(z['reduction_satang'])==int(z['egp_satang']),'conditional budget match')
verify(int(z['dga_satang'])-int(z['annual_budget_satang'])==53879965,'remaining difference above the allocation')
print('PASS   328 projects, 336 contract lines, 93 literal differences among 324 single contracts')
print('PASS   two cross-source balances and two unidentified receipts remain open')
R9=keyed('report_check')
S9=keyed('drafts')
P9=table('office_periods')
L9={(z['unit'],z['period']):z for z in P9}
verify(len(R9)==6 and len(S9)==3 and len(P9)==len(L9)==53,'new controls')
verify({k for k,z in R9.items() if z['award_key_in_offers']=='no'}=={'62087576777','66037298094'},'key coverage')
for k,z in R9.items():
    verify(z['known_filings']==r[k]['listed'] and z['dga_satang']==r[k]['dga_satang'] and z['award_satang']==r[k]['award_satang'],k+' comparison')
    verify(int(z['known_filings'])-int(z['offer_rows'])==int(z['award_key_in_offers']=='no'),k+' row counts')
    verify(re.fullmatch('[a-f0-9]{64}',z['report_sha256']),k+' print digest')
    if k in T:verify(z['contract_satang']==T[k]['egp_satang'],k+' prior observation')
for k,z in S9.items():
    verify(sum(map(int,z['weights'].replace('%','').split()))==100 and k in R9,k+' schedule')
    verify(re.fullmatch('[a-f0-9]{64}',z['source_sha256']),k+' package digest')
previous={}
for (unit,month),z in sorted(L9.items()):
    sequence=int(month[:4])*12+int(month[5:])
    fields=[z[t+'_satang']for t in ('opening','debit','credit_magnitude','closing')]
    tag='no_pair'
    if z['status']=='present':
        o,de,cr,cl=map(int,fields)
        verify(o+de-cr==cl and min(o,de,cr,cl)>=0,month+' row equality')
        if unit in previous and previous[unit][0]==sequence-1:tag='same' if previous[unit][1]==o else 'break'
        previous[unit]=(sequence,cl)
    else:verify(z['status']=='not_identified' and not any(fields),'missing cells')
    verify(tag==z['continuity'],month+' opening continuity')
verify(Counter(z['continuity']for z in P9)=={'same':41,'break':6,'no_pair':6},'month comparisons')
def n9(u,t,f):return int(L9[u,t][f+'_satang'])
def v9(k,f):return int(R9[k][f+'_satang'])
by,ph,bp,pk='61077369414','61067298418','63107292670','63057174068'
verify(n9('Khorat','2020-05','credit_magnitude')==v9(ph,'contract')+v9(by,'contract')==1612788417,'pooled credit')
verify(v9(by,'dga')-v9(by,'contract')==v9(by,'award')*30//100-n9('Khorat','2019-10','debit')==8592683,'first residual')
verify(n9('Udon','2022-09','closing')==v9(bp,'contract')==1359088593,'September balance')
verify(v9(bp,'dga')-v9(bp,'contract')==v9(bp,'award')*26//100-n9('Udon','2022-06','debit')==57461372,'second residual')
verify(v9(pk,'award')-29059004+16003849==v9(pk,'contract'),'Phuket nonmatch')
def subsets9(k):
    weights=list(map(int,S9[k]['weights'].replace('%','').split()))
    distribution=Counter({0:1})
    for x in weights[:-1]:distribution+=Counter({a+x:i for a,i in distribution.items()})
    distribution[100]=1
    return distribution
verify(subsets9(by)[30]==7 and subsets9(bp)[26]==21,'nonunique subset percentages')
print('PASS 6 report controls, 3 drafts, 53 monthly observations, two numerical reconciliations')
print('No assignment of a blank receipt, transaction link, payment, or reason for a change follows from these tests.')

# Office trial balances. Select only changes on codes reported on both sides.
from itertools import combinations
import sys
Q10=table('account_checks'); U10=table('row_checks')
verify(len(Q10)==258 and len(U10)==7,'comparison scope')
def signed10(z):
    return int(z['magnitude_satang'])*{'up':1,'down':-1,'flat':0}[z['direction']]
ops10=defaultdict(dict)
flow10=defaultdict(dict)
for j,z in enumerate(Q10,2):
    k,m,g,t=z['unit'],z['period'],z['ledger_item'],z['measure']
    a10=signed10(z)
    verify((k,m) in L9 and abs(a10)==int(z['magnitude_satang']),'month source and sign')
    if t=='boundary':
        verify(a10 and g not in ops10[k,m],'unique changed account')
        ops10[k,m][g]=(a10,z['offset_member']=='yes',j)
    else:flow10[k,m,g][t]=a10
for key,h in flow10.items():
    verify(h['opening']+h['debit']+h['credit']==h['closing'] and h['debit']>=0>=h['credit'],'posting totals')
w10='construction'
A10='structures_clearing'
def flowval(m,g,t):return flow10['Khorat' if m<'2021' else 'Udon',m,g][t]
FY10=sum(z['debit'] for (k,m,g),z in flow10.items() if g==A10 and m<'2019-10')
gross10=flowval('2019-10',A10,'debit')
oct10=n9('Khorat','2019-10','debit')
verify(FY10==684053000 and gross10==599567317==-flowval('2019-10',A10,'credit'),'structures clearing')
verify(FY10+gross10-oct10==v9(by,'dga') and FY10+oct10==v9(by,'contract'),'Bua Yai, gross only')
def sept10(g,t):return flowval('2022-09',g,t)
def gapval(m,g):return ops10['Udon',m][g][0]
stage10=-gapval('2022-08','goods_receipt')+sept10('work_clearing','debit')
may10=n9('Udon','2022-05','closing')
verify(may10+n9('Udon','2022-06','debit')+stage10==v9(bp,'contract'),'Udon, selected movements')
verify(may10+stage10+v9(bp,'award')*26//100==v9(bp,'dga'),'Udon, post hoc reconstruction')
verify(sept10('other_equipment','opening')+sept10('work_clearing','debit')==n9('Udon','2022-09','debit'),'equipment check')
verify(v9(bp,'award')-int(T[bp]['annual_budget_satang'])+gapval('2022-07','goods_receipt')==50000,'near miss')
verify(sept10('other_guarantees','debit')==-sept10('other_assets','credit')==(v9(bp,'contract')*int(S9[bp]['retention_pct'])+50)//100,'rounded draft-rate check')
# Optional exact enumeration by complementary sums. No float arithmetic.
# Pair a map of signed partial sums with two streamed lists. Each bit is
# one original ledger row. Equal amounts on different lines stay distinct.
limits11={z['period']:z for z in table('offset_limits')}
def full10(target,core,other):
    def lists(vals,base):
        a=[(0,0)]
        for j,v in enumerate(vals,base):
            bit=1<<j
            a.extend([(t+v,mask|bit) for t,mask in a])
        return a
    other=sorted(other,key=abs)
    split=min(20,(len(other)+1)//2)
    first=other[:split]
    d={0:[0]}
    for j,x in enumerate(first):
        step=1<<j
        # Snapshot the list references before appending. Always replace,
        # never mutate a list read during the same iteration.
        for t,prev in list(d.items()):
            d[t+x]=d.get(t+x,[])+[mask|step for mask in prev]
    middle=(len(other)-split)//2+split
    f=lists(other[split:middle],split)
    g=lists(other[middle:],middle)
    complete=(1<<len(core))-1
    matches=[];alt=[]
    for z,r in lists(core,0):
        for a,p in f:
            want=target-z-a
            for b,q in g:
                possible=d.get(want-b)
                if possible is None:continue
                for m in possible:
                    hit=((m|p|q)<<len(core))|r
                    matches.append(hit)
                    if r!=complete:alt.append(hit.bit_count())
    verify(len(set(matches))==len(matches),'duplicate subsets')
    # An exact proper subset exists iff some already accepted minimal set
    # is contained in the current one. The difference sums to zero.
    minimal=[];cost=[]
    for mask in sorted(matches,key=int.bit_count):
        if any((mask&x)==x for x in minimal):continue
        minimal.append(mask)
        terms=[v for i,v in enumerate(core+other) if mask>>i&1]
        verify(sum(terms)==target,'minimal sum')
        cost.append(sum(abs(x) for x in terms if (x<0)!=(target<0)))
    ref=limits11[month11]
    obs=[len(matches),len(matches)-len(minimal),len(minimal),cost.count(0),minimal[0].bit_count(),minimal[1].bit_count() if len(minimal)>1 else '',min(cost[1:]) if len(cost)>1 else '']
    verify([str(v)for v in obs]==[ref[k]for k in ('exact','reducible','minimal','single_direction','shortest','next_size','least_reverse_satang')],month11+' irreducible subsets')
    print(month11,'inclusion-minimal',len(minimal),'one direction',cost.count(0))
    return len(matches),len(alt),min(alt) if alt else None

truth10={'2019-02':(8650,0,None),'2021-12':(8,0,None),'2022-02':(8192,0,None),'2022-07':(2136,1556,10),'2022-08':(8497,4296,10),'2022-09':(1024,0,None)}
examples10={'2022-07':[133,140,141,142,146,154,158,163,164,170],'2022-08':[174,182,183,191,202,204,205,207,209,220]}
tests10=hits10=pairtests10=pairhits10=0
verify({m for k,m in ops10}==set(truth10),'six breaks')
for (k,m),group in sorted(ops10.items()):
    w,yes,j=group[w10]
    before=(datetime.date.fromisoformat(m+'-01')-datetime.timedelta(days=1)).isoformat()[:7]
    verify(yes and n9(k,m,'opening')-n9(k,before,'closing')==w,'boundary matched')
    other=[(a,ch,j)for g,(a,ch,j)in group.items()if g!=w10]
    core={j for a,ch,j in other if ch}
    verify(sum(a for a,ch,j in other if ch)==-w,'shortest match')
    if m in examples10:
        rows=set(examples10[m])
        verify(not core<=rows and len(rows)==10 and sum(a for a,ch,j in other if j in rows)==-w and rows<={j for a,ch,j in other},'different offset')
    for size in range(1,6):
        for items in combinations(other,size):
            tests10+=1;pairtests10+=int(size<=2)
            if sum(x[0] for x in items)!=-w:continue
            hits10+=1;pairhits10+=int(size<=2)
            verify(core<={x[2]for x in items},'short match drops a member')
    if '--all-subsets' in sys.argv:
        month11=m
        actual=full10(-w,[a for a,ch,j in other if ch],[a for a,ch,j in other if not ch])
        verify(actual==truth10[m],m+' alternative count')
        print(m,'all sets, alternatives, minimum alternative size',actual)
verify((tests10,hits10,pairtests10,pairhits10)==(3433851,215,3441,6),'search totals')
print('PASS short sets and two ten-account alternatives.')
if '--all-subsets' in sys.argv:print('PASS 28,507 exact sets. 5,852 omit at least one shortest-set member.')
else:print('For all sizes run again with --all-subsets (more time and memory).')
for z in U10:
    order=list(map(int,z['offer_order'].split()))
    n,p=int(z['filings']),int(z['priced'])
    verify(len(order)==n and sorted(order)==list(range(1-n+p,p+1)),'filing map')
    verify(sum(i==v for i,v in enumerate(order,1))==int(z['same_position']),'row order')
    if z['case_ref'].startswith('C'):
        verify(n==p and z['selected_in_offers']=='yes' and z['selected_same_position']=='no','comparison role')
    else:
        ref,=[x for x in R9.values() if x['label'].replace(' ','_')==z['case_ref']]
        verify(int(ref['offer_rows'])==p==n-1 and z['selected_in_offers']=='no' and z['selected_same_position']=='unknown','blank retained')
C10=[z for z in U10 if z['case_ref'].startswith('C')]
verify(len(C10)==5 and sum(int(z['filings'])for z in C10)==21 and sum(int(z['same_position'])for z in C10)==2,'position controls')
print('PASS supplied permutations, two blank rows left unassigned. Source names are outside this extract.')

# Three distinct financial quantities: contract comparison, progress components, ledger movements.
P11=keyed('progress')
verify(P11.keys()==R9.keys(),'same six projects')
for k,z in P11.items():
    parse=datetime.date.fromisoformat
    s,e,t=map(parse,(z['start'],z['end'],z['delivered']))
    verify((e-s).days+1==int(z['term_days']) and max(0,(t-e).days)==int(z['late_days']or 0),'date interval')
    verify(z['signed']==R9[k]['contract_date'] and int(z['contract_satang'])==v9(k,'contract'),'agreement anchor')
    verify((z['end']!=z['dga_end'])==(k==pk),'one end-date mismatch')
    shown,rest,total=[int(z[a+'_satang']or 0)for a in ('shown','other','contract')]
    verify(shown+rest==total,'chart arithmetic')
    if z['chart']=='no_recorded_disbursement':
        verify(not z['shown_satang'] and not z['progress_pct'] and k=='66037298094','text label retained')
    else:
        from decimal import Decimal
        verify(abs(Decimal(shown)*100/total-Decimal(z['progress_pct']))<Decimal('.005'),'bar rounding')
    verify(v9(k,'dga')-shown==(v9(k,'dga')-total)+rest,'difference partition')
def rest11(k):return int(P11[k]['other_satang'])
def value11(k):return int(P11[k]['shown_satang'])
def rate11(k):return (v9(k,'contract')+500)//1000
verify(rate11(by)*33==rest11(by)==32324820 and (v9(by,'contract')*33+500)//1000==32324830,'Bua Yai, round each day')
verify(rate11(bp)*137==186195193 and rest11(bp)==135908859,'Ban Phue nonmatch')
verify(rest11(bp)==sept10('other_guarantees','debit'),'office debit')
verify(rate11('62087576777')*28==rest11('62087576777') and int(P11['62087576777']['late_days'])==29,'one-day discrepancy in comparison')
records11=table('office_trace')
ledger11={(x['unit'],x['period'],x['ledger_item']):x for x in records11}
verify(len(records11)==len(ledger11)==72,'office trace scope')
for key11,z in ledger11.items():
    name=key11[-1]
    vals=[z[x+'_satang']for x in ('opening','debit','credit','closing')]
    verify(z['source'].startswith('https://www.excise.go.th/') and z['file_sha256']==L9[key11[:2]]['file_sha256'],'office source')
    if z['observed']=='false':
        verify(not any(vals)and key11==('Udon','2021-10','other_fines'),'absent means blank')
        continue
    a,d,c,b=map(int,vals)
    sign=1 if name in ('construction','other_asset')else -1
    verify(sign*a+d-c==sign*b,'trial balance')
def entry11(u,m,n,f):return int(ledger11[u,m,n][f+'_satang'])
verify(entry11('Khorat','2019-11','other_fines','credit')==rest11(by),'balance sheet cross-check')
verify(sum(int(v['credit_satang'])for (u,m,n),v in ledger11.items()if u=='Khorat' and n=='other_fines')==186764820,'annual check')
verify(entry11('Udon','2022-09','other_fines','credit')==292500000!=rest11(bp),'different ledger item')
transfer11=[z for z in records11 if z['ledger_item']=='capital_transfer']
base11=entry11('Udon','2021-10','construction','opening')-entry11('Udon','2021-10','other_asset','opening')
gross11=sum(int(z['credit_satang']) for z in transfer11)
verify(len(transfer11)==12 and gross11==1131784624 and base11+gross11==v9(bp,'contract'),'gross transfers identity')
verify(base11+gross11-rest11(bp)==value11(bp),'displayed component')
verify(gross11-entry11('Udon','2022-09','capital_transfer','closing')==303746466,'closing substitution misses')
docs11=table('attachment_checks')
doc11={x['item']:x for x in docs11}
verify(len(docs11)==len(doc11)==10 and len(set(x['sha256']for x in docs11))==9,'attachment counts')
verify(doc11['draft_tor']['sha256']==doc11['car_tor']['sha256']!=doc11['egp_scope']['sha256'],'shared document')
verify([x['subject']for x in docs11[:7]]==['toner']*3+['vehicles']+['toner']*3,'review labels')
verify(sum(int(x['minimal']) for x in limits11.values())==1065 and sum(int(x['single_direction'])for x in limits11.values())==6,'minimal table')
print('PASS 6 progress charts, 72 office rows, 10 attachment observations. Public snapshots do not authenticate legal or payment history.')


# Stage reconciliation, qualification order and counterfactual price tests.
from fractions import Fraction
from math import lcm
from itertools import combinations
from decimal import Decimal, ROUND_HALF_UP
A12=keyed('stage_check')
O12=keyed('row_order')
verify(A12.keys()==O12.keys()==R9.keys(),'six anchors')
read12=lambda t:list(map(int,t.split()))
for k,z in A12.items():
    dates=[datetime.date.fromisoformat(z[x])for x in ('approval','award_date')]
    verify((dates[1]-dates[0]).days+1==int(z['days_inclusive']),'duration')
    B,V,W=[int(z[x+'_satang'])for x in ('budget','card','printed')]
    verify((V,W,int(z['dga_satang']))==tuple(v9(k,f)for f in ('award','contract','dga')),'monetary stage control')
    verify(V-int(z['award_to_dga_satang'])==W+int(z['price_difference_satang'])==v9(k,'dga'),'gaps')
    verify((100*Decimal(B-V)/B).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP)==Decimal(z['display_pct']),'card percentage')
    x=O12[k]
    h,q,e=map(read12,(x['printed_slots'],x['qualified_slots'],x['evaluation_slots']))
    b0=int(x['filing_blank_slot']or 0)
    verify(int(x['filings'])==int(r[k]['listed']) and len(q)==int(r[k]['passed']),'filing coverage')
    verify(len(h)==len(e)==int(x['visible'])==int(R9[k]['offer_rows']),'price coverage')
    verify(sorted(h)==sorted(e)==[i for i in range(1,int(x['filings'])+1)if i!=b0],'same labelled rows')
    verify(q.count(0)==int(bool(b0)) and [i for i in h if i in q]==[v for v in q if v],'filtered order')
    verify(x['confirmed_receipt_links']=='0','unsupported receipt key')
    if b0:
        verify(not z['result_winner_satang'] and not x['selected_visible_slot'] and int(R9[k]['minimum_visible_satang'])>V,'unnamed retained')
    else:verify(int(z['result_winner_satang'])==V and e[-1]==int(x['selected_visible_slot']) and e[-1]in q,'visible winners')
verify(sum(int(x['visible']) for x in O12.values())==19 and sum(sum(bool(i) for i in read12(x['qualified_slots']))for x in O12.values())==18,'visible row totals')
verify(sum(int(z['price_difference_satang'])for z in A12.values()if z['role']=='target')==66054055,'focus only')
print('PASS six award-stage checks and 19 visible evaluations. No assignment of a date-only filing.')
K12=table('k_months');F12=table('k_rules');Z12=table('k_ranges')
indices12={x['month']:x for x in K12};rules12={x['section']:x for x in F12}
verify(len(K12)==len(indices12)==38 and len(F12)==len(rules12)==35 and len(Z12)==140,'indices and formulas')
def factors12(m,b,f):
    weights=[re.fullmatch(r'([A-Z]+)(\d+)',s).groups()for s in f['variable_weights'].split()]
    verify(sum(int(w) for x,w in weights)+int(f['constant'])==100,'weights')
    total=int(f['constant'])*10
    for x,w in weights:
        ratio=int(Fraction(indices12[m][x])*1000/Fraction(indices12[b][x]))
        total+=ratio*int(w)//100
    return total
cells12=set();hits12=Counter()
for t in Z12:
    k,b,f=t['id'],t['base'],t['formula'];p0=P11[k]
    verify(k in (by,bp) and b in (r[k]['submission_date'][:7],p0['signed'][:7]),'index base month')
    verify(t['base_is_submission']==str(int(b==r[k]['submission_date'][:7])),'base role')
    months=[m for m in indices12 if p0['start'][:7]<=m<=p0['delivered'][:7]]
    group={m:factors12(m,b,rules12[f])for m in months}
    values=list(group.values())
    measures=[len(values),min(values),max(values),group[p0['end'][:7]],group[p0['delivered'][:7]],sum(v<960 for v in values),sum(v>1040 for v in values)]
    verify(measures==[int(t[x])for x in ('months','minimum','maximum','due','delivery','below960','above1040')],'component truncation and thresholds')
    narrow=f in ('1','2.1','3.4','3.5')
    verify((t['scope']=='four_types')==narrow,'work codes')
    if narrow or k==bp:verify(min(values)>=960,'downward screen')
    cells12.add((k,b,f));hits12['all']+=len(values)
    if int(t['base_is_submission']):
        hits12['main']+=len(values);hits12['selected']+=narrow*len(values)
        hits12['low']+=measures[5]
verify(len(cells12)==140 and hits12==dict(all=2170,main=1085,selected=124,low=45),'screen size')
print('PASS 2,170 K calculations, 124 primary comparisons in four illustrative work classes.')
L12=table('estimate_lines');Y12=table('quantity_tests')
verify(len(L12)==44 and len(Y12)==18,'estimate and result sizes')
def quantity12(k,mode,step):
    lines=[t for t in L12 if t['id']==k]
    verify(len(lines)==len({t['component'] for t in lines})==22,'estimate rows')
    gross=sum(Fraction(t['quantity'])*int(t['rate_satang'])*Fraction(t['factor']) for t in lines)
    multiplier=Fraction(v9(k,'award'),1)/gross if mode=='award_proportion' else 1
    goal=v9(k,'dga')-v9(k,'contract')
    terms=[]
    for line in lines:
        if line['grid']=='fixed':continue
        scale=1 if line['grid']=='integer' else int(1/Fraction(step))
        cnt=int(Fraction(line['quantity'])*scale)
        price=Fraction(int(line['rate_satang']),scale)
        if mode!='unfactored':price*=Fraction(line['factor'])
        terms.append((cnt,price*multiplier,int(line['component']),scale))
    total=matches=modes=0;first=None
    for p,q in combinations(terms,2):
        (n,a,i,u),(m,b,j,v)=sorted([p,q])
        # Half-up sum rounded to satang only once. For each left quantity,
        # count all right quantities strictly below the upper boundary.
        den=lcm(a.denominator,b.denominator)
        A=2*int(a*den);B=2*int(b*den)
        lower=(2*goal-1)*den;upper=(2*goal+1)*den
        count=0;total+=n*m
        for r0 in range(1,min(n,(upper-1-B)//A)+1):
            left=max(1,(lower-r0*A+B-1)//B);right=min(m,(upper-1-r0*A)//B)
            if right>=left:
                count+=right-left+1
                if first is None:first={i:Fraction(r0,u),j:Fraction(left,v)}
        matches+=count;modes+=int(count>0)
    if k==by and mode=='factored' and Fraction(step)==1:
        verify(first=={9:24,11:123} and matches==1,'whole-unit illustration')
    return [total,matches,modes]
verify(len({(z['id'],z['model'],z['step']) for z in Y12})==18,'distinct quantity scenarios')
for z in Y12:
    expected=[int(z[x]) for x in ('candidate_pairs','matches','distinct_row_pairs')]
    if '--quantities' in sys.argv or z['step']=='1.0':
        verify(quantity12(z['id'],z['model'],z['step'])==expected,'bounded quantities')
print('PASS 18 quantity scenarios' if '--quantities' in sys.argv else 'PASS six whole-unit tests. Use --quantities for all 18.')
print('No fitted quantity, selected formula or administrative date proves a signed change.')


# Dates indicate office accounting periods. Project linkage is a hypothesis.
from itertools import accumulate,product
from functools import lru_cache
C13=keyed('collector_checks')
verify(len(C13)==5 and sum(int(x['recipients']) for x in C13.values())==137,'collection scope')
for k,z in C13.items():
    n=int(z['remaining'])
    verify(int(z['recipients'])-int(z['name_and_date'])==n and int(z['filings'])==int(r[k]['listed']),'residuals')
    if z['that_day']:verify(int(z['that_day'])-int(z['matched_that_day'])==int(z['remaining_same_day']),'day ambiguity')
    if z['role']=='missing':
        verify(z['selected_in_collectors']=='1' and z['selected_key_in_offers']==z['selected_in_filers']=='0' and O12[k]['filing_blank_slot']=='1','absent link')
verify([C13[k]['remaining_same_day']for k in ('62087576777','66037298094')]==['3','5'],'distinct examples')
verify(C13['65087251464']['selected_in_collectors']=='0' and C13['65087251464']['selected_in_filers']=='1','group comparison')
print('PASS 137 document recipients across five records. No missing name inferred.')
def balance13(z,field):
    return int(z[field+'_satang'])*{'debit':1,'credit':-1,'zero':0}[z[field+'_side']]
inputs13=table('stage_inputs')
X13={(t['id'],t['period'],t['item']):t for t in inputs13}
verify(len(inputs13)==len(X13)==55,'distinct period rows')
for z in inputs13:
    verify(balance13(z,'opening')+int(z['debit_satang'])-int(z['credit_satang'])==balance13(z,'closing') and z['source'].startswith('https://www.excise.go.th/'),'period roll forward')
blocks13=table('stage_blocks');order13=keyed('stage_order')
def observe13(k,z):
    m=z['period']
    def get(f,n):return int(X13[k,m,n][f+'_satang'])
    if z['basis']=='structures_clear_D':return get('debit','structures_clearing')
    if z['basis']=='wip_D':return get('debit','construction')
    if z['basis']=='opening_wip_less_other_asset_less_Aug_D':
        return get('opening','construction')-get('opening','other_assets')-int(X13[k,'2021-08','construction']['debit_satang'])
    if z['basis']=='investment_C_abs_less_guarantees_D':return get('credit','investment')-get('debit','other_guarantees')
    verify(z['basis']=='investment_C_abs','credit magnitude')
    return get('credit','investment')
def stage_assign13(weights,goals):
    # Distinct stage numbers, unordered within each group. No permutation
    # multiplier for stages in the same group.
    n=len(weights);full=(1<<n)-1
    sums=[0]
    for w in weights:sums+=[t+w for t in sums]
    @lru_cache(None)
    def f(i,mask):
        if i==len(goals):return int(mask==0)
        total=0;sub=mask
        while sub:
            if sums[sub]==goals[i] and bool(sub&(1<<(n-1)))==(i==len(goals)-1):
                total+=f(i+1,mask^sub)
            sub=(sub-1)&mask
        return total
    return f(0,full)
for k,ref in order13.items():
    weights=read12(ref['weights_pct'].replace('%',''))
    verify(ref['draft_digest']==S9[k]['source_sha256'] and weights==read12(S9[k]['weights'].replace('%','')),'draft')
    timeline=[x for x in blocks13 if x['id']==k]
    obs=[observe13(k,x)for x in timeline]
    verify(obs==[int(x['observed_satang'])for x in timeline],'office rows')
    gap=int(A12[k]['price_difference_satang']);earlier=int(A12[k]['award_to_dga_satang'])
    pct=v9(k,'award')//100
    def test13(mode):
        n=len(obs);hits=[]
        for i,j in product(range(n),range(n) if gap else [-1]):
            adj=[(earlier if t==i else 0)+(gap if t==j else 0)for t in range(n)]
            def net(g):return [(9*g+5)//10,g-(g+5)//10,g-g//10,9*g//10,g][mode]
            choices=[[a for a in range(1,101)if net(a*pct-h)==v]for v,h in zip(obs,adj)]
            for ans in product(*choices):
                if sum(ans)==100:hits.append((i+1,j+1,list(ans),adj))
        return hits
    options=test13(0 if k==bp else 4)
    verify(len(options)==1 and ref['placements_fitting']=='1' and int(ref['placement_tests'])==len(obs)**(2 if gap else 1),'whole placement')
    i,j,portions,rest=options[0]
    verify(i==int(ref['award_difference_block'])and j==int(ref['portal_difference_block']or 0) and portions==read12(ref['blocks_pct'].replace('%','')),'chosen amounts')
    if k==bp:verify(not any(test13(m) for m in (1,2,3,4)),'other rounding conventions')
    verify([w*pct-h for w,h in zip(portions,rest)]==[int(x['implied_gross_satang'])for x in timeline],'gross amounts')
    verify(sum(int(x['implied_gross_satang'])for x in timeline)==v9(k,'contract'),'posted total')
    xset=set(accumulate(weights));yset=set(accumulate(portions))
    verify(sorted(yset-xset)==read12(ref['missing_boundaries_pct'].replace('%','')) and sorted(xset&yset)==list(accumulate(read12(ref['finest_pooled_pct'].replace('%','')))),'common boundaries')
    verify(stage_assign13(weights,portions)==int(ref['last_stage_in_last_block_count']),'assignment count')
print('PASS 55 office rows, 23 observations, placement and schedule checks. No contract-specific journal inferred.')
D13=table('direction_checks');N13=table('nearby');W13=table('whole_fits')
verify((len(D13),len(N13),len(W13))==(18,36,5),'sensitivity scope')
def check13(z):
    k=z['id'];model=z['model'];step=Fraction(z['step']);target=int(A12[k]['price_difference_satang'])
    lines=[v for v in L12 if v['id']==k]
    gross=sum(Fraction(v['quantity'])*int(v['rate_satang'])*Fraction(v['factor']) for v in lines)
    mul=Fraction(v9(k,'award'),1)/gross if model=='award_proportion' else 1
    terms=[]
    for v in lines:
        if v['grid']=='fixed':continue
        u=1 if v['grid']=='integer' else step
        a=mul*int(v['rate_satang'])*u*(1 if model=='unfactored' else Fraction(v['factor']))
        terms.append((int(Fraction(v['quantity'])/u),a,int(v['component'])))
    radius=100000 if step==1 else 100
    dist=Counter();mixed=orders=total=0;cases=set()
    for m1,m2 in combinations(terms,2):
        (n,a,i),(m,b,j)=sorted([m1,m2]);total+=n*m
        den=lcm(a.denominator,b.denominator)
        A=int(den*a);B=int(den*b)
        # Fix one quantity. Bound the second for each of three sign patterns.
        for direction in (0,1,2):
            size=radius if direction==0 else 0
            multiplier=1 if direction!=2 else -1
            lower=(2*(target-size)-1)*den;upper=(2*(target+size)+1)*den
            hits=0
            for x in range(1,n+1):
                px=2*x*A*multiplier
                if direction==1:
                    lo=max(1,(px-upper)//(2*B)+1);hi=min(m,(px-lower)//(2*B))
                else:
                    lo=max(1,(lower-px-1)//(2*B)+1);hi=min(m,(upper-px-1)//(2*B))
                if hi<lo:continue
                if direction:
                    hits+=hi-lo+1
                    if step==1:
                        for y in range(lo,hi+1):cases.add((i,x,j,y)if direction==1 else (j,y,i,x))
                else:
                    for y in range(lo,hi+1):
                        val=(px+2*y*B+den)//(2*den)-target
                        dist[val]+=1
                        if val==0 and step==1:cases.add((i,x,j,y))
            if direction:mixed+=hits;orders+=int(hits>0)
    verify([dist[0],mixed,orders,mixed+dist[0],total*3]==[int(z[k])for k in ('reductions','mixed','mixed_line_orders','all_directions','all_candidates')],'signed quantities')
    if step==1 and model=='factored'and k==by:
        verify(cases=={tuple(int(t[q]) for q in ('reduce_line','reduce_qty','second_line','second_qty'))for t in W13},'whole-unit fits')
    for t in N13:
        if (t['id'],t['step'],t['model'])!=(k,z['step'],model):continue
        w,u=int(t['radius_satang']),int(t['interval_satang'])
        vals=[dist[a]for a in range(-w,w+1,u)if a]
        verify([len(vals),vals.count(0),vals.count(1),sum(x>1 for x in vals),max(vals),dist[-u],dist[u],dist[0]]==[int(t[j])for j in ('other_targets','no_fit','one_fit','several_fits','max_fits','lower_adjacent','upper_adjacent','observed_fits')],'alternative amounts')
for z in D13:
    if z['step']=='1.0' or '--controls' in sys.argv:check13(z)
print('PASS all 18 direction and 36 neighborhood panels' if '--controls' in sys.argv else 'PASS whole-unit direction and nearby amount tests. Add --controls for finer grids.')

