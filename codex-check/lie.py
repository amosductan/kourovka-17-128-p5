"""Search for enough independent identities. check.py does not import this."""
from time import perf_counter
from functools import lru_cache
import json
import sys

start=perf_counter()
wt=[1,1,1]
names=list("abc")
certificate=[]
defs=[None]*3
gens=range(3)
B={1:list(gens)}
br={}

# Vectors are sparse dictionaries, with keys either global basis indices
# (finished layers) or local column indices (current layer).
def inc(z,v,k=1):
    for i,x in v.items():
        y=(z.get(i,0)+k*x)%5
        if y: z[i]=y
        else: z.pop(i,None)
    return z

def act(z,b):
    r={}
    for i,x in z.items(): inc(r,br[i,b],x)
    return r

def derive(i,j,g):
    return inc(act(br[i,j],g),act(br[i,g],j),-1)

def lists(total,count,low=0):
    # Nondecreasing tuples of indices with prescribed total weight.
    if count==1:
        for i in B.get(total,[]):
            if i>=low: yield (i,)
        return
    for d in range(wt[low],total//count+1):
        for i in B[d]:
            if i>=low:
                for rest in lists(total-d,count-1,i): yield (i,)+rest

@lru_cache(maxsize=100000)
def sym(i,js):
    if not js: return {i:1}
    r={}
    for k,j in enumerate(js):
        inc(r,act(sym(i,js[:k]+js[k+1:]),j))
    return r

def layer(n):
    rows=[]
    cols=[(i,g) for i in B[n-1] for g in gens]
    for k,c in enumerate(cols): br[c]={k:1}
    piv={}
    def impose(r,kind,*args):
        while r:
            k=max(r)
            if k not in piv:
                piv[k]=inc({},r,pow(r[k],-1,5))
                rows.append([kind]+[names[i] for i in args])
                break
            inc(r,piv[k],-r[k])

    if n==2: impose(dict(br[0,1]),'commute',0,1)
    # Expand [i,[v,g]] using Jacobi in order of increasing right weight.
    for d in range(2,n):
        for j in B[d]:
            v,g=defs[j]
            for i in B[n-d]: br[i,j]=derive(i,v,g)
    for d in range(1,n//2+1):
        for i in B[d]:
            for j in B[n-d]:
                if i<=j: impose(inc(dict(br[i,j]),br[j,i]),'skew',i,j)
    for d in range(1,(n-1)//2+1):
        for i in B[d]:
            for j in B[n-1-d]:
                if i<j:
                    for g in gens:
                        z=derive(i,j,g)
                        for k,x in br[j,g].items(): inc(z,br[i,k],-x)
                        impose(z,'jacobi',i,j,g)
    jac=len(cols)-len(piv)
    if n>=5:
        for word in lists(n,5):
            if len(piv)==len(cols): break
            if word[0]>=3: break
            impose(dict(sym(word[0],word[1:])), 'engel', *word)
        sym.cache_clear()
    B[n]=[]
    subst=[]
    for k,(i,g) in enumerate(cols):
        if k in piv:
            z={}
            for j,x in piv[k].items():
                if j!=k: inc(z,subst[j],-x)
            subst.append(z)
        else:
            B[n].append(len(wt))
            subst.append({len(wt):1})
            wt.append(n)
            names.append(names[i]+names[g])
            defs.append((i,g))
    for d in range(1,n):
        for i in B[d]:
            for j in B[n-d]:
                r={}
                for k,x in br[i,j].items(): inc(r,subst[k],x)
                br[i,j]=r
    certificate.append({'keep':[names[i] for i in B[n]],'rows':rows})
    print(n,len(cols),jac,len(B[n]),len(rows),flush=True)

if __name__=='__main__':
    print(sys.version.split()[0])
    print("degree columns before_engel kept identities")
    for n in range(2,14):
        layer(n)
    with open("certificate.json","w",encoding="ascii") as f:
        json.dump(certificate,f,indent=1)
        f.write("\n")
    print("seconds %.6f" % (perf_counter()-start))

