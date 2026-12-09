# 58.1 谱线：完整物理第四矩的同模数项与精确碰撞

日期 2026-12-10。基线 806df2a4ffc83c67f60a35cc823235fd4f7b478d。60/40 是研究重点，不是实测算力。R37.3–37.5 冻结。NOT_PROVED。

## 1. 原域

严格继承 R32/R41/R42/R55/R57 的固定 p-independent 完整可分离光滑 canonical 源、原 Lambda(d)mu(n) 与物理窗、H=X^(13/20), p~H, tau=N/X, 原恢复权 nu_H(p)<<H^-1。L=log X。设 U_i(r;tau)=sum_m lambda_i(m;tau)e(-rm/p)，c_pr(tau)=nu_H(p) U_1(r;tau)U_2(r;tau)/(X tau p), r!=0；Z_p(N)=sum_r c_pr(N/X)e(Nr/p)，Z=sum_p Z_p。原未投影完整物理源（包括 determinant=0 与非零），计数测度；原 Q/P4 修正保留独立旧消费者，不能对四阶展开子项再施 Q。历史同源仍 OPEN。

本轮直接展开完整 |Z|^4，不切频率窗。新增可核算子项：
\[
\sum_{X\le N\le2X}\sum_p|Z_p(N)|^4\ll_\epsilon X^{-1/4+\epsilon}.
\tag{58.1.1}
\]
同时四阶展开中恰两个不同 prime denominators 且 r1/p1+r2/p2-r3/p3-r4/p4=0 mod1 的全部项，其绝对总费用
\[
\ll X^{-3/10}L^{30}.
\tag{58.1.2}
\]
两者不交（前者含所有同模数项，不只精确碰撞）。全精确碰撞项也可单独界定 O_eps(X^-1/4+eps)，但与 (58.1.1) 重合，不能重复扣款。这是原真实完整四阶展开的部分核销，不是单独原始原子子源，不宣称所有非零 determinant 或完整第四矩已付。

## 2. 全频率系数能量与单模数点值

R57 (57.1.1) 给 sup_{p,r!=0}|U_i(r;tau)|²<<HX L^5。R55 §2 的加法大筛及原 lambda_i 三因子除数二阶给 sum_{p,r!=0}|U_i(r;tau)|²<<H²X L^10。固定 tau，同一物理序列适用，不依 p。结合真实物理外权
\[
 E(tau):=\sum_{p,r}|c_{pr}(tau)|²\ll (X²H^4)^{-1}(HX L^5)(H²X L^{10})=H^{-1}L^{15}.
\tag{58.1.3}
\]
同样 sum |c'_pr(tau)|²<<H^-1 L^15，Leibniz、tau∈[1,2]，R57 的 Mellin 分离对原固定光滑 f 的 tau 导数同样适用，R55 系数除数包络不变。没有把 sup_tau 与 sum 免费交换。

对固定 tau 及任意整数 j，z_p(j;tau)=sum_r c_pr(tau)e(jr/p)；R41 精确非零 Fourier 行表示为 nu_H(p)/(X tau) times [S_p(j;tau)-P1P2/p]。原 |lambda_i(m;tau)|<<_eps X^eps on m<=CX；每 residue class 有 O(X/p) 个整数，故 |A_i(s)|<<_eps X^(1+eps)/p, |P_i|<<_eps X^(1+eps), |S_p(j)|<<_eps X^(2+eps)/p。因此
\[
 \sup_{p,j,tau}|z_p(j;tau)|\ll_\epsilon X^{1+\epsilon}H^{-2}=X^{-3/10+\epsilon}.
\tag{58.1.4}
\]
不需要 p∤j；A(0)=0 仍由实际因子尺度保证。用同一 tau 时 exact CRT/periodic orthogonality，无需任何 prime AP distribution。

## 3. 同一模数的全部四阶项

对固定 tau，由每 p 周期及 Parseval,
\[
 \sum_p\sum_{X\le N\le2X}|z_p(N;tau)|²
 \le \sum_p (X+p+O(1))\sum_r |c_pr(tau)|²
 \ll XH^{-1}L^{15}.
\]
同样对 tau 导数。以 z_p(N;N/X)=z_p(N;1)+int_1^2 1_{t<=N/X} partial_t z_p(N;t) dt，Minkowski 在 joint counting ell²(p,N)，限制 N 只减小固定 t 范数。故 sum_{p,N}|Z_p(N)|²<<XH^-1L^15。乘 (58.1.4)² 得
\[
 \sum_{N,p}|Z_p(N)|^4\ll_\epsilon X^3H^{-5}X^\epsilon=X^{-1/4+\epsilon}.
\]
这准确等于 |sum_p Z_p|^4 展开中四个 p 完全相同的所有项。不同 p 的 3+1、2+2、2+1+1、四异等非精确项未因此受到控制。不使用独立随机相位。

## 4. 跨模数精确碰撞

固定 tau，四阶项 c_1 c_2 conjugate(c_3 c_4) 的频率 theta=r1/p1+r2/p2-r3/p3-r4/p4 mod1。若 theta=0，任何只出现一次的 prime denominator p 不可能：乘所有不同 p 的乘积并模 p 约化，唯一该项非零，矛盾。因此四个 denominators 要么全同，要么恰两种且各出现两次。

两种 p 的情形，对每个 p 的两个 numerators 必有 signed sum 0 mod p。异号时 r=s，same-sign 时 r+s=p。每个对应绝对值系数和 <=E_p(tau)=sum_r |c_pr|²，后者由 involution r->p-r 的 Cauchy 得到。至多固定常数个位置分配，故全部恰两 prime 的 exact terms abs sum <=C (sum_p E_p(tau))²<<H^-2 L^30。对实际 tau=N/X 逐 N 取此界，sum_N<<X H^-2 L^30=X^-3/10 L^30。无 N averaging assumption。

若只取同一 p 的精确碰撞，系数和恰为 p^-1 sum_{j mod p}|z_p(j;tau)|^4>=0，由 (58.1.4)² E_p(tau) 控制；总和乘 O(X) 得 O_eps(X^-1/4+eps)。这验证全精确碰撞预算，不将同一 p 的逐原子绝对值和误认为该正的合成量，也不与 §3 重复扣款。

## 5. 真实余项与停止

本轮将整个四阶展开中的同模数全部项和两不同模数的精确碰撞项支付。剩余为至少两个模数且 theta!=0 的实际系数项；尤其 |theta|~1/X 或更小的近碰撞，外相位不保证相消。Exact CRT 不限制近碰撞；分母积可达 H^4，远超过 X。不能把精确 additive energy 当作有限 N 的全部第四矩。R45 的精确有理碰撞及通用间距消费者已存在，本轮新处在真实系数二阶和同模数物理 pointwise cap 合成，得到跨完整频率的严格省幂，而非重做 R45 一般能量。没有估计完整非精确项或其 signed cancellation，也不领取独立的 determinant 子源付款；此前零源等付款与本展开重合。R56 generic norm 停止，R57 单弧截点停止，保留全部 R45–57 原停止/重启。停止继续优化精确碰撞项；仅实际 mixed-modulus nonexact arithmetic estimate 或原同源真实供应可重开。原最终负部、全部历史 SOURCE、外部条件仍 OPEN。有限 check.js 验证 prime denominator exact classification 及同模数 Fourier 四阶 identity（浮点容差），非渐近认证。无 Lean、独立复审或同行评审。
