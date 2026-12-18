import sys
def load(keys,f):
    out={};i=0;bad=0
    for n,l in enumerate(open(f,encoding='utf-8').read().rstrip('\n').split('\n'),1):
        if l.startswith('='):
            k=l[1:].rstrip()
            if i>=len(keys) or not keys[i].startswith(k.strip('"')) and keys[i].strip('"')!=k.strip('"'):
                print(f'{f}:{n} décalage : attendu «{keys[i] if i<len(keys) else None}», trouvé «{k}»'); bad+=1
                j=[x for x in range(len(keys)) if keys[x].strip('"')==k.strip('"')]
                if j: print('   écart',i-j[0]); i=j[0]
            continue
        out[keys[i]]=l; i+=1
    if i!=len(keys): print('fin',i,len(keys)); bad+=1
    return out,bad
if __name__=='__main__':
    k=open(sys.argv[1],encoding='utf-8').read().split('\n'); load(k,sys.argv[2])
