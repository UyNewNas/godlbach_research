#!/usr/bin/env python3
"""Independent limited R34 audit: stationary occupation, a dual witness, and real edges."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from math import gcd, isqrt
import json

HERE=Path(__file__).resolve().parent
MAIN=HERE.parent/'route2'/'ratios_round34.md'
MAIN_SHA='d39a90a55d987e35b3d10ce1667e017fd6f792eb746baee4838911f5e2f353b0'
REVIEW_SHA='aa3e944d4e3059daec7b8c46d6e36311f085090a0f24d8040d77d958e56af6d8'
OLD_REL='prior_round33/route2/ratios_round33_certificate.json'
OLD_SHA='d10aa5ac2f7023a3b075917d7911c5ede2e3caf127949c9151aa99e9893c8498'
digest=lambda p:sha256(p.read_bytes()).hexdigest()
assert digest(MAIN)==MAIN_SHA
assert digest(HERE/'review_ratios_round34.md')==REVIEW_SHA
old_path=HERE.parent/OLD_REL
assert digest(old_path)==OLD_SHA
old=json.loads(old_path.read_text())
assert old['status']=='PASS'

# Two unequal stationary directed cycles project to a nonuniform P marginal.
cycles=[(['P0','P1','P2','S0'],F(2,7)),(['P0','P1','S1'],F(3,11))]
mass={};projection={};next_state={}
for c,(labels,w) in enumerate(cycles):
    for i,label in enumerate(labels):
        key=(c,i); mass[key]=w;projection[key]=label
        next_state[key]=(c,(i+1)%len(labels))
key=(2,0);mass[key]=F(5,13);projection[key]='P3';next_state[key]=key
incoming={key:F(0) for key in mass}
for key,w in mass.items(): incoming[next_state[key]]+=w
assert incoming==mass
original={}
for key,w in mass.items(): original[projection[key]]=original.get(projection[key],F(0))+w
H=2
def hits(key):
    for _ in range(H):
        key=next_state[key]
        if projection[key].startswith('S'): return 1
    return 0
B=sum(w for p,w in original.items() if p.startswith('S'))
stationary_success=sum(w*hits(key) for key,w in mass.items() if projection[key].startswith('P'))
assert stationary_success==H*B==F(86,77)
# Reset only P0 into the second cycle. Other original points use stationary conditionals.
reset_key=(1,0)
M=original['P0']/mass[reset_key]
warm_success=original['P0']*hits(reset_key)+sum(w*hits(key) for key,w in mass.items()
    if projection[key].startswith('P') and projection[key]!='P0')
assert M==F(43,21)
assert warm_success==F(108,77)>H*B
assert warm_success<=M*H*B

# A fixed nonuniform fractional budget: independently exhibited primal/dual equality.
wp=[F(3,2),F(5,4),F(7,6)]
ws=[F(1,7),F(2,9)]
theta=[F(1,5),F(4,5),F(1,2)]
H2=5;budget=H2*sum(ws)
xi=[F(0),wp[1],budget-wp[1]]
assert sum(xi)==budget and all(0<=x<=w for x,w in zip(xi,wp))
lam=F(1,2)
primal=sum(x*t for x,t in zip(xi,theta))
dual=lam*budget+sum(w*max(t-lam,0) for w,t in zip(wp,theta))
assert primal==dual==F(649,504)

# Check the matching witness in flow coordinates, not by a copied transition routine.
weights={};proj={};flow={}
def addflow(a,b,q): flow[a,b]=flow.get((a,b),F(0))+q
for i,x in enumerate(xi):
    if x:
        for phase in range(H2):
            node=('P',i,phase);weights[node]=x/H2;proj[node]=('P',i)
            if phase: addflow(node,('P',i,phase-1),x/H2)
    if wp[i]>x:
        node=('P',i,-1);weights[node]=wp[i]-x;proj[node]=('P',i)
        addflow(node,node,wp[i]-x)
zs=[budget*w/(H2*sum(ws)) for w in ws]
for j,z in enumerate(zs):
    node=('S',j,0);weights[node]=z;proj[node]=('S',j)
    for i,x in enumerate(xi):
        if x:
            addflow(('P',i,0),node,x*z/budget)
            addflow(node,('P',i,H2-1),z*x/budget)
    if ws[j]>z:
        residual=('S',j,-1);weights[residual]=ws[j]-z;proj[residual]=('S',j)
        addflow(residual,residual,ws[j]-z)
for node,w in weights.items():
    assert sum(q for (a,b),q in flow.items() if a==node)==w
    assert sum(q for (a,b),q in flow.items() if b==node)==w
    assert w>0
for (a,b),q in flow.items():
    if q and proj[a]!=proj[b]: assert {proj[a][0],proj[b][0]}=={'P','S'}
hit={node:F(proj[node][0]=='S') for node in weights}
for _ in range(H2):
    hit={node:(F(1) if proj[node][0]=='S' else
          sum(q*hit[b] for (a,b),q in flow.items() if a==node)/w)
         for node,w in weights.items()}
actual=sum(w*theta[proj[node][1]]*hit[node] for node,w in weights.items() if proj[node][0]=='P')
assert actual==primal

# Reuse the frozen complete-fiber certificate; no repeated 4131-point enumeration.
fiber=old['actual_original_fiber']
assert fiber['total_points']==4131 and fiber['ranks']=={'1':3058,'2':1073}
low,high=map(F,fiber['original_weight_after_common_factor_bounds'])
ratio=1073*high/(3058*low)
assert ratio==F(140973959,339364608)<F(1,2)
assert 4*1073*low>3058*high
mu=(1-ratio)/(1+ratio)
assert mu==F(198390649,480338567)>F(2,5)
def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
real=[(296337,703663,[98779]),(296301,703699,[283,349]),
      (296511,703489,[98837]),(299697,700303,[283,353])]
for m,p,rr in real:
    assert m+p==10**6 and prime(p) and gcd(m,10**6)==1
    value=3
    for q in rr:
        assert q>137 and prime(q);value*=q
    assert value==m and len(rr)==len(set(rr))
    assert F(8*10**6,27)<=m<=F(19*10**6,27)
for a,b in zip(real,real[1:]+real[:1]):
    assert gcd(a[0],b[0])==3
    assert len(set(a[2])^set(b[2]))==3

def convert(o):
    if isinstance(o,F):return str(o)
    if isinstance(o,dict):return {k:convert(v) for k,v in o.items()}
    if isinstance(o,list):return [convert(v) for v in o]
    return o
out=convert({
 'status':'PASS','round':34,'independent_review':True,
 'reviewed_main_sha256':MAIN_SHA,'review_report_sha256':REVIEW_SHA,
 'frozen_fiber_certificate':{'path':OLD_REL,'sha256':OLD_SHA},
 'two_cycle_occupation':{'stationary_success':stationary_success,'H_times_B':H*B,
     'warm_success':warm_success,'M':M,'unpaid_reset_breaks_M1_bound':True},
 'nonuniform_Lorenz_witness':{'H':H2,'budget':budget,'primal':primal,'dual':dual,
     'stationary_matching_value':actual,'all_projected_nonself_edges_are_PS':True},
 'original_finite_core':{'N':10**6,'c':3,'B_over_A_upper':ratio,'mu_lower':mu,
     'four_B_gt_A':True,'four_actual_three_factor_edges_checked':True,
     'original_chi_activity_assumed':False,'full_fiber_not_reenumerated':True},
 'new_asymptotic_arithmetic_input_certified':False,'Goldbach_proved':False,
})
(HERE/'review_ratios_round34_certificate.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('PASS: independent R34 stationary occupation, Lorenz witness and original-edge audit')
