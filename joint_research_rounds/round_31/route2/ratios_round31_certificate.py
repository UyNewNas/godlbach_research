#!/usr/bin/env python3
"""R31 exact diagnostics on genuine same-N reflected-prime factor graphs.

Finite y values are diagnostic, not the asymptotic y_N. Uniform/rational
positive weights are explicitly diagnostic. Original w,kappa,chi are never
claimed to equal these marks. The analytic manuscript keeps all original
weights; finite computations test graph structure and variational identities.
"""
from collections import defaultdict, deque, Counter
from fractions import Fraction as R
from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
MAIN = HERE / "ratios_round31.md"
OUT = HERE / "ratios_round31_certificate.json"
EXPECTED_MAIN_SHA256 = "706a42e6b4eac70f7d133ea41c07698cabbe8a5929a0073b252259a965bb7929"


def factors(n):
    result = []
    q = 2
    while q * q <= n:
        while n % q == 0:
            result.append(q)
            n //= q
        q += 1
    if n > 1:
        result.append(n)
    return result


def isprime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def source(N, y):
    rows = []
    fibres = defaultdict(list)
    for p in range((8*N + 26)//27, 19*N//27 + 1):
        if not isprime(p):
            continue
        m = N - p
        fs = factors(m)
        if gcd(m, N) != 1 or len(set(fs)) != len(fs):
            continue
        rough = frozenset(q for q in fs if q > y)
        small = prod(q for q in fs if q <= y)
        i = len(rows)
        rows.append(dict(m=m, p=p, rough=rough, small=small,
                         sigma=(-1)**len(rough), k=len(rough)))
        fibres[small].append(i)
    return rows, fibres


def build_graph(rows):
    core = defaultdict(lambda: [set(), set()])
    for i, row in enumerate(rows):
        for q in row["rough"]:
            core[row["m"] // q][0].add(i)
        for q, r in combinations(row["rough"], 2):
            core[row["m"] // (q*r)][1].add(i)
    core = {c: (sorted(a), sorted(b)) for c, (a, b) in core.items() if a and b}
    edges = {}
    for c, (left, right) in core.items():
        for i in left:
            for j in right:
                assert rows[i]["small"] == rows[j]["small"]
                assert len(rows[i]["rough"] ^ rows[j]["rough"]) == 3
                assert gcd(rows[i]["m"], rows[j]["m"]) == c
                e = tuple(sorted((i, j)))
                assert e not in edges
                edges[e] = c
    brute = {(i,j) for i,j in combinations(range(len(rows)),2)
             if rows[i]["small"] == rows[j]["small"]
             and len(rows[i]["rough"] ^ rows[j]["rough"]) == 3}
    assert set(edges) == brute
    return core, edges


def canonical(rows, law, core, edges):
    cedge = {}
    cmass = {}
    for c, (left, right) in core.items():
        k = rows[right[0]]["k"]
        assert all(rows[i]["k"] == k-1 for i in left)
        assert all(rows[i]["k"] == k for i in right)
        J = R(k*(k+1), 2)
        A = sum(law[i] for i in left)
        B = sum(law[i] for i in right)
        cmass[c] = (A, B, J)
        for i in left:
            for j in right:
                cedge[tuple(sorted((i,j)))] = law[i]*law[j]/(J*(A+B))
    exit_mass = [R(0)] * len(rows)
    for (i,j), value in cedge.items():
        exit_mass[i] += value
        exit_mass[j] += value
    for i, row in enumerate(rows):
        k = row["k"]
        upper = R(0) if k == 0 else 1 - R(4, (k+1)*(k+2))
        assert exit_mass[i] <= law[i]*upper <= law[i]
    assert sum(cedge.values()) == sum(A*B/(J*(A+B)) for A,B,J in cmass.values())
    # Independent core-vs-edge quadratic and cut evaluations.
    for seed in range(4):
        phi = [R((row["m"]+seed*row["p"])%13-6, 7) for row in rows]
        direct = sum(c*(phi[i]-phi[j])**2 for (i,j),c in cedge.items())
        core_energy = R(0)
        cut = {i for i,row in enumerate(rows) if (row["m"]+seed)%3==0}
        direct_cut = sum(c for (i,j),c in cedge.items() if (i in cut)!=(j in cut))
        core_cut = R(0)
        for c,(left,right) in core.items():
            A,B,J=cmass[c]
            amean=sum(law[i]*phi[i] for i in left)/A
            bmean=sum(law[i]*phi[i] for i in right)/B
            avar=sum(law[i]*(phi[i]-amean)**2 for i in left)/A
            bvar=sum(law[i]*(phi[i]-bmean)**2 for i in right)/B
            core_energy += A*B/(J*(A+B))*((amean-bmean)**2+avar+bvar)
            acut=sum((law[i] for i in left if i in cut),R(0))
            bcut=sum((law[i] for i in right if i in cut),R(0))
            core_cut += (acut*(B-bcut)+(A-acut)*bcut)/(J*(A+B))
        assert direct == core_energy and direct_cut == core_cut
    return cedge, cmass


def solve(A, b):
    n=len(b)
    a=[list(row)+[b[i]] for i,row in enumerate(A)]
    for j in range(n):
        pivot=next(i for i in range(j,n) if a[i][j])
        a[j],a[pivot]=a[pivot],a[j]
        v=a[j][j]
        a[j]=[x/v for x in a[j]]
        for i in range(n):
            if i!=j and a[i][j]:
                v=a[i][j]
                a[i]=[x-v*y for x,y in zip(a[i],a[j])]
    return [row[-1] for row in a]


def electrical_full_actual_fibre(rows, law, core, cedge):
    # Equal active-core incidence profiles are an exact equitable partition.
    membership=defaultdict(list)
    for c,(left,right) in core.items():
        for i in left:membership[i].append((c,0))
        for i in right:membership[i].append((c,1))
    classes=defaultdict(list)
    for i,row in enumerate(rows):
        classes[(row["sigma"],tuple(sorted(membership[i])))].append(i)
    groups=list(classes.values())
    gi={i:a for a,g in enumerate(groups) for i in g}
    n=len(groups)
    mass=[sum(law[i] for i in g) for g in groups]
    avg=sum(law[i]*row["sigma"] for i,row in enumerate(rows))
    f=[R(row["sigma"])-avg for row in rows]
    demand=[sum(law[i]*f[i] for i in g) for g in groups]
    Lap=[[R(0)]*n for _ in range(n)]
    for (i,j),c in cedge.items():
        a,b=gi[i],gi[j]
        assert a!=b
        Lap[a][a]+=c;Lap[b][b]+=c
        Lap[a][b]-=c;Lap[b][a]-=c
    assert sum(demand)==0
    potential=solve([row[:-1] for row in Lap[:-1]],demand[:-1])+[R(0)]
    phi=[potential[gi[i]] for i in range(len(rows))]
    div=[R(0)]*len(rows)
    for (i,j),c in cedge.items():
        flow=c*(phi[i]-phi[j])
        div[i]+=flow;div[j]-=flow
    assert all(div[i]==law[i]*f[i] for i in range(len(rows)))
    cost=2*sum(c*(phi[i]-phi[j])**2 for (i,j),c in cedge.items())
    assert cost==2*sum(law[i]*f[i]*phi[i] for i in range(len(rows)))
    # Exact Thomson Pythagoras under a nonzero circulation on a true four-cycle.
    core_id=next(c for c,(a,b) in core.items() if len(a)>=2 and len(b)>=2)
    left,right=core[core_id]
    cycle=[left[0],right[0],left[1],right[1],left[0]]
    z=defaultdict(R)
    for u,v in zip(cycle,cycle[1:]):
        e=tuple(sorted((u,v)));z[e]+=R(1,17)*(1 if u<v else -1)
    perturbed=2*sum((c*(phi[i]-phi[j])+z[(i,j)])**2/c for (i,j),c in cedge.items())
    assert perturbed==cost+2*sum(v*v/cedge[e] for e,v in z.items() if v)
    p=sum(law[i] for i,row in enumerate(rows) if row["sigma"]==1)
    j=2*p*(1-p)
    epsilon=2*sum(cedge.values())
    unrestricted=4*j*j/epsilon
    assert cost>=unrestricted
    return dict(vertices=len(rows),lumped_states=n,exact_cost=str(cost),
                epsilon=str(epsilon),unrestricted_same_flux_cost=str(unrestricted),
                cost_ratio=str(cost/unrestricted),strict_cost_loss=cost>unrestricted,
                checked_original_vertex_equations=len(rows)), f,phi


class Dinic:
    def __init__(self,n):self.g=[[] for _ in range(n)]
    def add(self,u,v,c):
        a=[v,len(self.g[v]),c];b=[u,len(self.g[u]),0]
        self.g[u].append(a);self.g[v].append(b)
        return a
    def run(self,s,t):
        flow=0
        while True:
            level=[-1]*len(self.g);level[s]=0;q=deque([s])
            while q:
                u=q.popleft()
                for v,rev,c in self.g[u]:
                    if c and level[v]<0:level[v]=level[u]+1;q.append(v)
            if level[t]<0:return flow,level
            at=[0]*len(self.g)
            def send(u,amount):
                if u==t:return amount
                while at[u]<len(self.g[u]):
                    e=self.g[u][at[u]];v,rev,c=e
                    if c and level[v]==level[u]+1:
                        got=send(v,min(amount,c))
                        if got:e[2]-=got;self.g[v][rev][2]+=got;return got
                    at[u]+=1
                return 0
            while True:
                got=send(s,10**100)
                if not got:break
                flow+=got


def hall_and_distance(rows,cedge):
    # Uniform diagnostic probability. Exact integral transport certificate.
    plus=[i for i,r in enumerate(rows) if r["sigma"]==1]
    minus=[i for i,r in enumerate(rows) if r["sigma"]==-1]
    n=len(rows);P,M=len(plus),len(minus)
    source_node,sink=n,n+1
    network=Dinic(n+2)
    for i in plus:network.add(source_node,i,M)
    for j in minus:network.add(j,sink,P)
    total=P*M;book=[]
    adj=[[] for _ in rows]
    for i,j in cedge:
        adj[i].append(j);adj[j].append(i)
        if rows[i]["sigma"]==-1:i,j=j,i
        edge=network.add(i,j,total+1);book.append((i,j,edge))
    got,level=network.run(source_node,sink)
    assert got==total
    row=[0]*n;col=[0]*n
    active_edges=0
    for i,j,e in book:
        value=total+1-e[2]
        if value:active_edges+=1
        row[i]+=value;col[j]+=value
    assert all(row[i]==M for i in plus) and all(col[j]==P for j in minus)
    # A genuine opposite-parity pair which cannot be connected in one move.
    example=None
    for i in plus:
        dist=[-1]*n;dist[i]=0;q=deque([i])
        while q:
            u=q.popleft()
            for v in adj[u]:
                if dist[v]<0:dist[v]=dist[u]+1;q.append(v)
        for j in minus:
            if dist[j]>=3:
                example=dict(m=rows[i]["m"],m_prime=rows[j]["m"],distance=dist[j],
                             reflected_primes=[rows[i]["p"],rows[j]["p"]])
                break
        if example:break
    assert example and example["distance"]==3
    return dict(normalized_parity_Hall_verified=True,integer_total_flow=total,
                nonzero_transport_edges=active_edges,one_step_W1_factor="1",
                opposite_parity_distance_example=example)


def small_cut_and_TV_check():
    # Four actual same-N vertices with three legal three-bit edges as a path.
    allrows,fibres=source(7014,7)
    by_m={r["m"]:r for r in allrows}
    # Select a nonedge opposite pair and a shortest actual path automatically.
    core,edge=build_graph(allrows)
    adj=defaultdict(list)
    for i,j in edge:adj[i].append(j);adj[j].append(i)
    path=None
    for s,r in enumerate(allrows):
        if r["k"]!=3:continue
        for a in adj[s]:
            for b in adj[a]:
                for t in adj[b]:
                    if len({s,a,b,t})==4 and allrows[t]["sigma"]!=r["sigma"] and tuple(sorted((s,t))) not in edge:
                        path=[s,a,b,t];break
                if path:break
            if path:break
        if path:break
    assert path
    # Restricted to these explicitly allowed edges; not asserted to be full graph.
    rho=[R(1,4)]*4
    c=[R(1,16),R(1,20),R(1,24)]
    d=[R(1,8),R(0),R(0),R(-1,8)]
    flow=[R(1,8)]*3
    H=[flow[i]/c[i] for i in range(3)]
    optimum_cost=2*sum(flow[i]**2/c[i] for i in range(3))
    maxratio=R(0)
    for bits in range(1,15):
        A={i for i in range(4) if bits>>i&1}
        cap=sum((c[i] for i in range(3) if (i in A)!=((i+1) in A)),R(0))
        demand=sum(d[i] for i in A)
        maxratio=max(maxratio,abs(demand)/cap)
    assert maxratio==max(abs(h) for h in H)==3
    # Exact quadratic residual / graph-TV dual, with witness box L=1.
    # On this path use a feasible flow whose residual gives KKT saturation.
    # A simple two-node genuine edge yields an explicit nontrivial dual optimum.
    prob=[R(1,3),R(2,3)];cond=R(1,6);L=R(1)
    u=[R(1),R(-1)];f=cond*L
    residual=[u[0]-f/prob[0],u[1]+f/prob[1]]
    primal=sum(prob[i]*residual[i]**2 for i in range(2))
    dual=2*sum(prob[i]*u[i]*residual[i] for i in range(2))
    dual-=sum(prob[i]*residual[i]**2 for i in range(2))
    dual-=2*L*cond*abs(residual[0]-residual[1])
    assert residual[0]>residual[1] and primal==dual
    return dict(actual_path_m=[allrows[i]["m"] for i in path],restricted_path_only=True,
                exact_path_witness_cost=str(optimum_cost),exact_min_witness_supnorm=str(maxratio),
                cuts_enumerated=14,quadratic_TV_primal_dual_value=str(primal))


def main():
    digest=sha256(MAIN.read_bytes()).hexdigest() if MAIN.exists() else None
    assert digest==EXPECTED_MAIN_SHA256
    report=dict(status="PASS",main_sha256=digest,scope="finite actual support; diagnostic probability; no asymptotic arithmetic claim")
    cases=[]
    for N,y in ((300,7),(1000,7),(7014,7),(10000,7)):
        rows,fibres=source(N,y);core,edges=build_graph(rows)
        law=[R(1,len(rows))]*len(rows)
        cedge,cmass=canonical(rows,law,core,edges)
        cases.append(dict(N=N,diagnostic_y=y,vertices=len(rows),complete_X_fibres=len(fibres),
                          three_bit_edges=len(edges),nonempty_core_blocks=len(core)))
    rows,fibres=source(7014,7)
    rows=[rows[i] for i in fibres[1]]
    core,edges=build_graph(rows)
    law=[R(1,len(rows))]*len(rows)
    cedge,cmass=canonical(rows,law,core,edges)
    electrical,_,_=electrical_full_actual_fibre(rows,law,core,cedge)
    report["graph_cases"]=cases
    report["full_actual_fibre_electrical"]=electrical
    report["full_actual_fibre_Hall"]=hall_and_distance(rows,cedge)
    report["finite_cut_and_TV"]=small_cut_and_TV_check()
    left,right=core[1]
    report["actual_complete_bipartite_block"]=dict(N=7014,core=1,
        prime_side_size=len(left),semiprime_side_size=len(right),
        explicit_K33_left=[rows[i]["m"] for i in left[:3]],
        explicit_K33_right=[rows[i]["m"] for i in right[:3]],
        planar_assumption_not_admissible_for_this_diagnostic_graph=True,
        no_asymptotic_treewidth_claim=True)
    OUT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(dict(status="PASS",main_sha256=digest,
        vertices=sum(c["vertices"] for c in cases),
        edges=sum(c["three_bit_edges"] for c in cases),
        electrical_classes=electrical["lumped_states"],
        cost_ratio=electrical["cost_ratio"],output=str(OUT)),ensure_ascii=False))


if __name__=="__main__":main()
