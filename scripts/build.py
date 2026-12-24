"""Rebuild the review queue from the frozen search exports. Python 3.9+, offline."""
import csv,hashlib,collections,re,unicodedata,json,os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(path):
 with (ROOT/path).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def save(path,rows,fields=None,bom=False):
 dst=ROOT/path; dst.parent.mkdir(exist_ok=True,parents=True)
 tmp=dst.with_name(dst.name+'.tmp')
 with tmp.open('w',encoding='utf-8-sig' if bom else 'utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields or list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
 tmp.replace(dst)
def norm(t):
 return ''.join(x for x in unicodedata.normalize('NFKD',t.lower()) if x.isalnum())
def unique(rs):
 # Union identifiers, also across bridge records. No fuzzy title merging.
 edges={};parents=list(range(len(rs)))
 def root(i):
  while parents[i]!=i:
   parents[i]=parents[parents[i]];i=parents[i]
  return i
 for i,r in enumerate(rs):
  for field in ['arxiv','doi','openalex','title','url']:
   v=r[field].strip().lower()
   if field=='title':
    v=norm(v)
    if len(v)<12 or v=='titleunavailable':continue
   if not v:continue
   key=field,v
   if key in edges:parents[root(i)]=root(edges[key])
   edges[key]=i
 groups=collections.defaultdict(list)
 for i,r in enumerate(rs):groups[root(i)].append(r)
 return list(groups.values())
def screen(group):
 t=' '.join(x['title'] for x in group).lower()
 sig=set('|'.join(r['abstract_signals'] for r in group).split('|'))
 if 'multi' in sig or 'multimodal' in t or 'multi-modal' in t:return 'check','Check modality and availability of a text-only arm.'
 if sig-{'unavailable'}:
  if not re.search(r'safe(?:ty|r|ly)?\b|guard|harmful|harmless|refus|constitution|jailbreak|toxicity|safeguard|unlearn|misalign',t) and 'safety' not in sig:
   return 'context','No explicit safety signal in available title or abstract.'
  if 'lm' not in sig and not re.search('llm|language model|reasoning model|chatbot|gpt|ai agent|agentic|foundation model',t):
   return 'check','Verify that the system is in scope.'
  if {'lm','intervention','safety','test'}<=sig:return 'advance','Abstract cues for model, safety, intervention and evaluation. Verify in full text.'

 if re.search(r'\bsurvey\b|systematic (literature )?review|scoping review|a review of',t):return 'context','Secondary synthesis. Check references.'
 if re.search('multimodal|multi-modal|vision.language|mllms|embodied|vision.language.action|robotic',t):return 'check','Modality boundary. Check for separable text results.'
 if re.search(r'\b(benchmark|benchmarking|evaluating|measuring|diagnosing|diagnostic|understanding|assessing|analysis of)\b',t):return 'check','Check for an original intervention inside a benchmark or diagnostic.'
 if re.search('alignment|safety|harmless|guard|over.?refusal|refusal|constitution|safeguard|safe |harmful|refus|jailbreak',t) and re.search('train|tun(e|ing)|protect|defen|mitigat|interven|reward|guard|improv|optim|learning|distill|aligning|align |enhanc|alignment (with|via|through|using|by|for)|reinforc|robust|prevent|shield|calibrat|steer|reduc|monitor|pruning|enforc|regulariz',t):return 'advance','Safety term with intervention signal in title. Check mechanism and outcome.'
 if re.search('safety|safe |alignment|harmless|guard|over.?refusal|refusal|constitution|harmful|jailbreak|refuse|injection|risk|red.team|toxicity|post.training|reinforcement learning',t):return 'check','Relevant title. Eligibility unclear.'
 return 'context','No direct safety intervention signal. Retain for recall check.'
def merge(sources=None,output='data/papers.csv'):
 if sources is None:sources=read('data/sources.csv')
 papers=[];keys=set()
 assert len(sources)==len(set(r['record_id'] for r in sources))
 for g in unique(sources):
  v=g[0]
  def first(k):return next((r[k] for r in g if r[k]),'')
  ax=first('arxiv');oa=first('openalex').split('/')[-1]
  key=v['record_id'] if v['source']=='draft' else ('ax'+ax if ax else oa or v['record_id'])
  assert key not in keys,key
  keys.add(key)
  url='https://arxiv.org/abs/'+ax if ax else next((r['url'] for r in g if 'scholar.google' not in r['url']),v['url'])
  priority,why=screen(g)
  papers.append(dict(paper_id=key,title=v['title'],year=first('year'),url=url,arxiv=ax,method=first('short_name'),priority=priority,reason=why,records='|'.join(r['record_id'] for r in g),sources='|'.join(dict.fromkeys(r['source'] for r in g))))
 save(output,papers)
 print('records',len(sources),'unique',len(papers),'merged',len(sources)-len(papers),collections.Counter(r['priority'] for r in papers))
 return papers
def public_search():
 log=read('data/search_log.csv')
 allowed={q['source'] for q in log}
 assert all(re.fullmatch('OA[0-9]+|ACL',s) for s in allowed)
 src=[x for x in read('data/sources.csv') if x['source'] in allowed]
 assert all(int(q['returned'])==sum(x['source']==q['source'] for x in src) for q in log)
 assert all(not x['tag'] and not x['short_name'] for x in src)
 save('data/public_records.csv',src)
 return merge(src,'data/public_screen.csv')
def forms(papers):
 # Keep human decisions private. Never populate them with algorithm output.
 ids={p['paper_id'] for p in papers}
 for slot in '12':
  path='review/public_reviewer_'+slot+'.csv'
  old=read(path) if (ROOT/path).exists() else []
  if len({x['paper_id'] for x in old})!=len(old) or any(x['paper_id'] not in ids for x in old):
   raise ValueError('Review IDs changed. Reconcile old records before rebuilding forms.')
  indexed={x['paper_id']:x for x in old}
  new=[]
  for p in sorted(papers,key=lambda x:hashlib.sha256(x['paper_id'].encode()).hexdigest()):
   new.append(indexed.get(p['paper_id'],{k:p[k] for k in ['paper_id','title','url']}))
  save(path,new,'paper_id title url reviewer protocol title_abstract full_text primary_reason page_table notes date'.split(),True)
 if not (ROOT/'review/public_adjudication.csv').exists():
  save('review/public_adjudication.csv',[],'paper_id criterion decision_1 decision_2 final_decision reviewer rationale evidence date'.split(),True)
if __name__=='__main__':
 papers=merge()
 public=public_search()
 if os.environ.get('MAKE_FORMS')=='1':forms(public)
 from catalog import export
 export(ROOT,read,save,papers)
 from guide import build as build_survey_guides
 build_survey_guides()
