# Cycle 5 — Local criticality, compatible traces, simultaneous exchanges and fixed-reservoir barriers

Private candidate mathematics, 2026-12-01. No claim of historical priority, peer review or Lean certification. We do not solve the universal linear bound. Notation: G is finite simple connected, order >=3; i is the independent domination number; an i-set is a minimum independent dominating set; F_C is the union of complete stars at nonleaf generating centers C. We use the audited exact star-union equality certificate and A1–A4/B1–B3 from the supplied independent audit. In particular any equality i(G_F)=i(G) for F=F_C supplies an i-set I, X=C intersect I, Y=C-I, and one representative l_y outside C with N(l_y) intersect C={y} per y in Y, with K=X union {l_y:y in Y} jointly critical of size |C|. The i-set covers every F edge exactly once. For C4-free graphs, B1 says the entire externally redundant set R_I={a in I : no z outside I has N(z) intersect I={a}} is jointly critical; B2 says that exact equality is equivalent to X subset R_I, all y in Y saturated (N(y) subset I), and one representative l_y in R_I outside C satisfying the unique-center-neighbor condition per y. This does not identify different i-sets.

## 1. LC — Local critical rank, rather than global rank

For U subset V(G), define r(U)=max{|K|: K subset U, i(G-K)=i(G)-|K|}. In C4-free G,

    r(U)=max_{I an i-set} |R_I intersect U|.

Indeed B1 makes every subset of R_I critical: I-K is an IDS in G-K, and the general greedy extension inequality i(G-K)>=i(G)-|K| gives equality. Conversely a critical K extends any i-set of G-K to an i-set I by K; all deleted vertices were undominated, K is independent, and I-K dominates all outside I. Thus K subset R_I. No exchange between different i-sets is involved.

**LC.** Let W be a connected nonempty region of nonleaf vertices and let r=r(N[W]). If r<|W|, then

    sd_i(G) <= (r+1)Delta-r.

Choose a connected C subset W of size r+1 (grow a tree one vertex at a time). If its stars give equality, A3 supplies critical K subset N[C] subset N[W] of size r+1, contradiction. Star-union monotonicity then gives strict increase. Cost = sum_{v in C}d(v)-|E(G[C])| <= (r+1)Delta-r. This is valid without a girth condition. In particular, if delta>=2 and r(B_2(v))<=d(v), use W=N[v] and obtain the bound with r=r(B_2(v)); C can be v together with any r neighbors. Here B_t denotes the closed graph-distance ball. More generally use W=B_h(v) if r(B_{h+1}(v))<|B_h(v)|.

Unlike the earlier global rank theorem, large ranks far from W are irrelevant. A bounded local rank at one suitable region suffices for a linear bound. We have not proved such a bounded rank exists in all high-degree regular graphs.

## 2. SF — Exact star-of-centers trace families and local blocking numbers

Assume G bipartite, C4-free, delta>=2. Fix v. For each minimum I define S_I={y outside I:N(y) subset I}. The following two families retain only membership masks on N(v):

    L_v = { N(v) intersect R_I : I an i-set, v in S_I },
    T_v = { {a in N(v): a in S_I, |N(a) intersect R_I|>=2} : I an i-set, v in R_I }.

Empty families are allowed, as are empty member masks. For A subset N(v), set C={v} union A.

**SF (exact).** i(G_{F_C})=i(G) iff at least one of the following holds:

    (a) A is a proper subset of some L in L_v;
    (b) A is a subset of some T in T_v.

Proof. In orientation v outside I, all A are selected centers, so they are redundant; one redundant representative for v must be outside A. Conversely if A is a proper subset of N(v) intersect R_I for a saturated v, choose l in its difference. The other centers A lie in the same bipartition class as l, so l has only its center neighbor v. B2 applies. In orientation v in I, v must be redundant and all a in A saturated. Every a needs a redundant representative other than v. Conversely choose such a representative l_a for each a. All l_a lie in v's class and cannot belong to A; l_a cannot neighbor another a' in A since v,l_a would share two neighbors, producing a C4. Thus the unique-center-neighbor condition is automatic; representatives are distinct, and B2 applies. No statement about union/intersection of distinct minsets was used. QED.

Therefore the best obstruction of this shape is the smallest A outside both downward-closed families in (a),(b). Its exact cost is d(v)+sum_{a in A}(d(a)-1); for d-regular graphs this is d+(d-1)|A|. If T_v contains the whole N(v), this shape at v cannot work at all. No assertion that this case is impossible. In C4-free graphs (a) never allows A=N(v), by R1. For a saturated v, the size of an L is bounded by the local rank in N(v); for a selected v in R_I each distinct a in its T-mask requires a distinct redundant representative in B_2(v)-{v}, again by C4-freeness. This recovers the radius-two bound of LC but also allows smaller A that are excluded by all actual masks.

**LB (orientation-sensitive double stars).** For nonleaf adjacent u,v in a graph of minimum degree >=2, define L_v as above even without C4-freeness, and

    kappa(v;u) = min {|A| : u in A subset N(v),
                            A is not a proper subset of any L in L_v}.

The full N(v) is always an admissible A, so the minimum exists. Then

    sd_i(G) <= (Delta-1)(kappa(v;u)+kappa(u;v))+1.

Choose minimizing A_v,A_u and subdivide stars at C=A_v union A_u union {u,v}=A_v union A_u. This set is connected and has at most the sum of the two mask sizes. In an equality, the edge uv must have exactly one selected endpoint. If v is unselected, then it is saturated and all selected neighbors in A_v are redundant; it must also have a redundant representative outside C. Thus A_v is a proper subset of the corresponding L, impossible. The other orientation is symmetric. Necessity of these redundancy conditions uses the direct equality certificate with actual full centers and degree>=2 (cycle 4 section 3), not the large-girth converse. Cost follows by the connected-center count. This proves the bound, including graphs with triangles (overlap only helps). In particular kappa(v;u)<=max(1,max{|L|:L in L_v,u in L}), with empty maximum zero; choosing a smaller subset that excludes all actual masks can improve the global RL bound. If all L_v containing u have size<2, kappa(v;u)=1. The local mask families may be large; no bounded kappa theorem is claimed.

A useful further reduction: if an edge is individually certifiable in just one orientation, any larger equality containing its two endpoints must respect that orientation, since the normalized representatives for the larger center set remain available on restricting the center set (in C4-free graphs this is immediate from B2). Along a connected path of centers, memberships alternate. Opposite forced parity constraints from two edges on a short path give a strict witness even when every individual edge admits equality. This is a sufficient condition; not a claim that one always finds such a path.

## 3. VF — Variable vertices and frozen boundary constraints

Let P=intersection of all i-sets, D=(union of all i-sets)-P, Q=V(G)-(P union D). Thus P is always selected, Q is never selected, D is variable. Every vertex of D has a neighbor in D: choose an i-set omitting v and a selected neighbor; it cannot belong to P (some other i-set contains v), nor Q. Also no edge joins P to D.

Assume delta>=2. If Q contains an edge, the single star of either endpoint strictly increases i, since it is never selected and cannot be saturated. Every variable v with a neighbor in Q must be selected whenever it is a generating center in an equality. More generally a vertex that is saturated in no minimum IDS must be selected in such an equality; a vertex redundant in no minimum IDS must be unselected. A short center path joining forced statuses incompatible with its parity gives a strict witness. If a single vertex is subject to both contradictory conditions, its own star works. These rules follow from the exact equality certificate, independent of C4-freeness.

**VF1.** If D is nonempty and K is any connected component of G[D], then stars of all vertices in K strictly increase i, with cost at most (Delta-1)|K|+1. In equality, K contains an edge and hence some unselected center y. All its selected neighbors are variable (P cannot neighbor y) and lie in K. No moved representative outside the generating centers is available. Contradiction. The connected-center cost proves the bound. A small component suffices even if the global critical rank or the total number of i-sets is arbitrarily large.

**VF2.** If uv is an edge of G[D] and d_D is degree in G[D], then

    sd_i(G) <= (Delta-1)(d_D(u)+d_D(v))+1.

Use C=N_{G[D]}[u] union N_{G[D]}[v]. In equality at least one of u,v is unselected, and all its possible selected neighbors are in C; no representative is available. This is a local-degree refinement of VF1 and the full-neighborhood forcing construction. When all vertices are variable, it reduces to the usual degree bound, not a universal improvement. The hypotheses on nonleaf centers are important; delta>=2 ensures them.

## 4. CF — Exact factorization across disagreement components

This result applies to all graphs, without girth or degree assumptions. For any nonempty family of minimum IDSs, let P be its intersection and D its union minus P. Construct a dependency graph H on D with an edge between variable vertices when they are adjacent in G, or when both lie in N[z] for a vertex z not dominated by P (z outside N[P]). Let D_1,...,D_s be its components. A conservative alternative is the graph G^2[D], which may merge more components.

**CF1.** For any two family members I,J, the component counts |I intersect D_j| and |J intersect D_j| are equal. More generally, selecting independently for each j a projection I_j intersect D_j from any member I_j of the family gives

    I_mix = P union union_j (I_j intersect D_j),

which is a minimum IDS of G. It need not belong to the initial restricted family. When the family is all i-sets, it does belong, and the exact family factors as a Cartesian product of its projections.

Proof. P is independent and has no neighbor in D, since each D vertex appears with P in some i-set. No G-edge joins two different D_j. Thus the mixed set is independent. A vertex in N[P] is dominated. For z outside N[P], every family member dominates it with a vertex in N[z] intersect D; all such possible vertices lie in a single component by construction. The projection from that component therefore dominates z. This proves independence and domination for any mixture. Swapping one component from J into I gives a dominating independent set of size i+|J intersect D_j|-|I intersect D_j|, which cannot be smaller than i. Reverse the roles to get equality. Hence all mixtures have size i. QED.

For just two i-sets I,J, use P=I intersect J and D=I symmetric-difference J: every dependency component is balanced. This is an exact exchange theorem and not an unsupported Helly property. For an explicit nontrivial example, take p with two C6 petals sharing only p, and attach two further disjoint C6 blocks to p through connectors x_j, each joined to p and one vertex of its block. The graph has 25 vertices and min degree 2. If p is selected, each petal needs exactly one interior selection (its opposite vertex) and each attached block needs two; i<=7. If p is omitted, each petal needs at least two interior selections and each attached region at least two (a lone connector or lone cycle vertex cannot dominate the six cycle vertices); size>=8. Hence p is fixed selected, connectors omitted, and the two C6 blocks independently have three opposite-pair i-sets each. Exactly nine i-sets, two variable components of size six; the Cartesian product is nontrivial. The verifier also obtains i(G_F)=9 for the stars of either block. This illustrates the mechanism, not a hard regular example.

**CF2 (safe trace patching).** In a C4-free graph with nonleaf centers, B2's test on C depends only on I intersect B_3(C): saturation uses radius one, redundancy of centers radius two, redundancy of prospective moved neighbors radius three. If several such tests have separately feasible minimum IDSs and the variable vertices in their respective B_3(C) touch disjoint dependency components (for the family of all i-sets), CF1 produces one minimum IDS passing all the individual tests. To infer equality for the union of centers, also require pairwise graph distance between the center sets at least three, or explicitly check that all retained representatives avoid every other center and have exactly one neighbor in the entire union. The distance condition guarantees this, and B2 then applies to the union. Without this latter check, even a common i-set passing the individual tests need not certify the union (section 6 below).

This explains when compatibility is legitimate: components, or an explicit joint witness. Global number of minsets and global critical rank need not be controlled. In regular vertex-transitive graphs D may be all vertices and the dependency graph connected, so the factorization alone does not settle the residual class.

## 5. SE — Simultaneous one-side exchange and private-neighbor budgets

Let G be bipartite with parts A,B, I any IDS, and Q subset A-I. Put T=N(Q) intersect I (a subset of I intersect B), and define

    C_I(T)={z in A-I : N(z) intersect I subset T}.

Every outside vertex has a selected neighbor since I dominates. Q subset C_I(T). Then

    J=(I-T) union C_I(T)

is an IDS of exact size |I|-|T|+|C_I(T)|. Proof: all new vertices lie on A; they have no neighbor among surviving selected B vertices by definition. Every removed T vertex is adjacent to Q and hence dominated. Every originally unselected A vertex either is added or retains a selected B neighbor. Every originally unselected B vertex retains an old selected A neighbor. This covers all vertices, preserving independence. For I minimum,

    |C_I(T)| >= |T|.                                      (SE)

In fact the test over all Q is exact for exchanges preserving I intersect A as a subset: any IDS J with I intersect A subset J intersect A has B part equal to the complement of the neighborhood of its A part; if Q=(J intersect A)-I, the removed B vertices are exactly T, and the added A vertices are exactly C_I(T) by domination. Do not equate this to global optimality even if tested on both sides: on the path 1-0-5-4-3-2, I={1,2,4} has size 3, unique minimum IDS {0,3} has size 2, and neither of I's side selections is contained in the corresponding side selection of that minimum. Thus no improving one-side enlargement exists. This finite counterexample is verified.

For each b in I let p_I(b) count external private neighbors. Suppose now every q in Q has at least two selected neighbors and the incidence subgraph H=G[Q union T] is connected of diameter h, with girth(G)>h+2. No z in (A-I)-Q can have two neighbors in T: those neighbors have a path of length <=h within H avoiding z, which would form a cycle of length <=h+2. Consequently the closure C_I(T) consists exactly of Q and the distinct private neighbors of T. In particular

    sum_{b in T} p_I(b) >= |T|-|Q|.                       (SE-local)

If H is a tree, |T|=1+sum_{q in Q}(t_q-1), so the lower bound is 1+sum_{q in Q}(t_q-2). In a d-regular graph, for saturated Q with connected incidence graph and girth>2|Q|+2, H is a tree (each cycle would use <=|Q| A-vertices) and h<=2|Q|, yielding

    sum_{b in N(Q)} p_I(b) >= (d-2)|Q|+1.

All sums count each selected vertex only once, unlike summing B3 individually. In particular in girth >=8 two distinct saturated vertices q1,q2 sharing a selected neighbor a have exactly one common neighbor. Their incidence graph is a tree of diameter at most four, and

    sum_{b in N(q1) union N(q2)} p_I(b) >= d(q1)+d(q2)-3.

This is strictly stronger than the two individual B3 inequalities in some formal local patterns. For example d=4, each q has two redundant neighbors and two nonredundant neighbors, one shared a. If p_I(a)=2 and the two distinct other nonredundant neighbors each have p=1, both individual B3 inequalities are saturated at 3 and these counts respect the elementary degree capacities. The union has private count 4 < 5 required by SE-local, so such a local pattern is impossible in a minimum IDS. This is a constraint on a formal pair of local masks, not a claim that a graph realizing all other local constraints exists. It can prune disconnected/matching center choices where a nonredundant shared selected vertex is outside the chosen centers. For connected center paths whose shared selected vertices are already redundant, B3 may instead be stronger; no blanket dominance claim is made.

More generally use the exact closure test (SE) when the small incidence graph is disconnected or the girth margin fails. For any proposed ND certificate, its X and representatives are redundant (private count zero); combine SE-local with p_I(b)<=d(b)-|N(b) intersect Q| at the other selected neighbors when Q saturated. This produces explicit orientation-specific capacity exclusions. They remain necessary, not sufficient, for global optimality.

## 6. Two different compatibility failures, on the supplied 30-vertex circulant

Use the bipartite circulant with vertices x_j,y_j, j mod 15, and edges x_j y_(j+s) for s in {0,1,12}. This is the earlier cycle-4 graph, not a new graph family. Exact enumeration of maximal independent sets of G via complement cliques gives i=9, exactly 340 i-sets. The independent integer recurrence on each explicitly subdivided graph yields the following values. Write u=y0,v=x0,w=y12,z=x12.

| C | number of exact B2 certificate i-sets | i(G_F) | cost |
|---|---:|---:|---:|
| {u,v} | 2 | 9 | 5 |
| {v,w} | 2 | 9 | 5 |
| {u,v,w} | 0 | 10 | 7 |
| {w,z} | 2 | 9 | 5 |
| {u,v,w,z} | 0 | 11 | 9 |

For the first two edges there is exactly one common i-set,

    I={x5,x7,x13,y0,y1,y3,y9,y11,y12},
    R_I={y0,y12}.

It certifies both edges separately: for center v=x0 omitted, move the other redundant neighbor. In the union both are centers, so neither is available as representative. The alternative orientation at v has no common certificate. Thus even a common i-set passing two individual two-star tests does not certify their union. This directly motivates SF's proper containment and the representative condition in CF2.

The two matched edges uv and wz separately have two certificates each, but the families are disjoint. Their four centers induce the path u-v-w-z, all three edges of which individually admit equality. Its full-star union nevertheless gives i(G_F)=11. This is a second, distinct incompatibility mechanism (no common i-set at all). The explicit lists of all certificates are stored in new_checks.json. The graph already has a successful single edge of shift 1; these examples do not refute two-star existence.

## 7. RB+ — A quadratic barrier for fixed reservoirs, and a girth refinement

The supplied RB proof gives Omega(d^(3/2)). In its same hypotheses one can obtain a stronger bound. Let G be d-regular, C4-free, d>=3; W nonempty, G[W] has a perfect matching; R subset W is an independent exterior reservoir in the exact cycle-4 sense. Write N=|W|, O=V-W, B=W-R, R_1={r in R:|N(r) intersect O|=1}, a=|R_1|, b=|B|, s=d-1. A perfect matching and independence imply |R|<=N/2, so a<=b and b>=N/2.

**Key edge bound.** e(B,O)<=s a. For any exterior vertex z adjacent to w in B, reservoir representation of N_O(w) gives some r in R with z in N_O(r) subset N_O(w). Since r!=w, the C4-free property implies they have at most one common neighbor; therefore N_O(r)={z}, i.e. r in R_1. Each such exterior vertex z thus has at least one neighbor in R_1, and at most d-1 neighbors in B. There are at most a such exterior vertices. This proves the edge bound. It counts exterior edges, not merely distinct singleton types per w.

Consequently average internal degree on B is at least d-s a/b. Each R_1 vertex has internal degree s. Also

    sum_{w in W} d_{G[W]}(w) >= bd-sa+sa=bd>=Nd/2.       (RB-degree)

Thus G[W] has average degree at least d/2, a new necessary structural condition on every such reservoir region.

**RB+ (explicit bounds).** Put t=a/b in [0,1]. Since any pair of vertices of W has at most one common neighbor, count pairs of internal neighbors contributed by the distinct vertices of B and R_1. Convexity of x(x-1) and monotonicity for x>=1 (the lower bound d-st>=1) imply

    N(N-1) >= a s(s-1)+b(d-st)(d-st-1)
             = b[s^2(1-t+t^2)+s(1-2t)]
             = b[s^2(t-1/2-1/s)^2+3s^2/4-1]
             >= (N/2)(3s^2/4-1).

Hence

    N >= 3(d-1)^2/8 + 1/2.

If G is bipartite, W has equally sized sides by its perfect matching, and the internal neighbor pairs lie wholly in one of these sides. Replace the first upper bound N(N-1)=2 binom(N,2) by 4 binom(N/2,2)=N(N-2)/2. The same calculation gives the sharper

    N >= 3(d-1)^2/4 + 1.

Integer rounding (and even N) may be applied. These inequalities are in the same scope as RB, with an improved exponent, and use no enumeration. A quadratic order is possible for unbounded degrees at girth six by taking the whole incidence graph of a projective plane over a finite field as W (empty exterior, empty reservoir), so the quadratic exponent is the correct order in the broad girth-six class; this example is not a local linear certificate.

**RB-girth.** In addition suppose girth(G)>=2h, h>=3, and d>=5. Put k=ceil(d/4)>=2. By RB-degree, G[W] has at least Nd/4 edges; repeatedly deleting vertices of current degree <k cannot delete the whole graph, because each removal removes <=k-1<d/4 edges. Thus an induced subgraph of W of minimum degree >=k survives, and it has girth >=2h. Breadth-first expansion from the two ends of any edge, excluding that edge and expanding each side to depth h-1, produces disjoint trees: a collision yields a cycle of length at most 2h-1. Each branch has at least k-1 children until that depth. Therefore

    |W| >= 2 sum_{j=0}^{h-1} (ceil(d/4)-1)^j.

For fixed h this is Omega(d^(h-1)) as d grows. In particular girth >=8 forces a cubic-order obstruction to this specific fixed-reservoir/perfect-matching construction. A vertex-rooted BFS likewise gives 1+k sum_{j=0}^{h-1}(k-1)^j if girth>=2h+1. These elementary bounds do not assert that a small adaptive BR repair is impossible, that every W has large eta, or that sd_i has a superlinear lower bound. On the contrary, the goal is to abandon rigid fixed reservoirs in sparse high-degree graphs and use local trace/adaptive repair instead.

## 8. Scientific scope

LC, SF/LB, VF, CF, SE, and RB+ have written general proofs above. Sections 6 and the example in CF are exact finite witnesses; their verification is not a replacement for the general proofs. Searches for a regular bipartite C4-free graph in which every single edge's endpoint stars admit equality were negative in the tested samples (see README and RESEARCH_STATE); this is not a theorem. The universal linear bound remains open. No result claims compatibility of different minimum IDSs except where CF explicitly proves a valid splice, and no reservoir obstruction is interpreted as a subdivision-number lower bound.
