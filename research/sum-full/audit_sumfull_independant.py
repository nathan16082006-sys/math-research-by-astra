"""Independent bounded checker for SumFull, conditional on its minimal-certificate shape lemma.
Construct all cyclic segment compositions without symmetry reduction and all tail
wirings by assigning pairs of open arc slots. Exact integer linear algebra; no
imports from the supplied archive. Usage: python audit_sumfull_independant.py 6 10
"""
from itertools import combinations, combinations_with_replacement
from math import gcd, lcm
from fractions import Fraction as Q
import sys

def shapes(n,d):
    m=n-d
    for r in range(1,d+1):
        for c in range(r,m+1):
            if c<m and r==1: continue
            for cuts in combinations(range(1,c),r-1):
                ends=tuple(x-1 for x in cuts+(c,))
                starts=(0,)+cuts
                base=[[-1,-1] for _ in range(m)]
                for i in range(c):
                    if i in ends:
                        j=ends.index(i);base[i][0]=starts[(j+1)%r]
                    else:base[i]=[i+1,i+1]
                pending=tuple((i,1) for i in ends)
                def extend(rows,slots,t):
                    if t==m:
                        rows=[a[:] for a in rows]
                        for k,(i,j) in enumerate(slots):rows[i][j]=m+k
                        yield tuple(tuple(sorted(a)) for a in rows);return
                    for a,b in combinations(range(len(slots)),2):
                        rows2=[x[:] for x in rows]
                        for k in (a,b):
                            i,j=slots[k];rows2[i][j]=t
                        rest=tuple(x for i,x in enumerate(slots) if i not in (a,b))
                        yield from extend(rows2,rest+((t,0),(t,1)),t+1)
                yield from ((r,row) for row in set(extend(base,pending,c)))

def null_forms(n,rows):
    M=[]
    for i,(a,b) in enumerate(rows):
        v=[Q(0)]*n;v[i]+=1;v[a]-=1;v[b]-=1;M.append(v)
    piv=[];k=0
    for j in range(n):
        h=next((i for i in range(k,len(M)) if M[i][j]),None)
        if h is None:continue
        M[k],M[h]=M[h],M[k]
        a=M[k][j];M[k]=[x/a for x in M[k]]
        for i in range(len(M)):
            if i!=k and M[i][j]:
                a=M[i][j];M[i]=[x-a*y for x,y in zip(M[i],M[k])]
        piv.append(j);k+=1
        if k==len(M):break
    free=[j for j in range(n) if j not in piv]
    F=[tuple(Q(i==j) for j in free) for i in range(n)]
    for i,j in enumerate(piv):F[j]=tuple(-M[i][h] for h in free)
    s=lcm(*(x.denominator for v in F for x in v))
    return tuple(tuple(int(x*s) for x in v) for v in F)

def canonical(v):
    g=gcd(*v)
    if not g:return v
    if next(x for x in v if x)<0:g=-g
    return tuple(x//g for x in v)

def solve(F,m,bound):
    dim=len(F[0]);n=len(F);zero=(0,)*dim
    vals=set(F)
    if len(vals)!=n or zero in vals or any(tuple(-x for x in v) in vals for v in F):return False
    # Reject identities of short zero sums already forced in this subspace.
    for k in range(3,bound):
        if any(all(sum(z)==0 for z in zip(*S)) for S in combinations(F,k)):return False
    constraints=[]
    for i in range(m,n):
        pairs=combinations_with_replacement([j for j in range(n) if j!=i],2)
        norms={canonical(tuple(x-y-z for x,y,z in zip(F[i],F[a],F[b]))) for a,b in pairs}
        if zero not in norms:constraints.append(norms)
    if not constraints:return True
    if dim==1:return False
    for a in min(constraints,key=len):
        p=next(j for j,x in enumerate(a) if x)
        G=tuple(tuple(v[j]*a[p]-v[p]*a[j] for j in range(dim) if j!=p) for v in F)
        if solve(G,m,bound):return True
    return False

if __name__=='__main__':
    lo,hi=map(int,sys.argv[1:] or [6,10])
    total=0
    for n in range(lo,hi+1):
        count=0
        for d in range(1,min(3,n-4)+1):
            for r,rows in shapes(n,d):
                count+=1
                F=null_forms(n,rows)
                if solve(F,n-d,max(4,n-3)):
                    raise AssertionError((n,d,r,rows,F))
        total+=count;print(n,count,'no survivor',flush=True)
    print('total',total,flush=True)
