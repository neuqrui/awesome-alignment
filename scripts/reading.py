"""Use explicit paper IDs so that reordering the source CSV cannot move a paper."""
import re
from collections import defaultdict

introductions = {
    'Foundations': 'How do examples, human preferences and written rules define the behavior a model should learn? Start with the source of supervision, then ask when the model first encounters it.',
    'Model alignment': 'Training can change the answer, the reasoning that precedes it or both. Compare the signal a method supplies with the part of the generation that receives the update.',
    'Agent policies': 'For an agent, selecting a tool also means choosing arguments, privileges and timing. These papers train the policy to resolve conflicts, ask for help or repair a failed sequence.',
    'Runtime safeguards': 'A monitor can intervene during reasoning, before a call or across a sequence of actions. What can it still prevent at each point, and which permissions or state must it observe?',
    'Safety retention': 'A model can pass a safety test immediately after alignment and fail it after learning a task. Compare defenses built into the initial policy with those applied during later updates.'
}
def anchor(s):
    return '#'+s.lower().replace(' ','-')

def generate(root,read,template):
    studies={r['paper_key']:r for r in read('survey/review_map.csv')}
    order=read('survey/reading_order.csv')
    assert len(studies)==len(order)==len(set(r['paper_key'] for r in order))==194
    models=defaultdict(list)
    for row in read('data/checkpoints.csv'):
        if row['access']=='public' and row['role'] in ('policy','guard') and row['paper_id'] in studies:
            models[row['paper_id']].append(row['url'])
    sections={name:{} for name in introductions}
    for meta in order:
        r=studies[meta['paper_key']]
        title=r['title'].replace(r'SAVeR\textsuperscript2','SAVeR²').replace('$S^3$','S³').replace(' -- ',' — ')
        title=re.sub(r':(?=[A-Z])',': ',title)
        title=title.rstrip('.')
        name={'S3':'S³','SAVeR2':'SAVeR²','HHH context distillation':'HHH'}.get(r['short_label'],r['short_label'])
        label=title if title.lower().startswith(name.lower()+':') else f'{name} · {title}'
        if label==title:
            label='**'+title[:len(name)]+'**'+title[len(name):]
        else:
            label='**'+name+'** · '+title
        entry=f"- **\x60{meta['source']}\x60** {label} [[paper]({r['url']})]"
        if models[r['paper_key']]:
            entry+=f" [[model]({models[r['paper_key']][0]})]"
        sections[meta['section']].setdefault(meta['topic'],[]).append((int(r['year']),entry))
    lines=[];toc=[]
    for k,topics in sections.items():
        n=sum(len(g) for g in topics.values())
        lines.extend(['## '+k,'',introductions[k],''])
        toc.append(f"- **[{k}]({anchor(k)})** ({n})")
        for label,group in topics.items():
            toc.append(f"  - [{label}]({anchor(label)})")
            lines.extend(['### '+label,''])
            if label=='Pretraining and mid-training':
                lines.extend(['Background reading from the survey · [Safety Pretraining: Toward the Next Generation of Safe AI](https://papers.neurips.cc/paper_files/paper/2025/hash/3e84c4e0acee2be072571fedc70700a9-Abstract-Conference.html) (NeurIPS 2025). This paper is outside the 194-study index.',''])
            lines.extend(e for _,e in sorted(group,key=lambda x:x[0]))
            lines.append('')
        lines.extend(['[Back to the reading guide](#reading-guide)',''])
    return template.replace('@contents@','\n'.join(toc)).replace('@papers@','\n'.join(lines).strip())
