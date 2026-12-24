"""Export only the public database searches for the protocol in the survey."""
import sys,subprocess,shutil
from pathlib import Path
from build import ROOT,read
dest=Path(sys.argv[1]).resolve()
assert (dest/'data/screening.csv').is_file() and (dest/'figures/generate_figures.py').is_file()
subprocess.run([sys.executable,str(ROOT/'scripts/build.py')],check=True)
for source,target in [('public_records','sources'),('public_screen','papers'),('search_log','search_log')]:
    shutil.copyfile(ROOT/'data'/(source+'.csv'),dest/'data'/(target+'.csv'))
src=(ROOT/'scripts/build.py').read_text().split('def public_search(')[0]
src=src.replace("key=v['record_id'] if v['source']=='draft' else ","key=")
(dest/'data/rebuild_pool.py').write_text(src+'\nif __name__=="__main__":merge()\n')
shutil.copyfile(ROOT/'scripts/anthology.py',dest/'data/anthology.py')
rep=(ROOT/'scripts/replay.py').read_text().replace('from build import','from rebuild_pool import')
(dest/'data/replay.py').write_text(rep)
subprocess.run([sys.executable,'data/reproduce.py'],cwd=dest,check=True)
subprocess.run([sys.executable,'-c','from figures.generate_figures import screening; screening()'],cwd=dest,check=True)
