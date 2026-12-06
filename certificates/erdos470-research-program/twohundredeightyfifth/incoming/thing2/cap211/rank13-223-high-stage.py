from pathlib import Path
import subprocess as sp,json
p=Path
plan=[];selection=[]
for a,b in [(271,719),(241,1091),(241,1087)]:
 key=f'{a}-{b}'
 pre=f'rank13-223-high-{key}'
 raw=sp.check_output(['python','rank13-high-boxes.py','223',str(a),str(b)])
 filename=pre+'-boxes.json'
 p(filename).write_bytes(raw);box=json.loads(raw)
 way=min(box,key=lambda w:sum(t['hi']-t['lo']+1 for t in box[w][1]))
 selection.append(f'{key} {way}')
 for i,parent in enumerate(box[way][1]):
  f=pre+f'-{way}-{i}-refined.json'
  sp.run(['python','rank13-optimize-high-boxes.py',filename,way,str(i),f],check=True,capture_output=True)
  child=json.loads(p(f).read_text())['refined'][1]
  for j,t in enumerate(child):
   for lo in range(t['lo'],t['hi']+1,500000):plan.append(f"{key} {way} {i} {j} {lo} {min(lo+499999,t['hi'])}")
p('rank13-223-high-select.txt').write_text('\n'.join(selection)+'\n')
p('rank13-223-high-plan.txt').write_text('\n'.join(plan)+'\n')
