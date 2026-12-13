"""Independent integer-mask check of the full-star constructions, all connected atlas graphs n=3..7."""
import networkx as nx
from itertools import combinations

def sd_value(g,F):
    n=len(g); V=(1<<n)-1; es=list(g.edges()); F=set(map(frozenset,F)); rem=[e for e in es if frozenset(e) not in F]; f=[e for e in es if frozenset(e) in F]
    best=n+len(F)
    for t in range(1<<n):
        if any((t>>u&1) and (t>>v&1) for u,v in rem):continue
        covered=t; c=t.bit_count()
        for u,v in rem:
            if t>>u&1:covered|=1<<v
            if t>>v&1:covered|=1<<u
        for u,v in f:
            if not (t>>u&1 or t>>v&1):covered|=(1<<u)|(1<<v);c+=1
        if covered==V:best=min(best,c)
    return best

def stars(g,C):return {frozenset((v,w)) for v in C for w in g[v]}
def leaf(g,a):return next(w for w in g[a] if g.degree(w)==1)
def witness(g):
    d=dict(g.degree()); D=max(d.values()); i=sd_value(g,[]); E=list(g.edges()); non={v for v in g if d[v]>1}; sup={v for v in non if any(d[w]==1 for w in g[v])}; bare=non-sup
    if D==2:
        k=3*i-len(g)+1;return E[:k]
    for u,v,w in combinations(g,3):
        if g.has_edge(u,v) and g.has_edge(v,w) and g.has_edge(w,u):return stars(g,{u,v,w})
    if len(non)==1:return [next(iter(E))]
    for u,v in E:
        if u in sup and v in sup:return stars(g,{u})|{frozenset((v,leaf(g,v)))}
    for u,v in E:
        if u in bare and v in bare:
            a=next(w for w in g[u] if w!=v);b=next(w for w in g[v] if w!=u);return stars(g,(set(g[u])|set(g[v]))-{a,b})
    b=next(iter(bare));return stars(g,{b})|{frozenset((a,leaf(g,a))) for a in g[b]}
N=0
for g in nx.graph_atlas_g():
    if len(g)<3 or not nx.is_connected(g):continue
    F=witness(g); D=max(dict(g.degree()).values()); i=sd_value(g,[]); j=sd_value(g,F)
    assert j>i and len(F)<=2*D*D-4*D+3,(g.edges(),F,i,j)
    N+=1
print(f'PASS: {N} connected atlas graphs of order 3..7, exact constructed subdivision counts and quadratic bound')
