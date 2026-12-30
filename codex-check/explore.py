from time import perf_counter
from itertools import combinations_with_replacement
from functools import lru_cache
import sys

start=perf_counter()
wt=[1,1,1]
deg=[(1,0,0),(0,1,0),(0,0,1)]
defs=[None]*3
gens=range(3)
B={1:list(gens)}
br={}
def add(x,y):
    return (x[0]+y[0],x[1]+y[1],x[2]+y[2])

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
    cols=[(i,g) for i in B[n-1] for g in gens]
    for k,c in enumerate(cols): br[c]={k:1}
    piv={}
    def impose(r):
        while r:
            k=max(r)
            if k not in piv:
                piv[k]=inc({},r,pow(r[k],-1,5))
                break
            inc(r,piv[k],-r[k])

    if n==2: impose(dict(br[0,1]))
    for d in range(2,n):
        for j in B[d]:
            v,g=defs[j]
            for i in B[n-d]: br[i,j]=derive(i,v,g)
    for d in range(1,n//2+1):
        for i in B[d]:
            for j in B[n-d]:
                if i<=j: impose(inc(dict(br[i,j]),br[j,i]))
    for d in range(1,(n-1)//2+1):
        for i in B[d]:
            for j in B[n-1-d]:
                if i<j:
                    for g in gens:
                        z=derive(i,j,g)
                        for k,x in br[j,g].items(): inc(z,br[i,k],-x)
                        impose(z)
    jac=len(cols)-len(piv)
    if n>=5:
        for word in lists(n,5):
            if len(piv)==len(cols): break
            if word[0]>=3: break
            impose(dict(sym(word[0],word[1:])))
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
            deg.append(add(deg[i],deg[g]))
            defs.append((i,g))
    for d in range(1,n):
        for i in B[d]:
            for j in B[n-d]:
                r={}
                for k,x in br[i,j].items(): inc(r,subst[k],x)
                br[i,j]=r
    from collections import Counter
    print(n,jac,len(B[n]),dict(sorted(Counter(deg[i] for i in B[n] if deg[i][0]%4==deg[i][1]%4==0 and deg[i][2]%4==1).items())),round(perf_counter()-start,3),flush=True)
if __name__=='__main__':
    for n in range(2,21):
        layer(n)
        if not B[n]:break

