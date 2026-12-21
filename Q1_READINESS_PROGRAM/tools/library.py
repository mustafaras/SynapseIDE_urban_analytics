"""Compile one portable English prompt per task. Build only through plan.py."""
from collections import Counter
import sys

ROOT='Q1_READINESS_PROGRAM'
ALIASES={'U':'src/features/urbanAnalytics','M':'src/centerpanel/components/map',
    'F':'src/centerpanel/Flows','Stats':'src/engine/spatial-stats',
    'Sim':'src/engine/simulation','S':'src/services/map','Q':ROOT}

def resolve(name):
    first,sep,rest=name.partition('/')
    return ALIASES.get(first,first)+sep+rest

def assemble(base, read, rows, records, findings, diagnostics):
    notes={}
    for file in ('briefs','methods'):
        for line in read('tools/'+file+'.psv').splitlines():
            key,paths,note=line.split('|')
            assert key not in notes
            notes[key]=(paths,note)
    assert set(notes)=={r['id'] for r in records}
    for key,flow,path,_,_ in rows('04_WORKFLOWS.md','W'):
        notes[key]=(notes[key][0],f'Audited route — {path}. Verify the current route before editing. '+notes[key][1])
    product={key:(goal,how,test) for key,goal,how,test in rows('09_PRODUCT_WORK_ORDERS.md','[UGAQ]')}
    assert len(product)==36
    for line in read('tools/product.psv').splitlines():
        key,schedule,refs,paths=line.split('|')
        wave,priority,role,*deps=schedule.split()
        goal,how,test=product.pop(key)
        notes[key]=(paths,how)
        records.append(dict(id=key,wave=wave,priority=priority,owner=role,status='PLANNED',
            requires=' '.join(deps),findings=refs,action=goal,acceptance=test,source='09_PRODUCT_WORK_ORDERS.md'))
    assert not product
    # The product extension strengthens earlier prerequisites without dropping any.
    extra={'W01':'G09','W02':'A01 G02','W03':'A03','W04':'A03','W07':'G09','W08':'G11',
           'W09':'A03','W15':'G09','T41':'A04','T42':'U06 U07','R04':'Q04',
           'T45':'Q05','T12':'Q01','W06':'G07','T22':'Q01','T28':'Q02'}
    for r in records:
        r['requires']=' '.join(dict.fromkeys((r['requires']+' '+extra.get(r['id'],'')).split()))
    ordered=[]
    done=set()
    pending=sorted(records,key=lambda r:r['wave'])
    while pending:
        r=next((x for x in pending if x['wave']==pending[0]['wave'] and set(x['requires'].split())<=done),None)
        if not r:
            raise ValueError('Dependency cycle or later-wave predecessor '+str([x['id'] for x in pending]))
        pending.remove(r)
        assert r['id'] not in done
        done.add(r['id'])
        ordered.append(r)
    assert len(ordered)==104
    ancestors={}
    for n,r in enumerate(ordered,1):
        key=r['id']
        deps=r['requires'].split()
        ancestors[key]=set(deps).union(*(ancestors[k] for k in deps))
        r['sequence']=str(n).zfill(3)
        r['prompt']=''  # Assigned after all dependencies are ordered.
        names,detail=notes[key]
        r['anchors']=' '.join(resolve(p) for p in names.split())
        r['approach']=detail
        assert all(f in findings for f in r['findings'].split())
        if '--source' in sys.argv:
            for path in r['anchors'].split():
                assert (base.parent/path).exists(),(key,path)
        if key in ['T03','T04','T05','T06']:
            files=Counter(x['path'] for x in diagnostics if x['work_item']==key)
            r['approach']+='\n\nUse evidence/compiler.csv filtered by work_item '+key+f'. The historical group has {sum(files.values())} diagnostics in {len(files)} files. Recount at current HEAD. Resolve one related producer-consumer family per patch, retest and continue within this ID. Attach before and after counts per file and every residual. Do not close the group on partial progress. Largest historical clusters include '+', '.join(f'{p} ({c})' for p,c in files.most_common(3))+'.'
    assert ancestors['Q06']==done-{'Q06'},sorted(done-ancestors['Q06']-{'Q06'})
    return ordered
