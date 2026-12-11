from fractions import Fraction as F
Q=10**12
s,s0,p1,p2,p3=map(F,['2.4','4.54','3.53','2.9','2.44']); a0,a1,a2,a3,b=[1/x for x in (s0,p1,p2,p3,s)]
c=F(568,1000)
def logs(q):
 q=F(q); assert q>=1
 r=(q-1)/(q+1);t=r;z=F(0)
 for j in range(18):z+=2*t/(2*j+1);t*=r*r
 return z,z+2*t/(37*(1-r*r))
def fl(x):return x.numerator*Q//x.denominator
def ce(x):return -fl(-x)
def cells(a,b,n=2000):
 h=(b-a)/n
 for i in range(n):yield a+i*h,a+(i+1)*h
def ap(s):return F(1)+F(sum(ce((r-l)*logs(r-2)[1]/(l-1)) for l,r in cells(F(3),s)),Q)
def B(b):return F(sum(fl((r-l)*logs(s0*(1-r)-1)[0]/(r*(1-r))) for l,r in cells(a0,b)),Q)
def pair(a,b,vr):
 tot=0
 for l,r in cells(a,b):
  x,y=vr(l,r)
  if y<=x:continue
  assert 0<x<y<1-r
  q=y*(1-r-x)/(x*(1-r-y))
  tot+=ce((r-l)*logs(q)[1]/(l*(1-r)))
 return F(tot,Q)
assert 2<s<p3<p2<p1<s0<=5 and a3+2*a1<1 and 3*a1<1 and a2+2*a1<1
assert a0<(1-a2)/2<F(1,3)<a2<F(1,2) and s0*(1-b)>2 and s0-1<=4 and s0*(2-2*a2)>2
U5p=pair(a0,a2,lambda l,r:(l,min(a2,1-2*l)))
U5m=F(sum(ce((r-l)*logs(a2/max(l,1-2*r))[1]/l) for l,r in cells(a0,a2) if max(l,1-2*r)<a2),Q)*c*s0
U6=pair(a0,a1,lambda l,r:(a2,a3));U7=pair(a0,a1,lambda l,r:(l,a1));U8=pair(a0,a1,lambda l,r:(a1,a2))
ms=[2*p3-3,2*p2-2-p2/s,2*p3-p3/p2-2,2*p1-2-p1/s,2*p2-p2/p1-1-p2/s,2*s-s/p1-2,2*p3-p3/p2-1-p3/s]
L12,L23,L13,L01,L3b,Lsb=[logs(x) for x in (p1/p2,p2/p3,p1/p3,s0/p1,p3/s,p2/s)]
l12,l23,l13,l01,l3b,lsb=[x[1] for x in (L12,L23,L13,L01,L3b,Lsb)]
M=[(p1+p3)*l13-2*(p1-p3),(p1-p2*(1+L12[0]))*lsb,l12*(p2*(l23-1)+p3),(s0-p1*(1+L01[0]))*l3b,l01*(p1-p2)*lsb,l01*(p2*(lsb-1)+s),l12*(p2-p3)*l3b]
assert min(M)>=0
M=sum(max(c,1/max(F(1),m))*x for m,x in zip(ms,M))+p2*l23**4/24+p2*l23**3*l3b/6+p3*l23**2*l3b**2/4+p3*l12*l3b**3/6+p3*l23*l3b**4/24+p2*l3b**4/24+p3*l3b**6/720+p3*l3b**5/120
J=(5-4*ap(s0)-ap(p1)+sum(B(x) for x in (b,a2,a3))-U5p-U5m-U6-U7-U8-M)/5
print('A+',float(ap(s0)),float(ap(p1)),'B',float(sum(B(x) for x in (b,a2,a3))),'pairs',float(U5p+U5m+U6+U7+U8),'M',float(M),'J_floor',fl(J),flush=True)
assert J>F(23,1000)
assert fl(J)==23752723872
# h(s) >= .023 log(2.4/(s-1)) for 2 <= s <=3.4 by Buchstab and W2 seed.
D=F(sum(ce((r-l)*logs(r)[1]/(l+1)) for l,r in cells(F(1),F(2),1000)),Q)
S=[0]*5001; T=[0]*5001
for j in range(2501,5001):
 t=F(j,10000);l=t-F(1,10000)
 S[j]=S[j-1]+fl(logs(3-4*t)[0]/(2*t*(1-t)*10000))
 T[j]=T[j-1]+fl(F(23,1000)*logs(F(12,5)/(3-4*l))[0]/(2*t*(1-t)*10000))
C=0;C0=0;Cdelta=0
for v,w in cells(F(1,8),F(2,13),500):
 b=v/(F(1,2)-v);B=w/(F(1,2)-w)
 assert ((1-v)/(F(1,2)-v)-3*B)/B>=2
 L=logs(4*B)[1];cost=c*2*(L-2+(L+2)/(4*B))
 base=F(S[int(b*10000)],Q)-D-cost
 feedback=F(T[int(b*10000)],Q)
 C+=fl((w-v)*max(F(0),base+feedback)/(w*(F(1,2)-w)))
 C0+=fl((w-v)*max(F(0),base)/(w*(F(1,2)-w)))
 Cdelta+=fl((w-v)*(max(F(0),base+feedback)-max(F(0),base))/(w*(F(1,2)-w)))
print('G0 floor',C0,'Gnew floor',C,'difference of lower-envelope integrals floor',Cdelta,flush=True)
assert (C0,C,Cdelta)==(8198876500,9331419032,1132542366)
