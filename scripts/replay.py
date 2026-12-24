"""Retrieve a fresh OpenAlex comparison export without editing the frozen ledger."""
from pathlib import Path
from urllib.request import Request,urlopen
import csv,json,re,time,datetime
from build import ROOT,read,save
def flags(idx):
    text=' '.join(w for i,w in sorted((i,w) for w,ns in (idx or {}).items() for i in ns)).lower()
    patterns={'lm':r'\b(?:llms?|ml[l]ms?|vlms?|ai agents?|lrms?|gpt[- ]?\d|language models?|foundation models?|reasoning models?|chatbots?|chatgpt|large models?)\b','intervention':r'we (?:propose|introduce|present|develop|design|train|fine.tune|implement)|our (?:approach|method|framework|intervention)','safety':r'safe(?:ty|guard|r|ly)?\b|harm(?:less|ful)|jailbreak|toxic|over.?refus|refusal|unlearn|policy violation|prompt injection|misalignment|malicious','test':r'evaluat|experiment|benchmark|outperform|empiric|attack success|results (?:show|demonstrate)','multi':r'vision.language|multimodal|multi.modal|\bmllms?\b'}
    return ('|'.join(k for k,v in patterns.items() if re.search(v,text)) or 'none') if text else 'unavailable'
def replay():
    batch=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    out=ROOT/'.cache'/batch
    out.mkdir(parents=True)
    results=[]
    for q in read('data/search_log.csv'):
        if q['source']=='ACL':
            from anthology import ACL_URL,records
            local=out/'anthology.bib.gz'
            with urlopen(ACL_URL,timeout=120) as stream:local.write_bytes(stream.read())
            results.extend(records(local,check=False))
            continue
        n=0
        for page in range(1,101):
            url=q['url']+'&page='+str(page)
            if not url.startswith('https://api.openalex.org/works?'):raise ValueError(url)
            with urlopen(Request(url,headers={'User-Agent':'SafetyAlignmentEvidence/1.0'}),timeout=60) as response:
                payload=response.read()
            doc=json.loads(payload)
            (out/(q['source']+'-'+str(page)+'.json')).write_bytes(payload)
            for item in doc['results']:
                n+=1
                doi=item.get('doi') or ''
                u=doi or (item.get('primary_location') or {}).get('landing_page_url') or item['id']
                ax=re.search(r'(?:arxiv\.org/(?:abs|pdf)/|10\.48550/arxiv\.)(\d{4}\.\d{4,5})\b',u,re.I)
                results.append(dict(source=q['source'],record_id=q['source']+'-'+batch+'-'+str(n),title=item.get('title') or '(title unavailable)',url=u,year=item['publication_year'],arxiv=ax[1] if ax else '',doi=doi,openalex=item['id'],tag='',short_name='',abstract_signals=flags(item.get('abstract_inverted_index'))))
            if n>=doc['meta']['count']:break
            if not doc['results']:raise RuntimeError('Unexpected empty page')
            time.sleep(1)
        else:raise RuntimeError('Search exceeds 100 pages. Split the date range.')
        print(q['source'],n)
    save(out/'retrieval.csv',results)
    print(out)
if __name__=='__main__':replay()
