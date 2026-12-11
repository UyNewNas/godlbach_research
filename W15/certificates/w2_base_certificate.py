from fractions import Fraction as F

# Exact rational certificate for the W15 two-step 21-term base.
# Logarithms use the atanh series with an explicit positive tail.
def log_bounds(q, terms=10):
    q = F(q)
    if q < 1:
        lo, hi = log_bounds(1/q, terms)
        return -hi, -lo
    if q == 1:
        return F(0), F(0)
    r = (q-1)/(q+1)
    t = r
    total = F(0)
    for j in range(terms):
        total += 2*t/F(2*j+1)
        t *= r*r
    tail = 2*t/F(2*terms+1)/(1-r*r)
    return total, total+tail

def clip(poly, A, B, C, keep_le=True):
    if not poly:
        return []
    def val(p):
        return A*p[0] + B*p[1] - C
    def inside(p):
        v = val(p)
        return v <= 0 if keep_le else v >= 0
    out = []
    prev = poly[-1]
    prev_in = inside(prev)
    vp = val(prev)
    for cur in poly:
        cur_in = inside(cur)
        vc = val(cur)
        if cur_in != prev_in:
            t = vp/(vp-vc)
            out.append((prev[0]+t*(cur[0]-prev[0]),
                        prev[1]+t*(cur[1]-prev[1])))
        if cur_in:
            out.append(cur)
        prev, prev_in, vp = cur, cur_in, vc
    return out

def polygon_area(poly):
    if len(poly) < 3:
        return F(0)
    z = F(0)
    for j, p in enumerate(poly):
        q = poly[(j+1) % len(poly)]
        z += p[0]*q[1] - p[1]*q[0]
    return abs(z)/2

def make_polygon(constraints):
    poly = [(F(0),F(0)),(F(1),F(0)),(F(1),F(1)),(F(0),F(1))]
    for A,B,C,le in constraints:
        poly = clip(poly,F(A),F(B),F(C),le)
    return poly

def grid_upper(poly, h=F(1,1000), uv_kernel=True):
    xmin=min(p[0] for p in poly); xmax=max(p[0] for p in poly)
    ymin=min(p[1] for p in poly); ymax=max(p[1] for p in poly)
    i0=int(xmin//h); i1=int(xmax//h)+1
    j0=int(ymin//h); j1=int(ymax//h)+1
    total=F(0)
    for i in range(i0,i1):
        x0=i*h; x1=(i+1)*h
        for j in range(j0,j1):
            y0=j*h; y1=(j+1)*h
            cell=poly
            cell=clip(cell,-1,0,-x0,True)
            cell=clip(cell,1,0,x1,True)
            cell=clip(cell,0,-1,-y0,True)
            cell=clip(cell,0,1,y1,True)
            ar=polygon_area(cell)
            if ar:
                den=x0*y0*(1-x1-y1) if uv_kernel else x0*y0
                assert den>0
                total += ar/den
    return total

s=F(11,5)
s0=F(227,50)
phi1=F(353,100)
phi2=F(29,10)
phi3=F(61,25)
K=F(681,100)
cw=F(70893,125000)
a0=1/s0; a1=1/phi1; a2=1/phi2; a3=1/phi3; b=1/s

# Exact admissibility gates.
assert 2<s<phi3<phi2<phi1<s0<=5
assert a3+2*a1<1 and 3*a1<1 and a2+2*a1<1
assert a0<(1-a2)/2<F(1,3)<a2<F(1,2)
assert s0*(1-b)>2 and s0-1<=4 and s0*(2-2*a2)>2

# A_+(x)=1+int_3^x log(t-2)/(t-1) dt; integrand increasing here.
def Aplus_upper(x, cells=1000):
    x=F(x); h=(x-3)/cells; total=F(1)
    for j in range(cells):
        t=F(3)+(j+1)*h
        total += h*log_bounds(t-2)[1]/(t-1)
    return total

# B(c)=int_a0^c log(s0(1-u)-1)/(u(1-u)) du; integrand decreasing.
def B_lower(c, cells=1000):
    c=F(c); h=(c-a0)/cells; total=F(0)
    for j in range(cells):
        u=a0+(j+1)*h
        total += h*log_bounds(s0*(1-u)-1)[0]/(u*(1-u))
    return total

Ap_s0=Aplus_upper(s0)
Ap_phi1=Aplus_upper(phi1)
Bsum=sum(B_lower(c) for c in (b,a2,a3))

# Exact rational polygons for D5+, D5-, D6, D7, D8.
D5p=make_polygon([(-1,0,-a0,True),(1,0,a2,True),(1,-1,0,True),
                  (0,1,a2,True),(2,1,1,True)])
D5m=make_polygon([(-1,0,-a0,True),(1,0,a2,True),(1,-1,0,True),
                  (0,1,a2,True),(2,1,1,False)])
D6=make_polygon([(-1,0,-a0,True),(1,0,a1,True),
                 (0,-1,-a2,True),(0,1,a3,True)])
D7=make_polygon([(-1,0,-a0,True),(1,0,a1,True),
                 (1,-1,0,True),(0,1,a1,True)])
D8=make_polygon([(-1,0,-a0,True),(1,0,a1,True),
                 (0,-1,-a1,True),(0,1,a2,True)])
U5p=grid_upper(D5p,uv_kernel=True)
U5m=grid_upper(D5m,uv_kernel=False)
U6=grid_upper(D6,uv_kernel=True)
U7=grid_upper(D7,uv_kernel=True)
U8=grid_upper(D8,uv_kernel=True)
U5=U5p+K*cw*s0*U5m/4
Usum=U5+U6+U7+U8

# The seven rough-argument minima all exceed 1/cw, so C_i=cw.
mvals={
 9:2*phi3-3,
 10:2*phi2-2-phi2/s,
 11:2*phi3-phi3/phi2-2,
 12:2*phi1-2-phi1/s,
 13:2*phi2-phi2/phi1-1-phi2/s,
 14:2*s-s/phi1-2,
 15:2*phi3-phi3/phi2-1-phi3/s
}
assert all(m>1/cw for m in mvals.values())

l12=log_bounds(phi1/phi2)
l23=log_bounds(phi2/phi3)
l13=log_bounds(phi1/phi3)
l01=log_bounds(s0/phi1)
l3b=log_bounds(phi3/s)
lsb=log_bounds(phi2/s)
c=cw
M={}
M[9]=c*((phi1+phi3)*l13[1]-2*(phi1-phi3))
M[10]=c*(phi1-phi2*(1+l12[0]))*lsb[1]
M[11]=c*l12[1]*(phi2*(l23[1]-1)+phi3)
M[12]=c*(s0-phi1*(1+l01[0]))*l3b[1]
M[13]=c*l01[1]*(phi1-phi2)*lsb[1]
M[14]=c*l01[1]*(phi2*(lsb[1]-1)+s)
M[15]=c*l12[1]*(phi2-phi3)*l3b[1]
M[16]=phi2*l23[1]**4/24
M[17]=phi2*l23[1]**3*l3b[1]/6
M[18]=phi3*l23[1]**2*l3b[1]**2/4
M[19]=phi3*l12[1]*l3b[1]**3/6
M[20]=phi3*l23[1]*l3b[1]**4/24+phi2*l3b[1]**4/24
M[21]=phi3*l23[1]*l3b[1]**6/720+phi3*l3b[1]**5/120
Msum=sum(M.values())

# A_+(s)=1 since s<3.
Jlower=(5-4*Ap_s0-Ap_phi1+Bsum-Usum-K*Msum/4)/5
Q=10**12
certified_floor=Jlower.numerator*Q//Jlower.denominator
assert certified_floor==19359645268
assert Jlower>F(19359645268,Q)
print("J2_base_lower > 19359645268/10^12")
print("decimal lower:",float(F(certified_floor,Q)))
