from seg import segs
from ciq import D
import re
MOY=re.compile(r'\s*\((aliment moyen)\)\s*$')
def dec(s):
    m=bool(MOY.search(s)); return segs(MOY.sub('',s).strip()),m
H={};M={}
for q in D['Q']:
    x,_=dec(q[1]); H.setdefault(x[0],len(H))
    for y in x[1:]: M.setdefault(y,len(M))
if __name__=='__main__':
    print(len(H),len(M)); open('H.txt','w').write('\n'.join(H)); 
    # modificateurs : regrouper les accords
    open('M.txt','w').write('\n'.join(sorted(M)))
    print(open('M.txt').read())
