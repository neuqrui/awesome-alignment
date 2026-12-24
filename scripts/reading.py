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

def count_badge(root,name,label,count,color,left):
    """Keep corpus totals visible even when the live GitHub badge service is offline."""
    right=12+7*len(str(count))
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{left+right}" height="20" role="img" aria-label="{label} {count}">'
         f'<rect width="{left}" height="20" fill="#555"/><rect x="{left}" width="{right}" height="20" fill="{color}"/>'
         f'<g fill="#fff" font-family="Verdana,DejaVu Sans,sans-serif" font-size="11" text-anchor="middle">'
         f'<text x="{left/2}" y="14">{label}</text><text x="{left+right/2}" y="14">{count}</text></g></svg>')
    (root/'assets'/'icons'/f'{name}.svg').write_text(svg+'\n',encoding='utf8')

def generate(root,read,template):
    studies={r['paper_key']:r for r in read('survey/review_map.csv')}
    order=read('survey/reading_order.csv')
    assert len(studies)==len(order)==len(set(r['paper_key'] for r in order))==194
    models=defaultdict(list)
    for row in read('data/checkpoints.csv'):
        if row['access']=='public' and row['role'] in ('policy','guard') and row['paper_id'] in studies:
            models[row['paper_id']].append(row['url'])
    audited=sum(r['audit']=='1' for r in studies.values())
    count_badge(root,'papers','Curated papers',len(studies),'#2054BC',99)
    count_badge(root,'audit','Audited studies',audited,'#00796E',100)
    template=template.replace('@paper_count@',str(len(studies))).replace('@audit_count@',str(audited))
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
        venue=meta['source']
        assert re.search(r' 20[0-9]{2}$', venue),venue
        assert not meta['venue_url'] or meta['venue_url'].startswith('https://')
        assert not venue.startswith('arXiv') or meta['venue_basis']=='preprint'
        if meta['venue_url']:
            venue_label=f"[`{venue}`]({meta['venue_url']})"
        else:
            venue_label=f"`{venue}`"
        entry=f"- **{venue_label}** {label} [[paper]({r['url']})]"
        if models[r['paper_key']]:
            entry+=f" [[model]({models[r['paper_key']][0]})]"
        sections[meta['section']].setdefault(meta['topic'],[]).append((int(venue[-4:]),entry))
    lines=[];toc=[]
    for k,topics in sections.items():
        n=sum(len(g) for g in topics.values())
        icon=f'<img src="assets/icons/{anchor(k)[1:]}.svg" height="30" align="absmiddle" alt="">'
        lines.extend(['## '+icon+k,'',introductions[k],''])
        toc.append(f"- **[{k}]({anchor(k)})** ({n})")
        for label,group in topics.items():
            toc.append(f"  - [{label}]({anchor(label)})")
            lines.extend(['### '+label,''])
            if label=='Pretraining and mid-training':
                lines.extend(['Background reading from the survey · [Safety Pretraining: Toward the Next Generation of Safe AI](https://papers.neurips.cc/paper_files/paper/2025/hash/3e84c4e0acee2be072571fedc70700a9-Abstract-Conference.html) (NeurIPS 2025). This paper is outside the 194-study index.',''])
            lines.extend(e for _,e in sorted(group,key=lambda x:x[0]))
            lines.append('')
        lines.extend(['[Back to contents](#table-of-contents)',''])
    return template.replace('@contents@','\n'.join(toc)).replace('@papers@','\n'.join(lines).strip())
