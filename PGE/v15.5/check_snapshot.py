"""Check the eight public tables in this v15.5 folder. Python 3.10+, no network.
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
    "benchmark": "78e18f92d0e338185d29ca7540a74b0fe25ea576d5890e423aad134449358041",
    "bids": "b0b8ea27bc2042f40d913a2673332abd4a8f86282fff1f1d1210012972c90bfe",
    "conflicts": "653f9754aa88b5dac343db0f75328bd492af10d0850cea3ab0d052cdfa428883",
    "context": "81903e866525dcdc12f6dc73327c92d8165d045d1a02bc259c45d5a1ef489a4b",
    "gaps": "080bf17de48614b37cb5d7b9aa39c59582c574e2cb6f1a898163dc70eada60ca",
    "recovery": "41044a85007d79d8815be9227da6256162fd447afc224d4da5dd8158e74249dc",
    "registers": "a7c5e8b8bb3ac3e67ff9a379138e989aad6d63557992a5d852c11487993c51ec",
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
        verify(0<int(u['passed'])<=int(u['listed']) and 2550<int(u['egp_fy'])<2580,k+' evaluations')
        datetime.date.fromisoformat(u['submission_date'])
        verify(u['source_url']=='https://process5.gprocurement.go.th/egp-agpc01-web/announcement' and re.fullmatch('[a-f0-9]{64}',u['sha256']),k+' provenance')
        verify(int(u['award_satang'])>0 and (u['basis']=='equal')==(u['dga_satang']==u['award_satang']),k+' unit check')
for k,z in l.items():
    if z['buyer']=='กรมสรรพสามิต' and z['method'] in ('EB','SEL'):
        verify(k in b and all(b[k][j]==z[j]for j in ('listed','source','pge','peer','winner','method')),k+' legacy view')
verify(sum(int(z['satang'])for z in l.values()if z['winner']=='PGE')==234042160000,'legacy award sum')
verify(371600177+3140688823==int(r['67109033360']['award_satang']) and r['67109033360']['basis']=='member','venture scope')
verify({k:int(r[k]['listed'])for k in c}=={'67089364949':2,'67099422829':3,'67099551533':2,'67099551787':3,'68099400450':2,'68099469706':3},'six receipt counts')
for src in ['ACT','DGA','XLSX','EGP','']:
    rows=[v for v in b.values() if v['source']==src]
    print(src or 'Unresolved',len(rows),'projects,',sum(t['pair']=='True'for t in rows),'observed overlaps')
print('New filing rows',sum(int(x['listed'])for x in r.values()),'passed',sum(int(x['passed'])for x in r.values()))
print('PASS',len(b)-len(g),'usable lists among',len(b),'projects and',len(g),'unknowns')

