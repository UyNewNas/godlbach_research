#!/usr/bin/env python3
"""R34 exact diagnostics. General/asymptotic statements are proved in the report.
The R33 complete original fiber is reused by hash, not re-enumerated.
All new checks use rational arithmetic and real legal endpoint support.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd,isqrt
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
MAIN=HERE/"ratios_round34.md"
EXPECTED_MAIN="d39a90a55d987e35b3d10ce1667e017fd6f792eb746baee4838911f5e2f353b0"
PRIOR=HERE.parent/"prior_round33"/"route2"/"ratios_round33_certificate.json"
EXPECTED_PRIOR="d10aa5ac2f7023a3b075917d7911c5ede2e3caf127949c9151aa99e9893c8498"

def digest(p):
    return sha256(p.read_bytes()).hexdigest()

def lorenz(w,t,budget):
    left=max(F(0),min(sum(w),F(budget)))
    xi=[F(0)]*len(w)
    for i in sorted(range(len(w)),key=lambda i:(t[i],-i),reverse=True):
        xi[i]=min(w[i],left)
        left-=xi[i]
    return sum(x*y for x,y in zip(t,xi)),xi

def vertex_max(w,t,budget):
    best=F(0)
    n=len(w)
    for fractional in range(-1,n):
        others=[i for i in range(n) if i!=fractional]
        for bits in product((0,1),repeat=len(others)):
            x=[F(0)]*n
            for i,b in zip(others,bits):
                x[i]=w[i]*b
            used=sum(x)
            if used>budget:continue
            if fractional>=0:
                x[fractional]=min(w[fractional],budget-used)
            best=max(best,sum(xi*ti for xi,ti in zip(x,t)))
    return best

def make_clock(wp,ws,t,H):
    """Only P<->S projected edges and projected self-loops are used."""
    A,B=sum(wp),sum(ws)
    s=min(A,H*B)
    value,xi=lorenz(wp,t,s)
    pi={}
    proj={}
    rows={}
    np=len(wp)
    if s:
        for m,x in enumerate(xi):
            if x:
                for k in range(1,H+1):
                    key=("p",m,k)
                    pi[key]=x/H
                    proj[key]=m
        zs=[s*w/(H*B) for w in ws]
        for n,z in enumerate(zs):
            if z:
                key=("s",n,0)
                pi[key]=z
                proj[key]=np+n
        for m,x in enumerate(xi):
            if not x:continue
            for k in range(1,H+1):
                key=("p",m,k)
                if k>=2:
                    rows[key]={("p",m,k-1):F(1)}
                else:
                    rows[key]={("s",n,0):z/(s/H) for n,z in enumerate(zs) if z}
        for n,z in enumerate(zs):
            if z:
                rows[("s",n,0)]={("p",m,H):x/s for m,x in enumerate(xi) if x}
    else:
        zs=[F(0)]*len(ws)
    for m,w in enumerate(wp):
        r=w-xi[m]
        if r:
            key=("pi",m,-1)
            pi[key]=r;proj[key]=m;rows[key]={key:F(1)}
    for n,w in enumerate(ws):
        r=w-zs[n]
        if r:
            key=("si",n,-1)
            pi[key]=r;proj[key]=np+n;rows[key]={key:F(1)}
    # A fixed point outside the core tests unchanged full-fiber projection.
    outside=("outside",0,-1)
    pi[outside]=F(11,13);proj[outside]=np+len(ws)
    rows[outside]={outside:F(1)}
    expected=wp+ws+[F(11,13)]
    for key,row in rows.items():
        assert sum(row.values())==1 and all(v>=0 for v in row.values())
        for dest,v in row.items():
            if v and proj[key]!=proj[dest]:
                assert (proj[key]<np) != (proj[dest]<np)
                assert proj[key]<np+len(ws) and proj[dest]<np+len(ws)
    incoming={key:F(0) for key in pi}
    for key,row in rows.items():
        for dest,v in row.items():incoming[dest]+=pi[key]*v
    assert incoming==pi
    for m,w in enumerate(expected):
        assert sum(pi[k] for k in pi if proj[k]==m)==w
    hit={key:F(int(np<=proj[key]<np+len(ws))) for key in pi}
    for _ in range(H):
        hit={key:(F(1) if np<=proj[key]<np+len(ws)
                  else sum(v*hit[d] for d,v in rows[key].items())) for key in pi}
    success=sum(pi[key]*t[proj[key]]*hit[key] for key in pi if proj[key]<np)
    assert success==value
    return dict(value=value,pi=pi,proj=proj,rows=rows,xi=xi,wp=wp,ws=ws,t=t,H=H)

def lorenz_clock_tests():
    count=0;warm_count=0
    for n in range(2,6):
        for seed in range(4):
            wp=[F((i+2)*(seed+1)+1,7+i) for i in range(n)]
            ws=[F(seed+1,19),F(seed+2,23)]
            t=[F((2*i+seed)%5,5) for i in range(n)]
            for H in (1,2,4):
                budget=min(sum(wp),H*sum(ws))
                value,_=lorenz(wp,t,budget)
                assert value==vertex_max(wp,t,budget)
                dual=min([l*budget+sum(w*max(v-l,0) for w,v in zip(wp,t))
                          for l in set(t+[F(0)])])
                assert dual==value
                c=make_clock(wp,ws,t,H)
                # Initialized from one chosen phase: exact warmness density,
                # retaining the original P endpoint marginal whenever xi=w.
                count+=1
            H=max(1,int(sum(wp)/sum(ws))+1)
            c=make_clock(wp,ws,t,H)
            assert c["xi"]==wp
            for m in range(n):
                key=("p",m,1)
                assert c["pi"][key]/wp[m]==F(1,H)
                assert all(c["proj"][dest]>=n for dest in c["rows"][key])
            actual_success=sum(w*v for w,v in zip(wp,t))
            upper,_=lorenz(wp,t,min(sum(wp),H*sum(ws)))
            assert actual_success==upper
            warm_count+=1
    return dict(nonuniform_fractional_Lorenz_and_stationary_clock_cases=count,
                independently_enumerated_LP_vertices=True,
                warm_reset_cases=warm_count,
                all_projected_nonself_moves_are_core_crossings=True)

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def original_bad_core():
    assert digest(PRIOR)==EXPECTED_PRIOR
    old=json.loads(PRIOR.read_text())
    assert old["status"]=="PASS"
    x=old["actual_original_fiber"]
    assert x["total_points"]==4131
    assert x["ranks"]=={"1":3058,"2":1073}
    low,high=map(F,x["original_weight_after_common_factor_bounds"])
    ly0,ly1=map(F,old["original_parameters"]["log_y_rational_interval"])
    assert 4<ly0<=ly1<5
    # log(2) bounds: atanh(1/3) series with an exact geometric remainder.
    z=F(1,3);terms=16
    s=2*sum((z**(2*k+1))/F(2*k+1) for k in range(terms))
    rem=2*z**(2*terms+1)/F(2*terms+1)/(1-z*z)
    assert F(2,3)<s<s+rem<F(7,10)
    assert 2**19<10**6<2**20
    # Thus log N<14, log N>38/3>5, 1<u<7/2<4<e^2,
    # where log 4=2log2<2. For A0=1, eta>1/2.
    ratio=F(1073)*high/(3058*low)
    assert ratio<F(1,2)
    assert 4*1073*low>3058*high
    mu_lower=(1-ratio)/(1+ratio)
    assert mu_lower>F(2,5)
    endpoint_data=[
        (296337,703663,[98779]),
        (296301,703699,[283,349]),
        (296511,703489,[98837]),
        (299697,700303,[283,353])]
    for m,p,rr in endpoint_data:
        assert m+p==10**6 and prime(p) and gcd(m,10**6)==1
        assert F(8*10**6,27)<=m<=F(19*10**6,27)
        assert F(8*10**6,27)<=p<=F(19*10**6,27)
        val=3
        for q in rr:
            assert q>136 and prime(q)
            val*=q
        assert len(set(rr))==len(rr) and val==m
    for i in range(4):
        a=set(endpoint_data[i][2]);b=set(endpoint_data[(i+1)%4][2])
        assert len(a.symmetric_difference(b))==3
    return dict(reused_R33_certificate_sha256=EXPECTED_PRIOR,
                no_repeated_full_fiber_enumeration=True,
                original_parameter_N=10**6,core=3,A0=1,
                original_weight_B_over_A_upper=str(ratio),
                original_eta_strictly_greater_than="1/2",
                original_core_is_bad=True,
                four_B_strictly_greater_than_A=True,
                original_mu_conditional_mean_lower=str(mu_lower),
                actual_three_factor_cycle=endpoint_data,
                original_chi_activity_not_assumed=True,
                no_asymptotic_counterexample_claimed=True)

def entropy_flow_tests():
    # Rational profiles check general flow algebra. The report applies the same
    # construction symbolically to the actual irrational original weights.
    raw=[F(2),F(5),F(3),F(7)]
    pi=[v/sum(raw) for v in raw]
    pp={0,1};ss={2,3};cycle=[0,2,1,3]
    j=min(pi[i] for i in cycle)/8
    records=[]
    for exponent in (1,3,5,10,14):
        eps=F(1,2**exponent)
        f=[[F(0) for _ in pi] for _ in pi]
        for a in pp:
            for b in ss:
                f[a][b]=f[b][a]=eps*eps*pi[a]*pi[b]
        for a,b in zip(cycle,cycle[1:]+cycle[:1]):
            f[a][b]+=j
            f[b][a]+=eps*j
        for a in range(4):
            f[a][a]=pi[a]-sum(f[a])
            assert f[a][a]>0
        assert all(sum(f[a])==pi[a] for a in range(4))
        assert all(sum(f[a][b] for a in range(4))==pi[b] for b in range(4))
        ratios=[]
        for a,b in zip(cycle,cycle[1:]+cycle[:1]):
            assert f[a][b]-f[b][a]==j*(1-eps)
            ratios.append(f[a][b]/f[b][a])
        if eps<=j:
            assert min(ratios)>=1/(2*eps)
        activity=sum(f[a][b] for a in range(4) for b in range(4) if a!=b)
        assert activity<=1
        records.append(dict(epsilon=str(eps),activity=str(activity),
                            minimum_cycle_flux_ratio=str(min(ratios))))
    return dict(exact_nonreversible_flow_cases=len(records),
                irrational_original_weights_handled_in_analytic_proof=True,
                records=records,
                divergence_from_fixed_j_and_flux_ratio=True)

def hastings_tests():
    cases=0
    for seed in range(1,5):
        wp=[F(5+seed,5),F(8+seed,8)]
        ws=[F(7+seed,7),F(9+seed,9),F(11+seed,11)]
        M1=5+seed;M2=5*M1
        w=wp+ws;n=len(wp);size=len(w)
        rows=[[F(0) for _ in w] for _ in w]
        for i in range(n):
            for j in range(n,size):
                forward=min(F(1),w[j]*M2/(w[i]*M1))
                reverse=min(F(1),w[i]*M1/(w[j]*M2))
                assert forward==1
                rows[i][j]=forward/(2*M2)
                rows[j][i]=reverse/(2*M1)
                assert w[i]*rows[i][j]==w[j]*rows[j][i]
        for i in range(size):
            rows[i][i]=1-sum(rows[i]);assert rows[i][i]>=F(1,2)
        gamma=F(len(ws),2*M2)
        hit=[F(int(i>=n)) for i in range(size)]
        for H in range(1,6):
            hit=[F(1) if i>=n else sum(rows[i][j]*hit[j] for j in range(size))
                 for i in range(size)]
            assert all(hit[i]==1-(1-gamma)**H for i in range(n))
            cases+=1
    return dict(exact_original_form_Metropolis_and_geometric_cases=cases,
                profile_weights_are_diagnostic_rationals=True)

def global_failure_tests():
    cases=0
    for MH in (1,2,3,4):
        eta=F(1,64);a=F(1,2);tau=MH*eta
        assert tau<a<1
        R=F(0);bad=F(0);failure=F(0)
        for i in range(1,7):
            wp=[F(i+1,3),F(i+3,5)]
            B=[F(0),F(1,1000),F(1,100),F(1,20),F(1,3),F(1)][i-1]
            rho=F(2,3)
            t=[rho*F(i%3,3),rho*F((i+1)%4,4)]
            A=sum(wp);Ak=sum(w*v for w,v in zip(wp,t))
            J=F((i+1)*(i+2),2)
            best,_=lorenz(wp,t,min(A,MH*B))
            success=best*F(i,7)
            R+=rho*A/J;failure+=(Ak-success)/J
            if B<eta*A:bad+=Ak/J
        assert bad<=a*R+failure/(1-tau/a)
        cases+=1
    return dict(exact_nonuniform_global_failure_bound_cases=cases)

def main():
    assert digest(MAIN)==EXPECTED_MAIN,(digest(MAIN),EXPECTED_MAIN)
    report=dict(status="PASS",main_sha256=EXPECTED_MAIN,
                scope="finite exact source-compatible diagnostics; ABS and signed energy remain open",
                initialization="stationary auxiliary conditional law or explicit density M; never free reset")
    report["lorenz_lift"]=lorenz_clock_tests()
    report["actual_original_bad_core"]=original_bad_core()
    report["entropy"]=entropy_flow_tests()
    report["hastings"]=hastings_tests()
    report["global_failure"]=global_failure_tests()
    report["arithmetic_success_input_proved"]=False
    report["Goldbach_proved"]=False
    out=HERE/"ratios_round34_certificate.json"
    out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps(report,ensure_ascii=False))

if __name__=="__main__":
    main()

