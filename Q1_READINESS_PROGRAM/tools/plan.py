"""Compile the audited task tables or verify the delivered snapshot. Python 3.10+."""
from pathlib import Path
import re, csv, io, json, hashlib, sys
sys.dont_write_bytecode=True
from library import assemble
from focused import expand, render
from collections import Counter

base = Path(__file__).resolve().parents[1]
def read(f):
    return (base/f).read_text(encoding='utf-8')
def rows(f, prefix):
    return [list(map(str.strip,line.strip('|').split('|'))) for line in read(f).splitlines()
            if re.match(r'^\| '+prefix+r'\d\d \|',line)]
def emit(f, value):
    if '--build' in sys.argv:
        (base/f).parent.mkdir(parents=True,exist_ok=True)
        (base/f).write_text(value,encoding='utf-8',newline='\n')
    elif read(f)!=value:
        raise ValueError(f+' is stale. Review sources and rebuild.')

# Ticket, phase, priority, responsible role, direct predecessors.
schedule = """
T01 0 P0 Release
T02 0 P0 Tooling T01
T14 0 P0 Analytics T01
T19 0 P0 Analytics T01
T20 0 P0 GIS T01
T24 0 P0 Evidence T01
T26 0 P0 Statistics T01
T27 0 P0 Statistics T01
T08 0 P1 Tooling T01
T34 0 P0 Platform T01
R01 0 P0 Research T01
T15 1 P0 Analytics T14
T16 1 P0 GIS T14 T20
T17 1 P0 Evidence T14 T24
T25 1 P0 Evidence T24
T30 1 P1 GIS T02
T31 1 P1 GIS T02
T32 1 P1 IDE T01
T33 1 P1 Platform T01
T09 1 P1 Compute T08
T10 1 P1 Compute T08
T22 1 P1 Methods T20
T21 1 P0 GIS T20
T13 1 P1 Governance T01
T04 1 P0 UI T02
T06 1 P0 Tooling T02
T03 2 P0 UI T31 T16
T05 2 P0 Platform T30
T18 2 P0 Evidence T17 T19 T25
T23 2 P1 Methods T22
T28 2 P0 Statistics T17 T26 T27
T35 2 P1 Platform T25 T32
T37 2 P1 GIS T17 T25 T31
T43 2 P1 AI T09 T14 T34
T44 2 P1 Platform T30 T33
T46 2 P2 Tooling T22 T04
R02 2 P0 Governance R01 T20 T13
T07 3 P0 Release T03 T04 T05 T06 T46
T29 3 P1 Statistics T28 T21
T36 3 P1 UI T18 T35
T38 3 P1 Compute T09 T10 T21
T40 3 P2 UI T03 T04 T37
W01 3 P1 Analytics T15 T17 T19 T21
W02 3 P1 GIS T16 T17 T19 T21
W03 3 P1 Methods T14 T17 T19 T21
W04 3 P1 Methods T17 T19 T23
W07 3 P1 GIS T17 T19 T21
W09 3 P1 Statistics T17 T19 T23
W10 3 P1 AI T17 T21 T43
W11 3 P1 GIS T17 T21 T37
W12 3 P1 GIS T17 T21 T37
W16 3 P2 Methods T17 T19
W17 3 P0 Evidence T18 T37
R03 3 P0 Research R02 T26 T27 T28
T11 4 P0 Release T07 T09 T10
T41 4 P0 QA W01 W02 W17 T28 T37
T42 4 P1 UX T32 T40 W17
T39 4 P2 UI T38 T40
W05 4 P1 Methods W04 W16
W08 4 P1 Statistics T29 T37
W13 4 P1 GIS W11 W12
W14 4 P1 GIS W02
W15 4 P1 Methods W07
W06 5 P1 Methods W14 T19 T17
T12 5 P1 Governance T11 T13 T42 T44
R04 5 P0 Research R03 T17 T19 T23 T29 T41
T45 6 P0 Release T11 T12 T18 T34 T36 T39 T41 T42 T43 T44 W03 W05 W06 W08 W09 W10 W13 W15 R04
R05 6 P0 Research R04 T18 W17 T45
"""
findings={r[0]:r for r in rows('03_FINDINGS.md','F')}
items={}
for i,scope,test in rows('06_BACKLOG.md','T'):
    items[i]=(scope,test,'06_BACKLOG.md')
for i,key,path,scope,test in rows('04_WORKFLOWS.md','W'):
    items[i]=(key+' / '+scope,test,'04_WORKFLOWS.md')
for i,scope,deps,test in rows('05_RESEARCH_PROTOCOL.md','R'):
    items[i]=(scope,test,'05_RESEARCH_PROTOCOL.md')
assert len(items)==68 and len(findings)==29
phase={}
records=[]
traces={}
for fid,(_,severity,obs,work) in findings.items():
    links=work.split()
    assert links and set(links)<=items.keys(),fid
    for key in links:
        traces.setdefault(key,[]).append(fid)
for key in items:
    if key.startswith('W'):
        traces.setdefault(key,[]).append('F26')
        traces[key].append('F29')
for line in schedule.strip().splitlines():
    key,wave,priority,owner,*deps=line.split()
    assert key not in phase and key in traces, key
    assert all(d in phase and phase[d]<=wave for d in deps),key
    phase[key]=wave
    scope,test,src=items[key]
    records.append(dict(id=key,wave=wave,priority=priority,owner=owner,status='PLANNED',
        requires=' '.join(deps),findings=' '.join(dict.fromkeys(traces[key])),action=scope,
        acceptance=test,source=src))
assert set(phase)==set(items)
for key,_,deps,_ in rows('05_RESEARCH_PROTOCOL.md','R'):
    assert set(deps.split())<=set(next(r['requires'] for r in records if r['id']==key).split())
diag=list(csv.DictReader(io.StringIO(read('evidence/compiler.csv'))))
assert len(diag)==366 and len({r['path'] for r in diag})==115
assert Counter(r['work_item'] for r in diag)==dict(T03=85,T04=145,T05=86,T06=50)
assert len(list(csv.DictReader(io.StringIO(read('evidence/surface.csv')))))==1577
assert len(json.loads(read('evidence/probes.json'))['catalog'])==49
assert read('evidence/browser.txt').count('  ok ')==31
records=assemble(base,read,rows,records,findings,diag)
records=expand(base,read,records,diag)
print('Wave sizes',sorted(Counter(r['wave'] for r in records).items()),'Priorities',Counter(r['priority'] for r in records))
render(base,read,emit,records,findings)
def digest(p):
    if p.suffix=='.png': return hashlib.sha256(p.read_bytes()).hexdigest()
    return hashlib.sha256(p.read_bytes().replace(b'\r\n',b'\n')).hexdigest()
paths=sorted((p.relative_to(base).as_posix() for p in base.rglob('*') if p.is_file()
              and p.name!='SHA256SUMS' and '__pycache__' not in p.parts))
emit('SHA256SUMS',''.join(digest(base/p)+'  '+p+'\n' for p in paths))
print('Validated',len(findings),'findings,',len(records),'work orders,',len(diag),'diagnostics and',len(paths),'file hashes')
if '--source' in sys.argv:
    for r in csv.DictReader(io.StringIO(read('evidence/surface.csv'))):
        assert digest(base.parent/r['path'])==r['lf_sha256'],r['path']
    print('All inventoried source fingerprints match the baseline.')
