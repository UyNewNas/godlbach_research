#!/usr/bin/env python3
"""Exact finite checks for R27 Ratios. Does not verify arithmetic influence."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from math import prod, gcd, isqrt
import hashlib
import json

ROOT = Path(__file__).resolve().parent
counts = {}
def record(k, n=1): counts[k] = counts.get(k, 0) + n

def expectation(values, probs):
    return sum((a*b for a,b in zip(values, probs)), F(0))

def run_cube(q):
    n = len(q)
    states = list(product((0,1), repeat=n))
    index = {x:i for i,x in enumerate(states)}
    probs = [prod(q[i] if b else 1-q[i] for i,b in enumerate(x)) for x in states]
    assert sum(probs) == 1
    subsets = [tuple(i for i in range(n) if mask >> i & 1) for mask in range(1<<n)]
    phi = [[prod(F(x[i])-q[i] for i in S) for x in states] for S in subsets]
    norms = [prod(q[i]*(1-q[i]) for i in S) for S in subsets]
    parity = [F((-1)**sum(x)) for x in states]
    parity_coeff = [F((-2)**len(S))*prod(1-2*q[i] for i in range(n) if i not in S) for S in subsets]
    for j in range(len(subsets)):
        coeff = expectation([parity[t]*phi[j][t] for t in range(len(states))],probs)/norms[j]
        assert coeff == parity_coeff[j]
        record("parity_coefficients")
    # Independent convolution of Bernoulli(4 q(1-q)) versus Walsh squared masses.
    pmf = [F(1)]
    for qi in q:
        ri = 4*qi*(1-qi)
        nxt=[F(0)]*(len(pmf)+1)
        for j,pj in enumerate(pmf):
            nxt[j] += pj*(1-ri)
            nxt[j+1] += pj*ri
        pmf=nxt
    spectral=[sum((parity_coeff[j]**2*norms[j] for j,S in enumerate(subsets) if len(S)==k), F(0)) for k in range(n+1)]
    assert spectral == pmf
    record("degree_distributions")
    lam=sum(q)
    rho=sum(4*qi*(1-qi) for qi in q)
    V=sum((pmf[k]/k for k in range(1,n+1)),F(0))
    assert rho*V >= (1-pmf[0])**2
    record("reciprocal_degree_lower_bound")
    functions = [
        [F(1) for x in states],
        parity,
        [F(2*sum(x)-n,n) for x in states],
        [F(1 if sum(x)>=n//2 else -1) for x in states],
        [F((sum((i+2)*x[i] for i in range(n)) % 7)-3,3) for x in states],
    ]
    def energy(vals):
        total=F(0)
        for i,qi in enumerate(q):
            # Sum only x_i=0, dividing by its probability, so direct Q_-i.
            for t,x in enumerate(states):
                if x[i] == 0:
                    xp=list(x); xp[i]=1
                    delta=vals[index[tuple(xp)]]-vals[t]
                    total += qi*probs[t]*delta**2
        return total
    for vals in functions:
        coeff=[expectation([vals[t]*phi[j][t] for t in range(len(states))],probs)/norms[j] for j in range(len(subsets))]
        for t in range(len(states)):
            assert sum((coeff[j]*phi[j][t] for j in range(len(subsets))),F(0)) == vals[t]
            record("Walsh_reconstruction_states")
        direct=energy(vals)
        spectral_energy=sum((len(S)*coeff[j]**2*norms[j] for j,S in enumerate(subsets)),F(0))
        assert direct == spectral_energy
        record("direct_vs_spectral_energy")
        centered=expectation([parity[t]*vals[t] for t in range(len(states))],probs)-parity_coeff[0]*coeff[0]
        assert centered**2 <= V*direct
        record("Dirichlet_dual_inequalities")
        for zeta in (F(1,4),F(2,3),F(9,10)):
            eta=1-zeta
            noisy=[sum((coeff[j]*zeta**len(S)*phi[j][t] for j,S in enumerate(subsets)),F(0)) for t in range(len(states))]
            # Direct independent coordinate redraw kernel, separate from Fourier route.
            if n <= 5:
                for t,x in enumerate(states):
                    direct_noisy=F(0)
                    for u,y in enumerate(states):
                        weight=prod((zeta if x[i]==y[i] else 0)+(1-zeta)*(q[i] if y[i] else 1-q[i]) for i in range(n))
                        direct_noisy += weight*vals[u]
                    assert direct_noisy == noisy[t]
                    record("direct_noise_kernel_states")
            error=expectation([(vals[t]-noisy[t])**2 for t in range(len(states))],probs)
            assert error <= 2*eta*direct
            record("noise_energy_inequalities")
        # Exact one-coordinate centering identity.
        for i,qi in enumerate(q):
            lhs=expectation([(F(x[i])-qi)*vals[t] for t,x in enumerate(states)],probs)
            diff=F(0)
            for t,x in enumerate(states):
                if x[i] == 0:
                    xp=list(x);xp[i]=1
                    diff += probs[t]/(1-qi)*(vals[index[tuple(xp)]]-vals[t])
            assert lhs == qi*(1-qi)*diff
            record("centered_difference_identities")
    # Norm of noisy parity.
    for zeta in (F(0),F(1,3),F(3,4),F(1)):
        lhs=sum((parity_coeff[j]**2*norms[j]*zeta**(2*len(S)) for j,S in enumerate(subsets)),F(0))
        rhs=prod(1-(1-zeta**2)*4*qi*(1-qi) for qi in q)
        assert lhs == rhs
        record("noise_parity_norms")
    assert energy(parity) == rho
    assert expectation([v*v for v in parity],probs) == 1
    record("parity_obstruction")
    # Extension energy: verify the exact stronger form before the analytic Cauchy bound.
    for modulus in (3,5,11):
        event=[(sum((i+1)*x[i] for i in range(n)) % modulus)==1 for x in states]
        H=[2*parity[t] if event[t] else F(0) for t in range(len(states))]
        d=sum((probs[t] for t in range(len(states)) if event[t]),F(0))
        mean_count=sum((probs[t]*sum(states[t]) for t in range(len(states)) if event[t]),F(0))
        I=energy(H)
        assert I <= 8*(lam*d+mean_count)
        assert (mean_count-lam*d)**2 <= lam*d
        record("extension_energy_bounds")
    # Exact pairwise TV for U=full parity.
    abar=prod(1-2*qi for qi in q)
    for i,qi in enumerate(q):
        joint={(b,u):F(0) for b in (0,1) for u in (-1,1)}
        for t,x in enumerate(states): joint[(x[i],int(parity[t]))]+=probs[t]
        px={0:1-qi,1:qi}; pu={1:(1+abar)/2,-1:(1-abar)/2}
        tv=sum(abs(joint[(b,u)]-px[b]*pu[u]) for b in (0,1) for u in (-1,1))/2
        aminus=prod(1-2*q[j] for j in range(n) if j!=i)
        assert tv == 2*qi*(1-qi)*abs(aminus)
        record("pairwise_TV_countermodel")

for q in ([F(1,5),F(1,7),F(1,11),F(1,13)],
          [F(1,3),F(1,8),F(2,9),F(1,17),F(1,19)],
          [F(1,7),F(1,11),F(1,13),F(1,17),F(1,19),F(1,23)],
          [F(1,11),F(1,13),F(1,17),F(1,19),F(1,23),F(1,29),F(1,31)]):
    run_cube(q)

def isprime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def squarefree(n):
    return all(n%(d*d) for d in range(2,isqrt(n)+1))
for N in (2246,5000,10000):
    lo=(8*N+26)//27; hi=19*N//27
    source=[m for m in range(lo,hi+1) if isprime(N-m) and squarefree(m) and gcd(m,N)==1]
    assert source
    for m in source:
        for ell in (3,5,7,11,13,17):
            assert not lo <= m*ell <= hi
            record("central_insertion_no_edge")
            if m%ell==0:
                assert not lo <= m//ell <= hi
                record("central_deletion_no_edge")
    record("actual_prime_reflection_source_points",len(source))

# Independently verify uniform residue centering used in external mixed-difference interface.
for p in (2,3,5,7,11):
    vals=[F((3*z*z+2*z)%13-6,6) for z in range(p)]
    for a in range(p):
        lhs=sum(((F(int(z==a))-F(1,p))*vals[z] for z in range(p)),F(0))/p
        rhs=sum((vals[a]-v for v in vals),F(0))/(p*p)
        assert lhs==rhs
        record("uniform_residue_centering")

report=ROOT/"ratios_round27.md"
out={
    "status":"PASS",
    "scope":"Finite exact identities and genuine central-window support checks only; no arithmetic o(lambda) claim.",
    "report_sha256":hashlib.sha256(report.read_bytes()).hexdigest(),
    "checks":counts,
}
(ROOT/"ratios_round27_certificate.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(out,ensure_ascii=False,indent=2))

