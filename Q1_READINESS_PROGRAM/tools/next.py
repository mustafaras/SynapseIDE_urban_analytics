"""Read-only assignment selector for the version 3 program. Python 3.10+."""
from pathlib import Path
from datetime import datetime, timezone
import argparse,csv,hashlib,json,sys,re,math

root=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--receipts',type=Path,default=root.parent/'Q1_EXECUTION'/'v3')
mode=p.add_mutually_exclusive_group()
mode.add_argument('--show',help='Preview one assignment regardless of eligibility.')
mode.add_argument('--template',help='Print an empty, task-specific receipt for inspection.')
mode.add_argument('--ready',action='store_true',help='List all structurally eligible, unstarted tasks.')
mode.add_argument('--prompt',action='store_true',help='Print the first eligible prompt only.')
args=p.parse_args()
with (root/'queue.csv').open(encoding='utf8',newline='') as f:
    tasks={r['id']:r for r in csv.DictReader(f)}

def require(condition,message):
    if not condition: raise ValueError(message)

def digest(path):
    with path.open('rb') as f:
        sha=hashlib.sha256()
        for part in iter(lambda:f.read(1048576),b''): sha.update(part)
    return sha.hexdigest()

def display(key):
    text=(root/tasks[key]['prompt']).read_text(encoding='utf8').split(chr(96)*3+'text\n',1)[1].split('\n'+chr(96)*3,1)[0]
    if hashlib.sha256(text.encode()).hexdigest()!=tasks[key]['prompt_sha256']: p.error('Prompt digest mismatch')
    print(text)

def template(key):
    t=tasks[key]
    checks=[dict(case=name,required=True,command='',expected='',observed='',result='NOT_RUN',exit_code=None) for name in ('positive','negative')]
    artifacts=[dict(role=name,path='',sha256='') for name in t['proof'].split()]
    deps=t['requires'].split()
    return dict(ticket=key,state='IN_PROGRESS',prompt_sha256=t['prompt_sha256'],dependencies=deps,
                dependency_sha256={d:digest(args.receipts/d/'receipt.json') if (args.receipts/d/'receipt.json').is_file() else '' for d in deps},
                source_revision='',agent='',reviewer='',reviewed_at_utc='',scope_result='',changed_paths=[],
                checks=checks,artifacts=artifacts,limitations=[],rollback='')

if args.show or args.template:
    key=args.show or args.template
    if key not in tasks: p.error('Unknown work order')
    if args.show: display(key)
    else: print(json.dumps(template(key),indent=2))
    sys.exit(0)

def measure(key,values):
    def number(field):
        x=values[field]
        require(type(x) in (int,float) and math.isfinite(x) and x>0,'Invalid measurement '+field)
        return x
    if key=='D03':
        require(number('center_1440')>=640 and number('center_1280')>=560,'Center width below target')
    elif key=='D07':
        require(number('editor_1440')>=680,'Editor too narrow')
    elif key=='D24':
        require(values['instruction_visible'] is True and type(values['modal_sheet']) is bool and (values['modal_sheet'] or number('canvas_768')>=420),'Tablet layout fails')
    elif key=='D26':
        samples=values['samples']
        covered=set()
        for s in samples:
            z,lat,dpr=s['zoom'],s['latitude'],s['dpr']
            require(all(type(s[k]) in (float,int) and math.isfinite(s[k]) and s[k]>0 for k in ('reference','status','overlay')),'Invalid scale')
            ref,a,b=s['reference'],s['status'],s['overlay']
            require(max(abs(a-ref),abs(b-ref),abs(a-b))<=0.005*ref,'Scale disagreement')
            require(all(type(x) in (int,float) and math.isfinite(x) for x in (z,lat,dpr)),'Invalid view')
            covered.add((z,lat,dpr))
        require({(z,lat,dpr) for z in (10,11) for lat in (0,41) for dpr in (1,2)}<=covered,'Missing scale samples')

def verify(data,key,folder,hashes):
    require(data['ticket']==key,'Ticket mismatch')
    state=data['state']
    require(state in ('CLOSED','BLOCKED','READY_FOR_REVIEW','IN_PROGRESS'),'Unknown state')
    t=tasks[key]
    require(data['prompt_sha256']==t['prompt_sha256'],'Obsolete prompt')
    if state!='CLOSED': return state
    require(all(isinstance(data[f],str) and data[f].strip() for f in
        ('agent','reviewer','reviewed_at_utc','source_revision','scope_result','rollback')),'Missing review details')
    require(data['reviewer'].casefold().strip()!=data['agent'].casefold().strip(),'Independent review missing')
    stamp=datetime.fromisoformat(data['reviewed_at_utc'].replace('Z','+00:00'))
    require(stamp.utcoffset()==timezone.utc.utcoffset(None) and stamp<=datetime.now(timezone.utc),'Invalid UTC timestamp')
    require(re.fullmatch('[0-9a-f]{40}',data['source_revision']),'Invalid Git revision')
    require(data['scope_result']=='PASS','Scope not passed')
    deps=t['requires'].split()
    require(data['dependencies']==deps and data['dependency_sha256']=={d:hashes[d] for d in deps},'Predecessor mismatch or changed receipt')
    require(all(type(data[k]) is list for k in ('checks','artifacts','limitations','changed_paths')),'Expected lists')
    cases=set()
    for c in data['checks']:
        require(c['result'] in ('PASS','FAIL','NOT_RUN','SKIPPED','WAIVED') and type(c['required']) is bool and
            all(isinstance(c[k],str) and c[k].strip() for k in ('case','command','expected','observed')),'Incomplete check')
        if c['required']:
            require(c['result']=='PASS','Required check not passed')
            cases.add(c['case'])
        if c['exit_code'] is not None:
            require(type(c['exit_code']) is int and (c['exit_code']==0 or c['result']!='PASS'),'Invalid exit status')
    require({'positive','negative'}<=cases,'Missing positive or negative test')
    evidence={}
    seen=set()
    for a in data['artifacts']:
        path=(folder/a['path']).resolve()
        require(path.is_relative_to(folder.resolve()) and path.is_file() and path.name!='receipt.json' and path.stat().st_size>0 and path not in seen,'Invalid or duplicate evidence path')
        seen.add(path)
        require(digest(path)==a['sha256'],'Digest mismatch for '+a['path'])
        evidence.setdefault(a['role'],[]).append(path)
    require(set(t['proof'].split())<=evidence.keys(),'Missing evidence role')
    if t['kind']=='Design':
        def dimensions(path):
            with path.open('rb') as f: header=f.read(24)
            require(header.startswith(b'\x89PNG\r\n\x1a\n') and header[12:16]==b'IHDR' and len(header)==24,'Expected PNG header')
            return header[16:24]
        before,after=evidence['before'],evidence['after']
        require([dimensions(x) for x in before]==[dimensions(x) for x in after],'Unmatched screenshots')
        values=json.loads(evidence['measurements'][0].read_text(encoding='utf-8-sig'))
        require(type(values) is dict and values,'Missing measurement record')
        measure(key,values)
    return state

hashes={}
eligible=[]
existing={}
invalid=[]
for key,r in tasks.items():
    directory=args.receipts/key
    receipt=directory/'receipt.json'
    missing=set(r['requires'].split())-hashes.keys()
    if not receipt.is_file():
        if directory.exists(): invalid.append(key+' has an execution directory without a receipt')
        elif not missing: eligible.append(key)
        continue
    try:
        state=verify(json.loads(receipt.read_text(encoding='utf-8-sig')),key,directory,hashes)
        if state=='CLOSED':
            require(not missing,'Unverified predecessors '+' '.join(sorted(missing)))
            hashes[key]=digest(receipt)
        else: existing[key]=state
    except (OSError,ValueError,KeyError,TypeError,AttributeError,OverflowError) as e:
        invalid.append(f'{key} invalid receipt: {e}')
if invalid:
    print('\n'.join(invalid),file=sys.stderr)
    sys.exit(2)
if args.prompt:
    if eligible: display(eligible[0])
    else: sys.exit('No unstarted eligible task. Review receipts and current scope.')
else:
    print(f'{len(hashes)} structurally closed / {len(tasks)}. Verify review and current HEAD manually.')
    for key,state in existing.items(): print(key,state)
    for key in (eligible if args.ready else eligible[:1]): print(key,tasks[key]['action'])
    if not eligible: print('No unstarted eligible task. Review outstanding receipts.')
