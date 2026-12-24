"""Filter the official ACL Anthology BibTeX export by publication year and title."""
import gzip,hashlib,re,sys
from pathlib import Path
ACL_URL='https://aclanthology.org/anthology.bib.gz'
HASH='c9e573386a0f21e9f6202a673c69d57132929ef350f3f817f2f0788b52ad8385'
# Match an alignment or defense expression, or a safety term paired with a model term.
SPECIFIC=r'\b(safety alignment|safe alignment|safety (pre ?training|mid ?training|post ?training|fine ?tuning|tuning)|safe rlhf|constitutional ai|safety distillation|safe distillation|over ?refus\w*|prompt injection|safe completions?|harmless assistant)\b'
SAFETY=r'\b(safe|safety|safer|harmless\w*|harmful\w*|jailbreak\w*|refus\w*|guard\w*|safeguard\w*|moderation|toxic\w*|human feedback|ai feedback|unauthorized|authorization)\b'
SYSTEM=r'\b(llms?|lrms?|language models?|reasoning models?|foundation models?|chatbots?|assistants?|agents?|agentic|tool use|tool calls?|rlhf|chain of thought|generative ai|gpt\w*|preference optimization|instruction tuning)\b'
def records(path,check=True):
    data=Path(path).read_bytes()
    if check and hashlib.sha256(data).hexdigest()!=HASH:raise ValueError('Different export. Recheck date and log before replacing snapshot.')
    for entry in re.split(r'(?m)^@',gzip.decompress(data).decode('utf-8')):
        if not entry.startswith(('inproceedings{','article{')):continue
        def field(key):
            m=re.search(r'(?ms)^\s*'+key+r'\s*=\s*"(.*?)"\s*,?\s*$',entry)
            return ' '.join(m[1].split()) if m else ''
        year=field('year')
        if not year.isdigit() or not 2021<=int(year)<=2026:continue
        title=field('title').replace('{','').replace('}','').replace('\\&','&')
        text=re.sub('[^a-z0-9]+',' ',title.lower())
        if not (re.search(SPECIFIC,text) or (re.search(SAFETY,text) and re.search(SYSTEM,text))):continue
        doi=field('doi')
        yield dict(source='ACL',record_id='ACL-'+entry.split('{',1)[1].split(',')[0],title=title,url=field('url'),year=year,arxiv='',doi=('https://doi.org/'+doi.lower()) if doi else '',openalex='',tag='',short_name='',abstract_signals='unavailable')
if __name__=='__main__':
    import csv
    rs=list(records(sys.argv[1]))
    w=csv.DictWriter(sys.stdout,fieldnames=list(rs[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rs)
