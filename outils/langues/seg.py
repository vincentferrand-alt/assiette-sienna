from ciq import A,D
import re,collections
def segs(s):
    out=[];d=0;c=''
    for ch in s:
        if ch in '([': d+=1
        if ch in ')]': d-=1
        if ch==',' and d==0: out.append(c.strip()); c=''
        else: c+=ch
    out.append(c.strip()); return [x for x in out if x]
if __name__=='__main__':
    H=collections.Counter();M=collections.Counter()
    for q in D['Q']:
        x=segs(q[1]); H[x[0]]+=1
        for y in x[1:]: M[y]+=1
    print(len(H),sum(len(h) for h in H),len(M),sum(len(h) for h in M)); print(M.most_common(60))
    print(sum(len(q[1]) for q in D['Q']))
