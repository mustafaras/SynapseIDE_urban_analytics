"""Exercise only disposable evidence. Never writes to the execution ledger."""
from pathlib import Path
from tempfile import TemporaryDirectory
from datetime import datetime,timezone
import hashlib,json,subprocess,sys,contextlib,io,runpy

here=Path(__file__).parent
with TemporaryDirectory() as temp:
    base=Path(temp)
    def invoke(*flags,code=0):
        run=subprocess.run([sys.executable,str(here/'next.py'),'--receipts',temp,*flags],capture_output=True,text=True)
        assert run.returncode==code,(run.stdout,run.stderr)
        return run.stdout if code==0 else run.stderr
    def save(ticket):
        (base/ticket['ticket']/'receipt.json').write_text(json.dumps(ticket),encoding='utf8')
    def make(key):
        folder=base/key
        folder.mkdir()
        ticket=json.loads(invoke('--template',key))
        ticket.update(state='CLOSED',agent='fixture',reviewer='test double',source_revision='a'*40,
                      reviewed_at_utc=datetime.now(timezone.utc).isoformat(),scope_result='PASS',rollback='disposable')
        for c in ticket['checks']: c.update(command='test',expected='expected',observed='observed',result='PASS')
        for a in ticket['artifacts']:
            role=a['role']
            raw=role.encode()
            if role in ('before','after'): raw=(here.parent/'design/screens/01-ide.png').read_bytes()
            if role=='measurements': raw=b'{"center_1440":640,"center_1280":560}'
            (folder/role).write_bytes(raw)
            a.update(path=role,sha256=hashlib.sha256(raw).hexdigest())
        save(ticket)
        return ticket
    previous=sys.argv
    try:
        sys.argv=['next.py','--receipts',temp]
        with contextlib.redirect_stdout(io.StringIO()):
            measure=runpy.run_path(str(here/'next.py'))['measure']
    finally:
        sys.argv=previous
    def reject(key,**values):
        try: measure(key,values)
        except ValueError: return
        raise AssertionError(key+' failed to reject bad measurements')
    measure('D07',dict(editor_1440=680))
    reject('D07',editor_1440=679)
    measure('D24',dict(canvas_768=420,modal_sheet=False,instruction_visible=True))
    measure('D24',dict(modal_sheet=True,instruction_visible=True))
    reject('D24',canvas_768=291,modal_sheet=False,instruction_visible=True)
    reject('D24',modal_sheet=True,instruction_visible=False)
    samples=[dict(zoom=z,latitude=lat,dpr=dpr,reference=1000,status=1005,overlay=1000)
             for z in (10,11) for lat in (0,41) for dpr in (1,2)]
    measure('D26',dict(samples=samples))
    reject('D26',samples=samples[1:])
    reject('D26',samples=samples[:-1]+[dict(samples[-1],status=1006)])
    reject('D26',samples=samples[:-1]+[dict(samples[-1],overlay=float('nan'))])
    print('Editor, tablet and scale thresholds passed positive and negative controls.')
    assert 'T01-01' in invoke('--ready')
    a=make('T01-01')
    assert 'T01-02' in invoke('--ready')
    for field,bad in [('reviewer','fixture'),('prompt_sha256','old'),('reviewed_at_utc','incorrect'),('dependencies',['D01'])]:
        save(dict(a,**{field:bad}))
        invoke('--prompt',code=2)
    save(dict(a,artifacts=a['artifacts'][:1]))
    assert 'Missing evidence' in invoke(code=2)
    save(dict(a,checks=a['checks'][:1]))
    assert 'negative' in invoke(code=2)
    a['checks'][0]['exit_code']=1
    save(a)
    assert 'exit' in invoke(code=2)
    a['checks'][0]['exit_code']=0
    save(a)
    make('T01-02')
    save(dict(a,limitations=['changed after acceptance']))
    assert 'Predecessor' in invoke(code=2)
    save(a)
    make('T01-03')
    make('T01')
    assert 'D01' in invoke('--ready')
    make('D01')
    make('D02')
    d=make('D03')
    assert 'D04' in invoke('--ready')
    m=base/'D03'/'measurements'
    m.write_bytes(b'{"center_1440":640,"center_1280":180}')
    assert 'Digest mismatch' in invoke(code=2)
    next(x for x in d['artifacts'] if x['role']=='measurements')['sha256']=hashlib.sha256(m.read_bytes()).hexdigest()
    save(d)
    assert 'Center width' in invoke(code=2)
    print('Receipt checks passed in disposable storage, including changed predecessors and below-target width.')
