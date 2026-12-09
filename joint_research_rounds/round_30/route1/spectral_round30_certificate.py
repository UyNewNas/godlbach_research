#!/usr/bin/env python3
"""Exact finite algebra for the R30 one-sided interface and its stop conditions.

The analytic mother estimates and actual historical F,nu comparisons are not
inferred from these diagnostics. All acceptance computations are rational.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
EXPECTED_MAIN_SHA256 = 'b1b519a8f6c85531778a9dc477e176f1d3ae0c580ec5c7c3f271e61cdfbe3d5d'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def h1_inner(x,y):
    return sum(a*c+(a*d+b*c)/2+F(4,3)*b*d
               for (a,b),(c,d) in zip(x,y))


def project(x,u):
    if u is None:
        return x
    assert sum(t*t for t in u) == 1
    ua=sum(t*a for t,(a,b) in zip(u,x))
    ub=sum(t*b for t,(a,b) in zip(u,x))
    return [(a-t*ua,b-t*ub) for t,(a,b) in zip(u,x)]


def one_sided():
    tests=empty=noncommuting=0
    for roots,cut,u,seed,k,w in product(
        ((F(1,2),F(1),F(2)),(F(1),F(3),F(4))),
        (F(0),F(1,2),F(1),F(4),F(10),F(20)),
        (None,(F(1,3),F(2,3),F(2,3)),(F(2,7),F(3,7),F(6,7))),
        range(8),(F(1),F(2),F(3)),(F(1),F(2,3),F(3,2))):
        fs=[z*z for z in roots]
        keep=[f>cut for f in fs]
        m=sum(keep)
        tail=[(F((-1)**(i+seed)*(i+seed+1)),F(i+2,seed+1)) for i in range(3)]
        main=[(k*f*F((-1)**(i*seed),3),k*f*F((-1)**(i+seed),4)) for i,f in enumerate(fs)]
        assert all(abs(a)+abs(b)<=k*f and abs(b)<=k*f for (a,b),f in zip(main,fs))
        def normalized(x):
            return [(w*a/z,w*b/z) if yes else (F(0),F(0))
                    for (a,b),z,yes in zip(x,roots,keep)]
        ta=project(normalized(tail),u)
        ma=project(normalized(main),u)
        val=h1_inner(ta,ma)
        selected_tail=[x if yes else (F(0),F(0)) for x,yes in zip(tail,keep)]
        energy=h1_inner(selected_tail,selected_tail)
        if not m:
            assert val==energy==0
            empty+=1
            continue
        if u is None:
            c1=c2=F(0)
        else:
            c1=sum(abs(t)*z for t,z,yes in zip(u,roots,keep) if yes)
            c2=sum(t*t/f for t,f,yes in zip(u,fs,keep) if yes)
        # |pair|^2 <= 2 K^2 w^4 E (sqrt(m)+c1 sqrt(c2))^2.
        # Verify the only square root by an exact rational comparison.
        residual=val*val/(2*k*k*w**4*energy)-m-c1*c1*c2
        if residual>0:
            assert residual*residual <= 4*c1*c1*m*c2
        if u is not None:
            p_then_q=project(normalized(tail),u)
            allnorm=[(w*a/z,w*b/z) for (a,b),z in zip(tail,roots)]
            q_then_p=[x if yes else (F(0),F(0)) for x,yes in zip(project(allnorm,u),keep)]
            if p_then_q!=q_then_p:
                noncommuting+=1
        tests+=1
    assert noncommuting>0
    return dict(nonempty_exact_H1_tests=tests,empty_tests=empty,
                noncommuting_P_Q_cases=noncommuting,
                arithmetic="fractions.Fraction; radical bound checked by exact squaring only after its sign is known")


def inverse_mass_mode():
    tests=0
    for fs in ((F(1),F(4),F(9)),(F(1,4),F(1),F(16)),(F(6),F(60),F(600))):
        z=sum(1/f for f in fs)
        for y in (F(1,10),F(1),F(5),F(20),F(100)):
            selected=[f for f in fs if f>y]
            m=len(selected)
            kappa_sq=m*sum(1/(f*f) for f in selected)/(z*z)
            assert kappa_sq<=F(m,1)/(y*z)
            nlow=sum(f<=y for f in fs)
            if nlow>=m:
                assert kappa_sq<=1
            tests+=1
    # All rows are high, yet the actual infinity-to-2 cost can grow.
    counter=[]
    for m in (4,8,16):
        y=F(7)
        r=1000
        fs=[2*y]+[2*y*r*r]*(m-1)
        z=sum(1/f for f in fs)
        b_one=[1-F(m,1)/(f*z) for f in fs]
        a_lower_sq=sum(v*v for v in b_one)/m
        assert all(f>y for f in fs)
        assert a_lower_sq>F(m-1,2)
        counter.append(dict(m=m,all_rows_high=True,actual_L_squared_lower_bound=str(a_lower_sq)))
    return dict(exact_high_row_inequalities=tests,actual_cost_counterfamilies=counter)


def hard_kernel_obstruction():
    p,s=11,1
    beta=((1,12),(2,13))
    a1=((2,13),(3,14))
    a2=((5,16),(6,17))
    def det(c,d): return c[0]*d[1]-d[0]*c[1]
    def mask(a,b): return int(all(abs(det(c,d))>p*s for c in a for d in b))
    for a in (beta,a1,a2):
        assert det(*a)==-p
        assert all(d%p and (h-d)%p==0 for h,d in a)
    h=[mask(a1,beta),mask(a2,beta)]
    assert h==[0,1]
    z=[1,-1]
    assert sum(z)==0
    assert sum(x*y for x,y in zip(z,h))==-1
    # Schur multiplication of a 2x1 matrix by this column is an exact row projection.
    for x,y in product(range(-5,6),repeat=2):
        assert (h[0]*x)**2+(h[1]*y)**2 <= x*x+y*y
    assert h[1]==1  # norm exactly one; not merely <=1.
    return dict(prime=p,threshold=s,tail_atoms=[a1,a2],main_atom=beta,
                hard_column=h,aggregate_tail=0,masked_cross=-1,Schur_norm=1,rank=1,
                scope="Actual integer congruence geometry only; no claim of a true Lambda-mu asymptotic counterexample.")


def envelope_scaling():
    # Original same Q, weights and atoms; a common F rescaling changes the
    # rectangular pairing linearly in K, not quadratically.
    roots=[F(1),F(2),F(3)]
    u=(F(2,7),F(3,7),F(6,7))
    t=[(F(1),F(2)),(F(-2),F(1)),(F(3),F(-1))]
    m=[(F(-1),F(1)),(F(4),F(-2)),(F(2),F(1))]
    def pair(scale):
        a=project([(scale*x/r,scale*y/r) for (x,y),r in zip(t,roots)],u)
        b=project([(scale*x/r,scale*y/r) for (x,y),r in zip(m,roots)],u)
        return h1_inner(a,b)
    base=pair(F(1))
    assert base!=0
    out=[]
    for root_k in (F(1),F(2),F(3),F(5)):
        assert pair(root_k)==root_k**2*base
        out.append(str(root_k**2))
    return {"K_values":out,"linear_K_pairing_scaling":True}


def exponents():
    target=F(8,5)
    assert F(1,48)<F(1,40)
    assert F(123,80)+F(5,2)*F(1,48)==F(763,480)
    assert target-F(1,2)*F(1,48)==F(763,480)
    assert target-F(763,480)==F(1,96)
    good=bad=0
    for i,j in product(range(18),repeat=2):
        eta,chi=F(i,1000),F(j,1000)
        gate=eta+chi<F(1,80) and 6*eta+chi<F(1,16)
        low=2*eta
        high=F(1,40)-F(2,5)*(eta+chi)
        exists=(eta+chi<F(1,80) and low<high and high>0)
        assert gate==exists
        k=F(1,48)-chi/3
        powers=[eta+chi+F(127,80),eta+chi+F(123,80)+F(5,2)*k,eta+target-k/2]
        optimized=eta+max(F(127,80)+chi,F(763,480)+chi/6)
        assert max(powers)==optimized
        if gate:
            assert 0<k<F(1,40) and max(powers)<target
            assert eta+F(61,40)<target
            assert eta+target-k<target
            assert eta+F(19,20)<target
            good+=1
        else:
            assert max(powers)>=target
            bad+=1
    return dict(local_QI_exponent="763/480",margin="1/96",admitted_grid_points=good,
                rejected_grid_points=bad,exact_gate=["eta+chi<1/80","6eta+chi<1/16"])


def frozen_sources():
    r29=HERE.parent/'prior_round29'/'route1'/'spectral_round29.md'
    r28=HERE.parent/'prior_round29'/'prior_round28'/'route1'/'spectral_round28.md'
    assert sha(r29)=='70f967acaa74941559dbb1f703ecb8b7fa3a27a20995c46898589cbe952364b6'
    assert sha(r28)=='7768aa2711c3b3f00cbfb919148c1a111de0af3ae2b3fad873317a028035762d'
    return {'R29_sha256':sha(r29),'R28_sha256':sha(r28)}


def main():
    assert sha(HERE/'spectral_round30.md') == EXPECTED_MAIN_SHA256, 'Reviewed main file changed; re-review is required.'
    out={'status':'PASS','one_sided':one_sided(),'original_low_mode':inverse_mass_mode(),
         'kernel_obstruction':hard_kernel_obstruction(),'envelope_comparison':envelope_scaling(),
         'exponents':exponents(),'frozen_sources':frozen_sources(),
         'main_sha256':sha(HERE/'spectral_round30.md'),'certificate_sha256':sha(Path(__file__)),
         'limitations':['No actual arithmetic envelope balance is inferred from the finite examples.',
                        'No main-side mother estimate or arbitrary Schur-factor admission is assumed.',
                        'K_X, L_X, actual nu and remaining source components are not certified here.',
                        'Goldbach and the conductor moment remain unproved.']}
    (HERE/'spectral_round30_certificate.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:out[k] for k in ('status','one_sided','exponents','main_sha256')},ensure_ascii=False,indent=2))


if __name__=='__main__': main()
