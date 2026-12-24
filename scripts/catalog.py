from pathlib import Path
from collections import Counter
import json
def export(root,read,save,papers):
    db={r['paper_id']:r for r in papers}
    sources=read('data/sources.csv')
    profile=read('data/profiles.csv')
    recipes=read('data/training.csv')
    models=read('data/checkpoints.csv')
    by={r['paper_id']:r for r in profile}
    assert len(by)==len(profile)
    for x in sources:
        if x['arxiv']:
            assert x['arxiv'][2:4] in [str(i).zfill(2) for i in range(1,13)]
            if x['source'].startswith('OA'):assert 'arxiv' in x['doi'].lower() or 'arxiv.org/' in x['url']
    for q in read('data/search_log.csv'):
        assert int(q['returned'])==sum(r['source']==q['source'] for r in sources)
    assert len({x['hf_id'] for x in models})==len(models)
    for r in models:
        assert r['role']=='base' or r['paper_id'] in by
        assert int(r['weight_files']) and int(r['weight_bytes'])>0 and r['revision']
    parts=[]
    for i,x in enumerate(recipes,1):
        assert x['paper_id'] in by
        if x['components']:
            counts=[p.rsplit(':',1) for p in x['components'].split('|')]
            assert sum(int(n) for k,n in counts)==int(x['size'])
            for k,n in counts:
                parts.append(dict(row=i,paper_id=x['paper_id'],method=x['method'],phase=x['phase'],backbone=x['backbone'],basis=x['scale_basis'],unit=x['unit'],component=k,count=n,total=x['size'],within_row_pct=round(100*int(n)/int(x['size']),3),evidence=x['evidence']))
    save('data/components.csv',parts)
    def label(s):return s.replace('|','/').replace('[','(').replace(']',')').replace('<','&lt;')
    counts=Counter(x['priority'] for x in papers)
    order={'advance':0,'check':1,'context':2}
    ranked=sorted(papers,key=lambda x:(order[x['priority']],x['paper_id'] not in by,x['title'].lower()))
    save('data/triage.csv',[dict(paper_id=p['paper_id'],title=p['title'],url=p['url'],priority=p['priority'],reason=p['reason'],profile='yes' if p['paper_id'] in by else 'pending') for p in ranked])
    public=[m for m in models if m['role']=='policy' and m['access']=='public']
    save('data/gpu_candidates.csv',public)
    bases={'deepseek-ai/DeepSeek-R1-Distill-Qwen-7B','Qwen/Qwen3-1.7B'}
    pilot=[]
    for m in models:
        match=next((b for b in sorted(bases) if b==m['hf_id'] or (m in public and b in [m['card_base'],m['adapter_base']])),'')
        if match:pilot.append(dict(matched_base=match,**m))
    save('data/pilot.csv',sorted(pilot,key=lambda x:(x['matched_base'],x['role'],x['hf_id'])))
    totals=dict(raw=len(sources),unique=len(papers),merged=len(sources)-len(papers),**counts,profiles=len(profile),recipe_papers=len(set(p['paper_id'] for p in recipes if p['scale_basis'] not in ('unextracted','no_policy_fit_coded'))),component_papers=len(set(r['paper_id'] for r in parts)),checkpoints=len(models),policies=len(public),public_full=sum(m['artifact']=='full' for m in public),public_adapter=sum(m['artifact']=='adapter' for m in public),public_bytes=sum(int(m['weight_bytes']) for m in public))
    pub=read('data/public_screen.csv')
    by_record={x:p['paper_id'] for p in ranked for x in p['records'].split('|')}
    public_view=[dict(x,profile_key=by_record[x['records'].split('|')[0]]) for x in pub]
    retrieved=len(read('data/public_records.csv'))
    totals.update(retrieved=retrieved,public_candidates=len(pub),repeats=retrieved-len(pub))
    (root/'data/summary.json').write_text(json.dumps(totals,indent=2)+'\n')
    lines=['# Studies by intervention stage','', 'These are provisional profiles. A paper can have several phases. The first data column reports the number of extracted training rows. See [the full evidence](../data/training.csv).','']
    for phase in sorted({r['stage'] for r in profile}):
        lines+=['## '+phase.replace('_',' ').title(),'','| Method and paper | Mechanism | Training rows | Weight entries |','|---|---|---:|---:|']
        for r in sorted(profile,key=lambda x:x['method'].lower()):
            if r['stage']!=phase:continue
            k=r['paper_id'];p=db[k]
            n=sum(x['paper_id']==k and x['scale_basis'] not in ('unextracted','no_policy_fit_coded') for x in recipes)
            m=[x for x in models if x['paper_id']==k]
            assert int(r['checkpoint_count'])==len(m)
            lines.append(f"| **{label(r['method'])}** · [{label(p['title'])}]({p['url']}) | {r['algorithm_family']} | {n or 'pending'} | {len(m) or 'unknown'} |")
        lines.append('')
    (root/'docs/papers.md').write_text('\n'.join(lines))
    lines=['# Checkpoint inventory','','File metadata only. See [the evaluation protocol](gpu.md) for eligibility checks.','']
    for role in ['policy','base','guard','pretrain','specialized']:
        lines+=['## '+role.title(),'','| Paper | Checkpoint | Weights | Access | GB | License on card |','|---|---|---|---|---:|---|']
        for r in models:
            if r['role']!=role:continue
            k=r['paper_id'];method=by[k]['method'] if k else 'Control'
            lines.append(f"| {method} | [{r['hf_id']}]({r['url']}/tree/{r['revision']}) | {r['artifact']} | {r['access']} | {int(r['weight_bytes'])/1e9:.2f} | {label(r['license'])} |")
        lines.append('')
    (root/'docs/models.md').write_text('\n'.join(lines))
    template=(root/'scripts/readme.template').read_text()
    for k,v in totals.items():template=template.replace('@'+k+'@',f'{v:,}')
    from reading import generate
    (root/'README.md').write_text(generate(root,read,template),encoding='utf8')
    view=(root/'scripts/index.template').read_text()
    payload=json.dumps([ranked+public_view,profile,recipes,models,totals],ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    (root/'index.html').write_text(view.replace('/*DATA*/',payload))
    print(totals)
