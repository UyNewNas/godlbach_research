from fractions import Fraction as F
from math import isqrt
import json

def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]

def lattice(p,a,U,V):
    pts=[]
    for u in range(-U,U+1):
        v0=(a*u)%p
        for v in range(v0+((-V-v0+p-1)//p)*p,V+1,p):
            pts.append((u,v))
    if len(pts)==1:return len(pts),None
    s=min((max(F(abs(u),U),F(abs(v),V)),u,v) for u,v in pts if (u,v)!=(0,0))
    lam,u,v=s
    assert len(pts)<=1+2/lam+12*F(U*V,p)
    return len(pts),s

def run():
    cases=0
    for p in [11,29,101,211]:
        for a in range(1,p):
            for U,V in [(1,1),(3,7),(7,3),(p//3,p//4),(p+2,3)]:
                lattice(p,a,U,V); cases+=1
    # No-wrap short-vector lemma, including actual multi-prime exceptions.
    tests=0; multiple=0; max_ex=0
    for p in [1009,10007,100003]:
        for K,u_cap,v_cap in [(3,30,1),(5,100,1),(7,100,2),(11,200,2)]:
            if 8*K*K*u_cap*v_cap>=p:continue
            ls=[l for l in primes(2*K) if l>K]
            rs=set(range(1,min(p,251)))
            for ell in ls:
                for u in range(1,min(u_cap,8)+1):
                    rs.add(pow(ell*ell*u,-1,p))
            for r in sorted(rs):
                exc=[]
                for ell in ls:
                    a=r*ell*ell%p
                    _,s=lattice(p,a,u_cap,v_cap)
                    if s:exc.append((ell,s[1],s[2]))
                if exc:
                    ell0,u0,v0=exc[0];prod=1
                    for ell,u,v in exc[1:]:
                        assert v*ell0**2*u0==v0*ell**2*u
                        assert u0%(ell*ell)==0
                        prod*=ell*ell
                    assert abs(u0)%prod==0
                tests+=1; multiple+=len(exc)>1; max_ex=max(max_ex,len(exc))
    # Deliberate two-exception example: same rational direction, u_ell=other prime squared.
    p=1000003;r=pow(11**2*13**2,-1,p)
    assert (r*11**2*13**2)%p==1
    assert 8*10**2*169<p
    for ell,u in [(11,169),(13,121)]:
        assert r*ell**2*u%p==1
        _,s=lattice(p,r*ell**2%p,169,1)
        assert s and abs(s[1])==u and abs(s[2])==1
    assert 169%13**2==0 and 121%11**2==0
    # Exact endpoint exponent audit, not an inference from sampling.
    z0=F(1,400);split=F(1,50);z=F(4,25);delta=F(1,1000);sigma=F(1,200);eps=F(1,4000);P=F(13,20);b=F(27,40);H=F(13,40);target=b-H
    assert b-2*split<P and H+delta<P
    assert F(3,10)+delta+2*sigma+2*z<P
    assert -F(1,40)+delta+sigma<0
    small=[target+delta-z0,H+delta+split]
    middle=[z,target+delta-split,target-sigma,H+delta]
    saving=target-max(small+middle)-eps
    assert saving>F(1,1000)
    assert P-delta*(1001-1)-z0<-F(1,1000)
    e=max(F(15,32)-3*z/2,F(9,40));low=F(27,20)+e;identity=F(763,480)
    assert e==F(183,800) and low==F(1263,800) and low<identity<F(8,5)
    return {'status':'PASS_FINITE_DIAGNOSTICS_ONLY','lattice_cases':cases,'short_vector_cases':tests,'multi_exception_rows_in_grid':multiple,'max_exceptions_in_grid':max_ex,'constructed_multi_exception':True,'minimum_box_saving':str(saving),'row_exponent':str(e),'low_mode_exponent':str(low),'inherited_identity_exponent':str(identity),'margin':str(F(8,5)-identity)}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
