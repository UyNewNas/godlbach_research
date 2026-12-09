from fractions import Fraction as F
b,g,p,r,u,v=map(F,['0.58','0.55','0.20','0.35','0.285','0.295'])
a=b+g-1
for name,m,n,R in [('fix_small',b,r,p),('fix_large',b,p,r),('recip_fix_s',g,v,u),('recip_fix_t',g,u,v)]:
    if m>2*n:
        print(name, 'NOT_ADMITTED', m,2*n);continue
    base=m+n+R+R/4+max(F(0),1+a-m-n)/4
    terms=[-n/8,(R+n)/8-m/4,m/10-3*R/20-a/20-3*n/20,3*n/20-3*a/20-m/5,3*n/8-m/2]
    z=[base+x for x in terms];print(name,'prices', [str(x) for x in z], 'max',max(z),float(max(z)))
assert (b+g-a+1+2*a)/2==b+g
assert 1+b-(2-g)==a
print('pascadi multiplier term price:',b+g,'four-distinct gap:',a)
