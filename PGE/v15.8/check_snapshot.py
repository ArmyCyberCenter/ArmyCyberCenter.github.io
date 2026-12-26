"""Check the twelve public tables in this v15.8 folder. Python 3.10+, no network.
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
expected={
    "agreements": "998e7d268066d2699246d5cd4263eb1376bed2ee7e205cf246b6c0a742b89767",
    "annual": "5dfa32bc472348206004cb34642ff93a2742b084bc9295f2415c88a2af71aa54",
    "benchmark": "f79c79e0e399c8aa4804352cbdf2e3f6dece18baa510c89a94841a57258d8b99",
    "bids": "21d8cd094e63f9b603867f5386f541b5199b81a95e65d68b46bc3d8ce425f22e",
    "conflicts": "653f9754aa88b5dac343db0f75328bd492af10d0850cea3ab0d052cdfa428883",
    "context": "81903e866525dcdc12f6dc73327c92d8165d045d1a02bc259c45d5a1ef489a4b",
    "field_audit": "95e0570128fc804bde11c1e3f06b1bcf8d4f928d9b080b13b2f5fef08f6ef961",
    "followup": "0f4916477f5a6f3ab1e7593b2853e2ef94dd6f144ebbf087cdf64b39f6878231",
    "gaps": "10fdd3690c69e1863db229ae77a89b5f774598e2a441ecb32b8cee13b9abfa75",
    "recovery": "337a2a87e44049df9487030772e36a7098755fd83132efabcb3399a728c85555",
    "registers": "e6ecd2d7dc18ea57a37cfa1bc7fc04f0aa29eb13b04fdebd2f98e12adaf9098c",
    "verified": "523d4f6cf9e1a502b980a28834cae27f82fb650aa4bb131c9cd468584e05ae18"
}
def table(n):
    where=here/(n+'.csv')
    verify(sha(where.read_bytes().replace(b'\r\n',b'\n'))==expected[n],n+' content differs')
    with where.open(encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f);data=list(reader)
        verify(len(set(reader.fieldnames))==len(reader.fieldnames),n+' duplicate columns')
    for r in data:
        verify(None not in r and None not in r.values() and re.fullmatch(r'\d{11}',r['id']),n+' shape')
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
