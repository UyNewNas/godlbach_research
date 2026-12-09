#!/usr/bin/env python3
"""Exact grounded-Laplacian checks of the new R34 electrical identities."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
MAIN_SHA = "80e17c3adc012f5f7c76f1b89c4e477d3d1ae9d6c51cd8b39131707e12f5fcdf"
OLD_REL = "prior_round33/route3/quaternion_round33_certificate.json"
OLD_SHA = "171acfe527f4513de4a90f42ffa900530372e1a7ef71761f90ecc6b8f8706acb"
digest = lambda p: sha256(p.read_bytes()).hexdigest()
assert digest(HERE / "quaternion_round34.md") == MAIN_SHA
old_path = HERE.parent / OLD_REL
assert digest(old_path) == OLD_SHA
old = json.loads(old_path.read_text())
assert old["status"] == "PASS"

def inverse(A):
    n = len(A)
    B = [[F(v) for v in row]+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        pivot = next(i for i in range(j,n) if B[i][j])
        B[j], B[pivot] = B[pivot], B[j]
        q = B[j][j]
        B[j] = [v/q for v in B[j]]
        for i in range(n):
            if i != j:
                q = B[i][j]
                B[i] = [a-q*b for a,b in zip(B[i],B[j])]
    return [row[n:] for row in B]

def product(A, B):
    return [[sum((A[i][k]*B[k][j] for k in range(len(B))), F(0))
             for j in range(len(B[0]))] for i in range(len(A))]

def transpose(A):
    return list(map(list,zip(*A)))

def laplacian(m, n, flags):
    L = [[F(0) for _ in range(m+n)] for _ in range(m+n)]
    for flag,(i,j) in zip(flags,[(i,j) for i in range(m) for j in range(n)]):
        if flag:
            k = m+j
            L[i][i] += flag; L[k][k] += flag
            L[i][k] -= flag; L[k][i] -= flag
    return L

def transfer(m,n):
    L = laplacian(m,n,[1]*(m*n))
    # A grounded inverse computes b_e^T L^+ b_f for zero-sum incidence vectors.
    inv = inverse([row[:-1] for row in L[:-1]])
    vectors = []
    for i in range(m):
        for j in range(n):
            v = [F(0)]*(m+n)
            v[i]=1; v[m+j]=-1
            vectors.append(v[:-1])
    C = product(product(vectors,inv),transpose(vectors))
    edges = [(i,j) for i in range(m) for j in range(n)]
    for e,(i,j) in enumerate(edges):
        for f,(k,l) in enumerate(edges):
            assert C[e][f] == F(i==k,n)+F(j==l,m)-F(1,m*n)
    assert sum(C[i][i] for i in range(m*n)) == m+n-1
    return C

def schur(L,S):
    T = [i for i in range(len(L)) if i not in S]
    if not T:
        return [[L[i][j] for j in S] for i in S]
    SS = [[L[i][j] for j in S] for i in S]
    ST = [[L[i][j] for j in T] for i in S]
    TT = [[L[i][j] for j in T] for i in T]
    corr = product(product(ST,inverse(TT)),transpose(ST))
    return [[SS[i][j]-corr[i][j] for j in range(len(S))] for i in range(len(S))]

def check_case(m,n,flags):
    C=transfer(m,n)
    rho=F(sum(flags),m*n)
    eta=[F(flag)-rho for flag in flags]
    direct=sum((eta[i]*eta[j]*C[i][j]**2 for i in range(m*n) for j in range(m*n)),F(0))
    rows=[sum(eta[i*n:(i+1)*n],F(0)) for i in range(m)]
    cols=[sum((eta[i*n+j] for i in range(m)),F(0)) for j in range(n)]
    formula=(F(m-2,m*n*n)*sum(v*v for v in rows)
             +F(n-2,m*m*n)*sum(v*v for v in cols)
             +F(2,m*n)*sum(v*v for v in eta)
             +F(1,m*m*n*n)*sum(eta)**2)
    assert direct == formula
    assert direct >= 2*rho*(1-rho)
    rank=m+n-1
    a=sum((flags[i]*C[i][i] for i in range(m*n)),F(0))
    b=sum((flags[i]*flags[j]*C[i][j]**2 for i in range(m*n) for j in range(m*n)),F(0))
    assert a == rank*rho
    assert b == rank*rho*rho+direct
    best=None
    if a:
        center=b/a
        best=F(rank)-a*a/b
        assert (b-2*center*a+rank*center*center)/(center*center) == best
        eps2=F(1,4)
        threshold=2*(rank-eps2)/(2*(rank-eps2)+rank*eps2)
        if best <= eps2:
            assert rho >= threshold
    return {"m":m,"n":n,"flags":flags,"density":rho,
            "Frobenius_squared":direct,"lower_bound":2*rho*(1-rho),
            "minimum_relative_Frobenius_squared":best,
            "deleted_leverage_trace":rank*(1-rho)}

cases=[]
for entry in old["finite_centers"]:
    flags=entry["prime_flags"]
    result=check_case(2,2,flags)
    L=laplacian(2,2,flags)
    S=schur(L,[0,1])
    conductance=-S[0][1]
    assert S == [[conductance,-conductance],[-conductance,conductance]]
    result.update({"N":entry["N"],"actual_boundary_conductance":conductance,
                   "Schur_matrix":S})
    cases.append(result)
assert [r["Frobenius_squared"] for r in cases] == [F(1,2),F(3,8),F(0)]
assert [r["actual_boundary_conductance"] for r in cases] == [F(0),F(1,2),F(1)]

# Nonsymmetric examples make the row and column terms in Q15 independently nonzero.
algebra_cases=[
    check_case(2,3,[1,1,0,0,0,1]),
    check_case(3,2,[1,1,1,0,0,1]),
    check_case(3,3,[1,1,0,0,1,0,0,0,1]),
]
# Two choices of nonempirical centers independently verify the last square in Q15.
offcenter_checks=0
for m,n,flags,rho in [(2,3,[1,1,0,0,0,1],F(1,3)), (3,2,[1,1,1,0,0,1],F(4,5))]:
    C=transfer(m,n)
    eta=[F(q)-rho for q in flags]
    direct=sum((eta[i]*eta[j]*C[i][j]**2 for i in range(m*n) for j in range(m*n)),F(0))
    rows=[sum(eta[i*n:(i+1)*n],F(0)) for i in range(m)]
    cols=[sum((eta[i*n+j] for i in range(m)),F(0)) for j in range(n)]
    formula=(F(m-2,m*n*n)*sum(v*v for v in rows)+F(n-2,m*m*n)*sum(v*v for v in cols)
             +F(2,m*n)*sum(v*v for v in eta)+F(1,m*m*n*n)*sum(eta)**2)
    assert direct==formula
    offcenter_checks+=1

def convert(o):
    if isinstance(o,F): return str(o)
    if isinstance(o,dict): return {k:convert(v) for k,v in o.items()}
    if isinstance(o,list): return [convert(v) for v in o]
    return o

out=convert({
    "status":"PASS","round":34,"branch":"Quaternion",
    "main_report_sha256":MAIN_SHA,
    "reused_frozen_arithmetic_certificate":{"relative_path":OLD_REL,"sha256":OLD_SHA},
    "finite_arithmetic_networks":cases,"nonsymmetric_algebra_cases":algebra_cases,
    "nonempirical_center_checks":offcenter_checks,
    "method":"independent grounded Laplacian inverse; exact Fraction arithmetic",
    "finite_examples_in_original_asymptotic_windows":False,
    "finite_examples_certify_original_shallow_factor_ranges_and_all_masks":False,
    "Chernoff_admitted_for_actual_prime_indicators":False,
    "actual_joint_spectral_error_bound_proved":False,
    "original_joint_mass_lower_bound_proved":False,"Goldbach_proved":False,
})
(HERE/"quaternion_round34_certificate.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n")
print("PASS: R34 grounded-resistance, Frobenius density gates and Schur diagnostics")
