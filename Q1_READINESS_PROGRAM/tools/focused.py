"""Derive focused assignments, the outcome gates and the offline browser."""
from collections import defaultdict, Counter
from pathlib import Path
from library import resolve, ROOT
import csv, io, json, re, sys, hashlib, html

def family(code):
    for name,codes,advice in [
        ('optional fields','2375 2379 2412','Compare absent, explicit undefined and a supplied value. Preserve the declared omission semantics through serialization.'),
        ('nullable state','18047 18048 18049 2722','Narrow at the use site. Exercise the lifecycle before initialization and after disposal.'),
        ('variant access','2339 2551 2367 2677 2678','Check the discriminant against the actual producer. Exercise both the supported and unexpected variant.'),
        ('symbol resolution','2304 2305 2552 2702 7016','Trace the real export or declaration. Check the runtime import and the selected build path.'),
        ('spread precedence','2783','Choose the authoritative source for each repeated property. Test conflicting and missing overrides.'),
        ('inference','7006 7022 7053 18046','Type the producing boundary or narrow unknown input. Test an invalid key or payload.'),
        ('unused binding','6133','Check for a lost connection before removing an unused binding. Preserve initialization side effects.'),
        ('contract mismatch','2322 2345 2352 2353 2430 2740 2741 2769 1360 4104','Trace the mismatched value to its owner. Preserve required fields and readonly guarantees. Exercise a valid caller and reject an invalid shape.')]:
        if code[2:] in codes.split(): return name,advice
    return code,'Preserve executable behavior with the configured TypeScript emit rules. Verify a runtime consumer.'

def expand(base,read,parents,diag):
    groups={x['id']:x for x in parents}
    def table(filename):
        return [line.split('|') for line in read(filename+'.psv').splitlines() if line]
    def inventory(name):
        return list(csv.DictReader(io.StringIO(read('evidence/'+name+'.csv'))))
    tasks={}
    members=defaultdict(list)
    def add(g,title,how,test,deps=None,anchors=None,kind='Build',id=None,image='',wave=None):
        parent=groups[g]
        key=id or f'{g}-{len(members[g])+1:02}'
        if deps is None: deps=members[g][-1:] or parent['requires'].split()
        data=dict(parent,group=g,kind=kind,id=key,action=title,acceptance=test,approach=how,
                  anchors=anchors or parent['anchors'],requires=' '.join(dict.fromkeys(deps)),
                  wave=wave or parent['wave'],image=image)
        if kind=='Design':
            data['approach']=how.rstrip('.')+'.'
            data.update(owner='Interaction designer' if key!='D26' else 'GIS engineer')
            if key in ('D03','D09','D24','D26'): data['priority']='P0'
        if kind=='Review': data['owner']=parent['owner']+' reviewer'
        if kind=='Verify': data['owner']=parent['owner']
        data['proof']={'Design':'before after measurements keyboard','Review':'audit replay',
                       'Verify':'record challenge','Build':'change regression'}[kind]
        assert key not in tasks and title and test and how,(key,title)
        tasks[key]=data
        if kind!='Review': members[g].append(key)
        return key
    fixtures={row[0]:row[1] for line in read('10_MILESTONES.md').splitlines() if re.match(r'^\| [A-Z]\d \|',line)
              for row in [[x.strip() for x in line.strip('|').split('|')]]}
    for file in ['engineering','workflows','research']:
        for g,*steps in table('tools/'+file):
            assert g not in members and len(steps)>=2,g
            for step in steps:
                title,test=step.split(' > ',1)
                if g=='T35' and title.startswith('Close the storage'): continue
                how='Address only this part of the outcome “'+groups[g]['action'].rstrip('.')+'”.'
                kind='Verify' if g.startswith(('R','Q')) or g in ('T01','T42','T45') else 'Build'
                if g=='T01':
                    how=['Inventory the checkout read-only with git rev-parse HEAD, git status --short, git worktree list, node --version and npm --version. Record the package-lock.json SHA-256.',
                         'Run npx --no-install tsc --listFilesOnly first with the default configuration and then with -p tsconfig.app.json and -p tsconfig.node.json. Count files under src separately.',
                         'Run npx --no-install tsc -p tsconfig.app.json --noEmit --pretty false and the node project separately. Diff against '+ROOT+'/evidence/compiler.csv. A truthful baseline can contain compiler failures.'][len(members[g])]
                relevant={'G06':'V1','G09':'R1','W02':'N1','T26':'V2','A04':'I1 I2','Q02':'V1 N1 R1 I1'}.get(g,'')
                if g=='Q02': relevant=relevant.split()[len(members[g])]
                if g=='W01': how+=' Synthetic control after benefit and cost orientation uses two equal weights and two rows (1, 0.5) and (0, 0.5) for scores 0.75 and 0.25 before exclusion.'
                for ref in relevant.split(): how+='\nSynthetic fixture '+ref+' · '+fixtures[ref]+'. See 10_MILESTONES.md.'
                paths=None
                if g=='T35':
                    path=groups[g]['anchors'].split()[len(members[g])]
                    paths=path+' '+ROOT+'/evidence/surface.csv'
                    how+=' Trace all old keys in '+path+' and classify the lexical storage hits. Preserve schema migrations and test with disposable records.'
                add(g,title,how,test,kind=kind,anchors=paths)
    clusters=defaultdict(list)
    for d in diag:
        clusters[d['work_item'],d['path'],family(d['code'])].append(d)
    n=0
    last={}
    for (g,path,(label,advice)),rows in sorted(clusters.items()):
        for i in range(0,len(rows),5):
            block=rows[i:i+5]
            n+=len(block)
            detail='\n'.join(f"- {d['line']}:{d['column']} {d['code']} {d['primary_message']}" for d in block)
            deps=[last[path]] if path in last else groups[g]['requires'].split()
            last[path]=add(g,f"{Path(path).name} · {label} near line {block[0]['line']}",
                f'Reproduce these historical messages in {path}. Match the symbol if lines moved. {advice}\n{detail}',
                'Remove or account for each listed diagnostic in the real app project. Attach a per-symbol before/after diff, a focused behavioral check and the complete residual count. Reject new diagnostics, casts that hide the defect, suppressions and relaxed settings. If already fixed, supply the existing change and regression proof.',
                deps=deps,anchors=path+' tsconfig.app.json '+ROOT+'/evidence/compiler.csv')
    assert n==366
    entries=json.loads(read('evidence/indicator-contracts.json'))
    vectors=dict(table('tools/indicator-tests'))
    assert len(entries)==len(vectors)==49 and set(vectors)=={x['kind'] for x in entries}
    by_file=defaultdict(list)
    for row in entries: by_file[row['calculator']].append(row['kind'])
    for path,names in by_file.items():
        add('T22','Review validity in '+Path(path).name,
            'For '+', '.join(names)+', reconcile each exposed definition with its applicability, support, allowed scale, CRS, source requirements and limitations. Identify unexposed keys in this family.',
            'Record the evidence behind each envelope and test an ineligible input. Keep unverified capabilities restricted. A registry entry alone cannot confer eligibility.',
            deps=['T22-02'],anchors=path+' '+groups['T22']['anchors'])
    last={}
    for it in entries:
        k=it['kind']
        path=it['calculator']
        last[path]=add('T23','Validate '+k,
            'Reconcile the catalog, calculator, presentation and stored result for this key alone. The recorded formula is a hypothesis. Resolve discrepancies with independent reasoning before modifying code.\n'
            f"Catalog  {it['formula']}  [{it['unit']}]\nInputs in order  "+', '.join(it['inputs']),
            vectors[k]+' Save a hand-derived reference, tolerance and rationale, measured output and a failing boundary test. Compare applicable entry paths. If the method is unresolved, block unsupported use and retain the open scientific question.',
            deps=[last.get(path,'T23-02')],anchors=path+' '+groups['T23']['anchors'])
    files=[x for x in inventory('surface') if x['path'].startswith('src/') and x['role']!='test' and int(x['storage_hits'])]
    assert len(files)==46
    for row in files:
        path=row['path']
        if path in groups['T35']['anchors'].split(): continue
        add('T35','Check persistence in '+path.removeprefix('src/'),
            f"Classify the {row['storage_hits']} historical lexical storage match(es) in this file. Trace the key, namespace, schema and owner. Route confirmed direct access through project persistence. Preserve a justified adapter boundary or a false match with line evidence.",
            'Account for every hit. Exercise an existing profile and denied or full storage with disposable data. Preserve unrelated keys and redact sensitive values. A justified no-change outcome needs a source trace and an executable check.',
            deps=['T35-01'],anchors=path+' '+ROOT+'/evidence/surface.csv')
    shots={r['id'].split('-')[0]:'design/screens/'+r['id']+'.png' for r in json.loads(read('design/screens/observations.json'))}
    tips={k:v[-1] for k,v in members.items()}
    early={1:['T01'],2:['D01'],3:['D02'],4:['D03'],5:['D03'],9:['D01','T19'],24:['D02'],26:['D01','T20']}
    extra={10:['D09'],25:['D24'],27:['D26'],29:['D24'],41:['D40'],64:['D63'],76:['D03','D04','D05','D24','D26','D46']}
    previous={}
    for i,(g,shot,path,title,how,test) in enumerate(table('design/orders'),1):
        deps=early.get(i,[tips[g],'D02'])+extra.get(i,[])
        if path in previous and int(tasks[previous[path]]['wave'])<=int(groups[g]['wave']): deps.append(previous[path])
        previous[path]=add(g,title,how,test,deps,resolve(path)+(' '+resolve('M/MapStatusBar.tsx') if i==26 else '')+' '+ROOT+'/design/README.md','Design',f'D{i:02}',shots[shot],'0' if i in early else None)
    assert len(previous)>55 and i==76
    assert set(groups)==set(members)
    for g,p in groups.items():
        add(g,'Review · '+p['action'],p['approach'].split('\n\nUse evidence/compiler')[0],p['acceptance'],
            deps=members[g],kind='Review',id=g)
    ordered=[]
    ancestors={}
    pending=sorted(tasks.values(),key=lambda x:(x['wave'],x['group']!='T01',x['kind']!='Design',x['priority']))
    while pending:
        r=next((x for x in pending if x['wave']==pending[0]['wave'] and set(x['requires'].split())<=ancestors.keys()),None)
        if not r: raise ValueError([(x['id'],set(x['requires'].split())-ancestors.keys()) for x in pending if x['wave']==pending[0]['wave']][:12])
        pending.remove(r)
        deps=r['requires'].split()
        ancestors[r['id']]=set(deps).union(*(ancestors[d] for d in deps))
        r['sequence']=f'{len(ordered)+1:03}'
        r['prompt']=f"prompts/{r['sequence']}_{r['id']}.md"
        if '--source' in sys.argv:
            for path in r['anchors'].split(): assert (base.parent/path).exists(),(r['id'],path)
        ordered.append(r)
    assert ancestors['Q06']==set(tasks)-{'Q06'}
    assert [x['id'] for x in ordered if not x['requires']]==['T01-01']
    print('Assignment types',Counter(x['kind'] for x in ordered))
    return ordered

def prompt(r):
    key,g,kind=r['id'],r['group'],r['kind']
    instructions={
        'Review':'Independently audit the submitted work. Read every member receipt and inspect the integrated result at the candidate revision. Reproduce the highest-risk positive and failure cases. Use the following brief as review criteria only. Return specific defects to their owners. Leave implementation files unchanged.',
        'Design':'Implement only the named interaction or visual change. Read the design brief. Recreate the actual state first. The linked baseline is a route reference only. Save matched PNGs, measured values and a keyboard trace. Try a stress viewport and both English and Turkish labels. Preserve data, focus, mode and navigation.',
        'Verify':'Perform this evaluation only. Keep application code unchanged. Record the exact procedure, raw observations and a falsification attempt. Distinguish an observed failure from an unavailable environment. Never invent participant, provider or reviewer evidence.',
        'Build':'Trace the actual consumer. Reproduce the defect or write the missing contract test first. Make the smallest change that proves this slice. If it already works, retain reproducible evidence and avoid unnecessary edits.'}[kind]
    checks=[]
    for path in r['anchors'].split():
        if '.test.ts' in path: checks.append('npx --no-install vitest run '+path)
        elif path.endswith('.spec.ts'): checks.append('npx --no-install playwright test '+path)
    if g in ('T08','T09','T10','T45') and key not in ('T45-02','T45-03'): checks.append('npm run test -- --coverage')
    if g=='T45' and key in ('T45','T45-01'): checks.append('npm run validate:rc')
    verify='Record the exact commands, exit codes and residual failures. Add a focused check when existing tests miss this case.'
    if kind in ('Design','Build'):
        verify+=' Run npm run typecheck after each edit, npx --no-install tsc -p tsconfig.app.json --noEmit, npx --no-install tsc -p tsconfig.node.json --noEmit and npm run lint:errors. For Urban Analytics edits run npm run test:analytics after each change. For centerpanel edits run npm run lint:no-tailwind-centerpanel.'
    if checks and (kind!='Verify' or key=='T45-01'):
        verify+='\nRelevant checks to inspect and run for the affected path\n'+'\n'.join(checks)
    proof=r['proof'].replace(' ', ', ')
    targets='\n'.join('- '+x for x in r['anchors'].split())
    if g in ('T42','Q03'): verify+=' Follow the human review procedure in 10_MILESTONES.md. Automated checks cannot substitute for human observation.'
    if kind=='Design' and key in ('D03','D07','D24','D26'):
        verify+=' Use the exact measurements JSON fields in section 4 of 11_AGENT_GUIDE.md.'
    if r['image']: targets+='\n- '+ROOT+'/'+r['image']
    return f"""Synapse IDE / {key} / {r['owner']} / {kind}
{r['action']}

Read AGENTS.md and {ROOT}/11_AGENT_GUIDE.md. Work only on {key}. Check current HEAD, worktree ownership and the exact predecessor receipts. Preserve unrelated edits. Stop on a missing prerequisite.
Requires  {r['requires'] or 'none'}
Outcome  {g} in {ROOT}/{r['source']} · Related audit context  {r['findings']} in {ROOT}/03_FINDINGS.md

Scope
{instructions}
{r['approach']}

Start here
{targets}

Acceptance
{r['acceptance'].rstrip('.')}. Show expected versus observed results and a counterexample that would expose regression. Separate the scoped verdict from candidate readiness.

Boundaries
Respect strict typing, typed bridges, Zustand persistence, worker ownership, CSS Modules and the existing theme. No Tailwind. Project before area or distance calculations. Keep unknown fitness null, preserve immutable evidence and the 200-artifact limit. Label demo and unavailable modes. Never weaken gates or invent results.

Verification
{verify}

Handoff
Use python {ROOT}/tools/next.py --template {key}. Keep receipt.json and hashed evidence for {proof} in Q1_EXECUTION/v3/{key}/. Report changed paths, limitations and rollback. Submit READY_FOR_REVIEW only with the required proof. Otherwise report BLOCKED and the precise gap. Never close your own receipt, commit, push, publish, deploy or begin the next assignment."""

def export_csv(emit,path,rows):
    stream=io.StringIO()
    writer=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    emit(path,stream.getvalue())

def render(base,read,emit,records,findings):
    names={r['id']:Path(r['prompt']).name for r in records}
    assert list(names.values())==sorted(names.values())
    index=['# Ordered agent prompts','',
        'Sort by filename ascending. The first three digits give the handoff order. Keep the task ID after the underscore for receipts. Give one prompt at a time and verify the prerequisites before proceeding.','',
        'Use [the operating guide](../11_AGENT_GUIDE.md) and verify direct dependencies. IDs without a suffix in the original seven workstreams now denote review gates. D IDs are individual design assignments.',
        '','[Offline browser](../index.html) · [Design atlas](../design/index.html) · [Outcome map](../outcomes.csv) · [All prompts](../ALL_PROMPTS.md)']
    book=['# Complete English assignments','','Copy exactly one block after checking eligibility in [the guide](11_AGENT_GUIDE.md). [Browse and filter](index.html) · [Design only](design/PROMPTS.md)']
    design=['# Design assignments','','[Design direction](README.md) · [Visual atlas](index.html) · [Agent guide](../11_AGENT_GUIDE.md). Sequence follows dependencies.']
    dataset=[]
    wave=None
    gates=[]
    for i,r in enumerate(records):
        key=r['id']
        text=prompt(r)
        assert text.count(chr(96)*3)==0 and 'None' not in r['requires']
        r['prompt_sha256']=hashlib.sha256(text.encode()).hexdigest()
        if r['wave']!=wave:
            wave=r['wave']
            index+=['',f'## Wave {wave}','','| Order | Prompt | Type | Owner | Priority | Requires | Outcome |','|---|---|---|---|---|---|---|']
        index.append(f"| {r['sequence']} | [{key}]({names[key]}) | {r['kind']} | {r['owner']} | {r['priority']} | {r['requires'] or 'Start'} | {r['action'].replace('|','/')} |")
        fenced=chr(96)*3+'text\n'+text+'\n'+chr(96)*3
        links='[All prompts](README.md) · [Agent guide](../11_AGENT_GUIDE.md)'
        if r['kind']=='Review':
            gates.append(dict(gate=key,wave=wave,source=r['source'],acceptance=r['acceptance'],members=r['requires']))
            links+='\n\nReview submissions from '+' · '.join(f'[{d}]({names[d]})' for d in r['requires'].split())
        else: links+=f" · [Outcome review]({names[r['group']]})"
        if r['image']: links+=f" · [Baseline image](../{r['image']})"
        nav=[]
        for label,j in [('Previous',i-1),('Next',i+1)]:
            if 0<=j<len(records):
                other=records[j]
                nav.append(f"[{label} · {other['sequence']} {other['id']}]({names[other['id']]})")
        links+='\n\n'+' · '.join(nav)
        emit(r['prompt'],f"# {r['sequence']} · {key} · {r['action']}\n\n{links}\n\n{fenced}\n")
        entry=['',f"## {r['sequence']} · {key} · {r['action']}",'',fenced]
        book.extend(entry)
        if r['image']: design.extend(entry)
        notes='\n'.join('- '+k+' · '+findings[k][2] for k in r['findings'].split())
        dataset.append(dict(r,text=text,notes=notes))
    assert len(gates)==104 and len({x['text'] for x in dataset})==len(records)
    assert len([x for x in records if x['image']])==76
    emit('prompts/README.md','\n'.join(index)+'\n')
    emit('ALL_PROMPTS.md','\n'.join(book)+'\n')
    emit('design/PROMPTS.md','\n'.join(design)+'\n')
    export_csv(emit,'queue.csv',records)
    export_csv(emit,'outcomes.csv',gates)
    page=read('tools/view.html.in').replace('@@COUNT@@',str(len(dataset))).replace('@@DATA@@',json.dumps(dataset,ensure_ascii=False).replace('<',r'\u003c'))
    emit('index.html',page)
    gallery=[]
    captions=table_captions(read)
    for m in json.loads(read('design/screens/observations.json')):
        name=m['id']
        image='design/screens/'+name+'.png'
        raw=(base/image).read_bytes()
        assert raw[:8]==b'\x89PNG\r\n\x1a\n' and int.from_bytes(raw[16:20],'big')==m['width'] and int.from_bytes(raw[20:24],'big')==m['height']
        refs=sorted((r for r in records if r['image']==image),key=lambda r:r['id'])
        title,description=captions[name]
        links=''.join(f"""<li><a href="../index.html#{r['id']}"><b>{r['id']}</b> {html.escape(r['action'])}</a></li>""" for r in refs)
        gallery.append(f"""<section id="{name}"><div><small>{name.split('-')[0]} / {m['width']} × {m['height']} CSS px</small>
<h2>{title}</h2><p>{description}</p><a href="../{image}"><img loading="lazy" src="../{image}" width="{m['width']}" height="{m['height']}" alt="{title} in the original build. {description}"></a>
<p>Open image at full size · {m['boxesUnder24']} of {m['buttons']} button boxes flagged for size review</p></div>
<div><h3>Related assignments</h3><ul>{links}</ul></div></section>""")
    emit('design/index.html',read('tools/atlas.html.in').replace('@@GALLERY@@','\n'.join(gallery)))
    assert {x.name for x in (base/'prompts').glob('*.md')}=={'README.md',*names.values()}
    for f in base.rglob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding='utf-8')):
            if not link.startswith('https://'): assert (f.parent/link.split('#')[0]).is_file(),(f,link)

def table_captions(read):
    result={}
    for line in read('design/README.md').splitlines():
        if not line.startswith('| [') or '(screens/' not in line: continue
        label,observation,_=line.strip('|').split('|')
        name=label.split('(screens/')[1].split('.png')[0]
        result[name]=(html.escape(label.split('· ')[1].split(']')[0]),html.escape(observation.strip()))
    return result
