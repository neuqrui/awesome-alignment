"""Build GitHub-native routes through the survey, independent of the older pilot."""
import csv
import runpy
from pathlib import Path

root=Path(__file__).resolve().parents[1]

def read(file):
    with (root/'survey'/file).open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f))

def clean(s):
    return s.replace('|','&#124;').replace('[','(').replace(']',')').replace('<','&lt;').replace('_',' ')

def paper(r):
    return '['+clean(r['short_label'])+']('+r['url']+')'

def page(name,title,description,groups,header,format_row):
    nav=' · '.join(f"[{s}](#{s.lower().replace(' ','-')})" for s,group in groups)
    lines=['# '+title,'','[Overview](../README.md) · '+nav,'',description,'']
    for heading,group in groups:
        lines.extend(['## '+heading,'','1 study' if len(group)==1 else f'{len(group)} studies','',header,'|'+'---|'*(header.count('|')-1)])
        lines.extend(format_row(r) for r in sorted(group,key=lambda r:(-int(r['year']),r['short_label'].casefold())))
        lines.extend(['','[Back to overview](../README.md)',''])
    (root/'docs'/name).write_text('\n'.join(lines),encoding='utf8')

def build():
    rows=read('review_map.csv')
    by={r['paper_key']:r for r in rows}
    audit={r['paper_key']:r for r in read('corpus_coding.csv')}
    assert len(rows)==len(by)==194 and len(audit)==82
    assert set(audit)=={r['paper_key'] for r in rows if r['audit']=='1'}
    a=[by[k] for k in audit]
    def code(r):return audit[r['paper_key']]
    stages={'Pretrain':'Pretraining','Mid_Train':'Mid-training','Safety_Post':'Safety post-training','Cap_Post':'Task adaptation','Deployment':'Deployment','Post_Deploy':'Multiple stages','Mixed':'Multiple stages'}
    assert {r['stage'] for r in rows}==set(stages)
    groups=[(s,[r for r in rows if stages[r['stage']]==s]) for s in dict.fromkeys(stages.values())]
    page('library.md','All 194 studies by intervention stage',
        'Each link opens the cited version. Stage describes the intervention. The last column identifies the subset with detailed decision and evaluation coding. See the [complete titles and bylines](../survey/review_map.csv).',
        groups,'| Study | Year | Focus | Mechanism tags | Audited target |',
        lambda r:f"| {paper(r)} | {r['year']} | {r['setting']} | {clean(r['mechanism']).replace('; ', ' · ')} | {code(r)['dim_what'] if r['paper_key'] in audit else '—'} |")
    groups=[(label,[r for r in a if code(r)['dim_what']==s]) for s,label in [('Response','Responses'),('Reasoning','Reasoning'),('Action','Actions'),('Trajectory','Trajectories')]]
    assert sum(len(g) for _,g in groups)==82
    page('targets.md','What decision changes?',
        'A tool call and a sequence of calls can require different safeguards. Each study appears under its primary target. Policy means the intervention shapes model behavior. Guard means the audit follows an external safeguard.',
        groups,'| Study | Year | Component | Method | Stage |',
        lambda r:f"| {paper(r)} | {r['year']} | {'Policy' if code(r)['alignment_type']=='Intrinsic' else 'Guard'} | {clean(code(r)['dim_how'])} | {stages[code(r)['dim_when']]} |")
    groups=[(label,[r for r in a if code(r)['alignment_type']==s]) for s,label in [('Intrinsic','Model policy'),('External','Runtime safeguards')]]
    cells=['eval_utility','eval_overrefusal','eval_cot_safety','eval_exec_state','report_efficiency','eval_persistence']
    display={'1':'✓','?':'—','NA':'N/A'}
    assert [sum(code(r)[k]=='1' for r in a) for k in cells]==[74,29,4,20,36,17]
    page('tests.md','What do the evaluations establish?',
        '✓ marks a documented test, — an applicable test we could not confirm, and N/A a test outside scope. Trace includes risk recognition. Action includes logs and simulations. Retest requires further parameter updates. See the [evidence for each cell](../survey/cell_evidence.csv).',
        groups,'| Study | Utility | Benign refusal | Trace | Action | Cost | Retest |',
        lambda r:'| '+paper(r)+' | '+' | '.join(display[code(r)[k]] for k in cells)+' |')
    runpy.run_path(str(root/'survey/trends.py'),run_name='__main__')

if __name__=='__main__':build()
