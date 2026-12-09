#!/usr/bin/env python3
"""Finite regression for R26. Not a proof of asymptotic bounds or Goldbach."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import itertools
import json
import math
import mpmath as mp
import numpy as np

OUT = Path(__file__).resolve().parent
mp.mp.dps = 48
I = 1j

def e(t):
    return mp.exp(2 * mp.pi * 1j * t)

def shifted_gaussian_T(j, delta, m, n, X, tau, xi):
    N = X * tau
    c1, c2 = mp.mpf('0.33'), mp.mpf('0.41')
    shift_sum = xi[0] + xi[1]
    diff = c1+c2-(j+shift_sum*X)/N
    omega = N*delta/(m*n)
    phase = delta*(N*(c1-c2)+j+(xi[1]-xi[0])*X)/(2*m*n)
    value = N/(m*n*mp.sqrt(2))*mp.exp(-mp.pi*(diff**2+omega**2)/2)
    value *= e(phase-mp.mpf(j*delta*pow(m,-1,n))/n)
    ddiff = (j+shift_sum*X)*X/N**2
    derivative = value*(1/tau-mp.pi*diff*ddiff-mp.pi*omega**2/tau
                        +2*mp.pi*1j*delta*X*(c1-c2)/(2*m*n))
    return value, derivative

def direct_gaussian_row(p, r, delta, m, n, X, tau, xi):
    # Genuine denominator pattern m=5^2*11, n=7*41; their Möbius signs are +,-.
    N = X*tau
    h0 = (p*delta*pow(n,-1,m)) % m
    t0 = (r-h0*pow(m,-1,p)) % p
    hbase = h0+m*t0
    center = int(mp.nint(-mp.mpf(hbase)/(p*m)))
    value = mp.mpc(0)
    derivative = mp.mpc(0)
    c1,c2=mp.mpf('0.33'),mp.mpf('0.41')
    for k in range(center-3,center+4):
        h1=hbase+p*m*k
        h2=(h1*n-p*delta)//m
        assert h1*n-h2*m==p*delta
        assert (h1-r*m)%p==0 and (h2-r*n)%p==0
        w1=N*h1/(p*m)
        w2=N*h2/(p*n)
        term=N*N/(p*m*n)*mp.exp(-mp.pi*(w1*w1+w2*w2))
        term*=e(c1*w1+c2*w2-xi[0]*X*h1/(p*m)-xi[1]*X*h2/(p*n))
        value+=term
        derivative+=term*(2/tau-2*mp.pi*(w1*w1+w2*w2)/tau
                           +2*mp.pi*1j*(c1*w1+c2*w2)/tau)
    return value,derivative

def poisson_regression():
    m,n=275,287
    assert math.gcd(m,n)==1
    X=mp.mpf(28)
    tau=mp.mpf('1.125')
    shifts=[(mp.mpf(0),mp.mpf(0)),(mp.mpf('0.375'),mp.mpf('0.375')),
            (mp.mpf('2.5'),mp.mpf('-1.1'))]
    count=0
    max_error=max_derivative=mp.mpf(0)
    for delta in [1,2]:
        for xi in shifts:
            # For these small Gaussian regressions, this truncation is far past 40 digits.
            vals=[shifted_gaussian_T(j,delta,m,n,X,tau,xi) for j in range(-700,701)]
            for p in [13,17,19]:
                for r in [1,p-1]:
                    c=mp.fsum(v[0]*e(mp.mpf(j)*r/p) for j,v in zip(range(-700,701),vals))/p
                    dc=mp.fsum(v[1]*e(mp.mpf(j)*r/p) for j,v in zip(range(-700,701),vals))/p
                    direct,ddirect=direct_gaussian_row(p,r,delta,m,n,X,tau,xi)
                    max_error=max(max_error,abs(c-direct))
                    max_derivative=max(max_derivative,abs(dc-ddirect))
                    count+=1
    assert max_error < mp.mpf('1e-35'), str(max_error)
    assert max_derivative < mp.mpf('1e-35'), str(max_derivative)
    return count,str(max_error),str(max_derivative)

def finite_field_regression():
    checks=0
    spectral=[]
    for q in [3,5,7,11]:
        points=[(a,b) for a in range(q) for b in range(q) if a or b]
        size=len(points)
        det=np.array([[(x[0]*y[1]-x[1]*y[0])%q for y in points] for x in points],dtype=np.int64)
        J=np.ones((size,size),dtype=np.int64)
        C=(det==0).astype(np.int64)
        for t in range(1,q):
            K=(det==t).astype(np.int64)
            expected=q*np.eye(size,dtype=np.int64)+J-C
            assert np.array_equal(K@K.T,expected)
            checks+=size*size
        centered=(det==1).astype(float)-q/(q*q-1)*np.ones((size,size))
        norm=float(np.linalg.svd(centered,compute_uv=False)[0])
        assert abs(norm-math.sqrt(q)) < 1e-10
        spectral.append({'q':q,'centered_operator_norm':norm,'expected':math.sqrt(q)})
    return checks,spectral

def injection_regression():
    count=0
    for p in [5,7,11]:
        for r in range(1,p):
            vec=[]
            for h in range(-13,14):
                for D in range(1,24):
                    if math.gcd(h,D)==1 and D%p and (h-r*D)%p==0:
                        vec.append(((h-r*D)//p,D))
            bound=max([abs(a[0]*b[1]-a[1]*b[0]) for a in vec for b in vec]+[1])
            q=2*bound+1
            while any(q%d==0 for d in range(2,math.isqrt(q)+1)):
                q+=1
            images=[(a%q,b%q) for a,b in vec]
            assert len(set(images))==len(images)
            assert (0,0) not in images
            count+=len(images)
    return count

def projection_regression():
    checks=0
    for p in [5,7,11]:
        for missing in [0,1,2]:
            m=p-1-missing
            Fv=np.arange(1,m+1,dtype=float)**2+1
            v=np.sqrt(Fv); g=1/v
            A=np.diag(Fv)-np.outer(v,v)/(p-1)
            assert np.linalg.norm(A@g-(missing/(p-1))*v)<1e-12
            eigenvalues,U=np.linalg.eigh(A)
            lam=eigenvalues[0]
            u=U[:,0]
            Q=np.eye(m)-np.outer(u,u)
            exact=sum(1/Fv)-sum(1/(Fv-lam))**2/sum(Fv/(Fv-lam)**2)
            assert abs(np.linalg.norm(Q@g)**2-exact)<1e-10
            if missing==0:
                assert np.linalg.norm(Q@g)<1e-12
            checks+=1
    return checks

def multiplied_fraction_regression():
    checks=0
    for n in range(2,17):
        for nn in range(2,17):
            g=math.gcd(n,nn)
            lcm=n*nn//g
            modulus=n*nn
            for h in range(1,9):
                kernel=g*math.gcd(h,lcm)
                hist={}
                for v in range(n):
                    for vv in range(nn):
                        z=(h*(v*nn-vv*n))%modulus
                        hist[z]=hist.get(z,0)+1
                assert set(hist)==set(range(0,modulus,kernel))
                assert set(hist.values())=={kernel}
                for M in [3,5,11,17]:
                    actual=sum(count for z,count in hist.items() if min(z,modulus-z)*M<=modulus)
                    exact=kernel*(1+2*(modulus//(kernel*M)))
                    assert actual==exact
                    checks+=1
    gcd_sum_checks=0
    for L0 in range(1,121):
        divisor_count=sum(L0%d==0 for d in range(1,L0+1))
        for H in range(1,21):
            assert sum(math.gcd(h,L0) for h in range(1,H+1))<=H*divisor_count
            gcd_sum_checks+=1
    return checks,gcd_sum_checks

def exponent_regression():
    t,b,q,delta=F(7,40),F(27,40),F(13,20),F(3,20)
    baseline=2+F(3,2)*delta-2*t
    zero=2+2*delta-2*t
    second=3+2*delta-2*b-t
    pexp=2*b-1
    original_s=F(3,20)
    R=pexp-original_s
    smooth_intermediate=q+1+delta-(t+original_s)/2
    smooth_final=q+zero/2
    zero_band=q+1+delta-t+original_s-pexp
    assert baseline==F(15,8) and zero==F(39,20)
    assert second==F(71,40) and smooth_intermediate==F(131,80)
    assert smooth_final==F(13,8)
    assert zero_band==F(57,40)
    assert smooth_final-F(8,5)==F(1,40)
    coarse=[]
    for k in [F(1,1000),F(1,800),F(1,400),F(1,160)]:
        slo=F(3,10)+k; shi=F(13,40)-k
        assert slo<shi
        amax=pexp-slo
        main=q+baseline/2+amax/4
        zero_top=F(51,40)+shi
        assert main==F(8,5)-k/4
        assert zero_top==F(8,5)-k
        coarse.append({'kappa':str(k),'S_exponent_interval':[str(slo),str(shi)],
                       'nonzero_gate':str(main),'zero_gate':str(zero_top)})
    return {'mother_baseline':str(baseline),'zero_mode':str(zero),
            'second_mother_term':str(second),'soft_mask_intermediate':str(smooth_intermediate),
            'soft_mask_final':str(smooth_final),'uniform_translated_mother':str(zero),
            'mother_target':str(F(19,10)),'mother_unpaid_gap':str(F(1,20)),
            'budget':str(F(8,5)),'unpaid_exponent_gap':str(F(1,40)),
            'zero_fourier_strip':str(zero_band),'coarse_windows':coarse}

if __name__=='__main__':
    pc,err,derr=poisson_regression()
    fc,spectrum=finite_field_regression()
    mh,gsc=multiplied_fraction_regression()
    result={'status':'PASS','gaussian_rows_checked':pc,'max_poisson_absolute_error':err,
            'max_ordinary_derivative_absolute_error':derr,
            'finite_field_integer_entry_checks':fc,'finite_field_spectra':spectrum,
            'primitive_lattice_injection_points':injection_regression(),
            'original_projection_cases':projection_regression(),
            'multiplied_fraction_kernel_checks':mh,'gcd_h_average_checks':gsc,
            'rational_exponents':exponent_regression(),
            'scope':'Finite identities and rational exponents only; Gaussian is a regression model, not the compact-support theorem.',
            'goldbach_proved':False}
    (OUT/'spectral_round26_certificate.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2))
