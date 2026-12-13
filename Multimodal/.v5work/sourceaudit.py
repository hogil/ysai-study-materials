from pathlib import Path
import re,subprocess
def blocks(p):
 v=p.read_text(encoding='utf-8-sig').split('---\n',1)[-1]
 z=re.split(r'(?m)^\s*(?:참석자 \d+ )?((?:\d+:)?\d\d:\d\d)\s*$',v)
 return [(k,' '.join(s.split())) for k,s in zip(z[1::2],z[2::2])]
def base(w):return next(Path('..').rglob(f'week{w}_lecture_transcript.md'))
if __name__=='__main__':
 for w in [2,3,4,5,*range(7,16)]:
  p=base(w);a=blocks(p);print(w,len(a),a[-1][0] if a else '-',p.parent)
  if w>=12:
   for f in p.parent.rglob('*v2.md'):
    z=blocks(f);print(f.name,len(z),z[-1][0] if z else '',z[0][1][:55] if z else '')
   for f in p.parent.glob('*.*'):
    if f.suffix in ('.mp3','.m4a'):print(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(f)]).decode().strip())


