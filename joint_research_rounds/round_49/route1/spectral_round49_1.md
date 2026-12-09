# 49.1 谱线：不依赖长内容的非零小行列式物理第四矩

日期 2026-12-09。基线 2660fe3d9fac54715b35ddbec32f8388c9713161。60/40 为研究重点，非实测算力。导子/P5/P7/四元数按 R37.3–37.5 原条件冻结。NOT_PROVED。

## 1. 原域与新增付款

严格继承 R32 (32.1–4) 明确 canonical 完整预匹配、共同 ND、固定可分离光滑窗、真实 Lambda(d)mu(n)、R42 恢复的固定平滑非负 nu_H、原完整 F/Q/Z，原物理归一化 b_alpha=z1 z2/(p tau)、外权 nu_H(p)/X、tau=N/X。H=X^(13/20), B=X^(27/40), T=X^(7/40), M=X^(1/2), L_f=X^(13/40), L=log X；各侧固定比例。历史完整同源绑定 OPEN。

选择原实际子源 A(Delta)={0<|h1 D2-h2 D1|=p|delta|<=p Delta}, D_i=d_i n_i，全部原匹配、非零频率、原真 Lambda（包括素数幂）、mu 和振幅均保留。Delta>=1。证明
\[
\boxed{\|Z_{A(\Delta)}\|_\infty\ll \Delta/L,\quad
\|Z_{A(\Delta)}\|_2^2\ll \Delta^2 L,\quad
\sum_{X\le N\le2X}|Z_{A(\Delta)}(N)|^4\ll \Delta^4/L.}\tag{49.1.1}
\]
前两式针对未投影物理源；第三式同样可接原全行 Q 恢复，另加 O(X^-1/5) 的秩一第四矩（Delta>=1 时可吸收）。计数测度。取 Delta=L^(1/5) 得
\[
\boxed{\sum_N|Z_{A(L^{1/5})}(N)|^4\ll L^{-1/5}.}\tag{49.1.2}
\]
更一般 Delta=L^a，固定 0<=a<1/4，得严格对数节省。无需任何有效长度 Y 下界；特别覆盖两侧实际 primitive k1=k2=1 的该近窗非零源，不假设 mu 随机。对于原双本原分解，delta=k1 k2 s，s!=0，故该源 k_i<=Delta；充分大 X 时所选 K_i<<Delta<exp((loglog X)^3)，Y_i<=K_i，不属于 R48 已付有效长度域。原坏行部分已由 R43 支付；本轮新增的是全部行消费者尤其原好行的这一短内容子源，且适用于任何原固定行选择器。没有证明它占全部非零质量的显著比例；剩余正幂 delta/s、有效长度不足的其它主体及历史 SOURCE 仍 OPEN。

## 2. 按真实 d,h 固定，直接得到无额外对数的每模数总正质量

固定 p,d1,d2,h1,h2（h_i!=0,p∤h_i，原 d_i<p）。置 A=d2 h1,B'=d1 h2,g=gcd(A,B'),U=max(|A|,|B'|)>0。原方程是
\[
A n_2-B'n_1=p\delta .
\]
因 p∤A B'，g 与 p 互素，故 g|delta。固定一个可行 delta，所有整数解沿本原方向 (A/g,B'/g) 平移；至少一个 n_i 的步长绝对值为 U/g。原 n_i 均在长度 O(M) 的固定比例窗内，故解数 O(1+Mg/U)。非零 delta 且 |delta|<=Delta 的 g 倍数至多 2 floor(Delta/g)。若 g>Delta 无解；否则总解数
\[
\boxed{\ll \Delta(1/g+M/U)\le C\Delta(1+M/U).}\tag{49.1.3}
\]
此处没有把 gcd 代价粗略乘 Delta，也没有对每组标签假设平均分布。只在正上界放宽原 mu 支持、其它 n 条件；真正原子和保留实际标签。

按 J=1,2,4,... 对 max(|h1|,|h2|)/L_f 分层（J=1 含低频）；原 Schwartz cap 对原子 C1 为 C_R Lambda(d1)Lambda(d2) J^-R，H1 H2/p~1。由于 d_i~T，U>=c T max(|h1|,|h2|)，M/T=L_f。对整个盒 0<|h_i|<=C J L_f，
\[
\sum_{h_1,h_2}\left(1+\frac{M}{U}\right)
\ll (JL_f)^2+L_f(JL_f)\ll J^2 L_f^2.
\]
第二项由 max(|h1|,|h2|)=m 的带符号整数对数 O(m)，逐层求和；不需要任何 h 下界。Chebyshev 的真实完整 Lambda 和 sum_{d~T}Lambda(d)<<T 给出精确对数账本。设 P_{pr} 为原 A(Delta) 子源中各原子 C1 的非负和。由 (49.1.3) 求和 J，R 取固定大于3：
\[
\boxed{\sum_r P_{pr}\ll \Delta T^2 L_f^2=\Delta X.}\tag{49.1.4}
\]
这与直接在所有 D,h 上乘 log² X 的旧总质量上界不同：本次保留原 Lambda 真实平均，消除了总质量中的两个 log 因子。完整真素数幂与大频率尾都包括，无 X^eps 损失。

## 3. 原行内 cap 也不用 X^eps

对固定 p,r 与上述 J 层，若 A(Delta) 非空，物理格 h=rD mod p 的盒 |D|<=CB, |h|<=CJ L_f 含独立两点。R39.1 §2 的最短向量/行列式证明给全部物理列数 O(B J L_f/p)=O(X^(7/20)J)。固定物理列 (D,h)，其内容 g0=gcd(D,h) 与 p 互素，g0|delta；每个 delta 的伙伴 D' 步长 D/g0，在固定正比例窗内 O(g0) 个，非零 delta 倍数 O(Delta/g0)，故总伙伴 O(Delta)。R38.1 §5 的 Lambda 标签重数为 O(1)：不同基素数的最大幂均整除 D，而 d~T，每个基素数在固定比例窗内只有 O(1) 个幂。每原子 C1 cap C_R L² J^-R。对全部 J 求和（原高频尾不丢）：
\[
\boxed{\sup_r P_{pr}\ll X^{7/20}\Delta L^2.}\tag{49.1.5}
\]
本轮逐行保留两个 log 因子；总质量 (49.1.4) 才消掉这两个因子。所有固定比例常数不随 p,N,X 变化。故 sum_r ||C_{pr}||C1²<=sup P sum P<<X^(27/20) Delta² L²。

## 4. 无额外 log 的加法大筛，保留真实 prime 模数密度

原非零 r/p 约分分数互异，圆间距 >=c H^-2。对固定系数 v_{pr}，有
\[
\sum_{X\le N\le2X}|\sum_{p,r}v_{pr}e(Nr/p)|^2\ll (X+H^2)\sum_{p,r}|v_{pr}|^2.\tag{49.1.6}
\]
这是标准加法大筛量级（参考 Montgomery--Vaughan, The large sieve, DOI 10.1112/S0025579300004708；本轮只查期刊索引，不依赖外部证明）。给自足较弱常数证明：取固定非负 C_c^infty bump psi(x)>=1 on [1,2]。扩展整数 N 到全 Z，权 psi(N/X) 非负。Poisson 给核 K(theta)=sum_N psi(N/X)e(N theta)，|K(theta)|<<X(1+X||theta||)^-2；证明由 Schwartz Fourier 和对最近整数之外的 O(X^-2) 尾求和（X>=1）。对固定频率，每个距离 c H^-2 的壳带含 O(1) 个其它频率，故绝对行和 <=C X(1+sum_{j>=1}(1+c X j/H²)^-2)<< X+H²。2|v_i v_j|<=|v_i|²+|v_j|² 即得 (49.1.6)。避免 R43 粗几何级数行和额外 log H。真实慢变 C(N/X)=C(1)+int_1^2 C'(t)1_{t<=N/X}dt，以 Minkowski 对 ell²；每个 t 的 N 子集可用全区间静态大筛，故带 C1 cap 同估计。无外相位求导、无新的 p 光滑选择器。

原恢复权 nu_H(p)<<H^-1，且 p 是真素数；Chebyshev prime 计数直接给
\[
\sum_{p\sim H}\nu_H(p)\ll1/L,\qquad \sum_{p\sim H}|\nu_H(p)|^2\ll (HL)^{-1}.
\]
没有在素数子集重归一化。由 (49.1.4) 原物理 Z=1/X sum_p nu sum_r C_r e(Nr/p) 的点值 <=C Delta/L。由 (49.1.6)、(49.1.4–5)，H²>>X，
\[
\|Z\|_2^2\ll \frac{H^2}{X^2}\frac1{HL}(X^{7/20}\Delta L²)(X\Delta)
\asymp \Delta^2 L
\]
（13/20+7/20+1-2=0）。乘点值平方给第四矩 Delta^4/L。两处保留实际素数模数密度，分别供应点值和二阶中的 log；少掉一处或沿用旧 log H 大筛，不能自动得到该节省。

## 5. 原投影与停止

任何原固定子集行选择只减少正 cap，(49.1.1–2) 对选择前 Q 的原实际子源成立。原全行 Q 恢复 a=C-ell_p，ell_p=Z_p^-1 sum C/F；不改 F/Q/Z。A(Delta) 为真实子集，原正包络<=K_env F，R39.1/R42 Ramanujan 消费者给秩一第四矩 O(X^-1/5)，Minkowski 合并。Q=I 无修正。恢复后如另删 r 或乘未知 r 权，不能免费套用 Ramanujan。没有重开 R45 零源或 R47–48 已付款；本轮小 delta 且有效长度不足是此前未付的真实 primitive 域（已有 R43/47 特殊子集不重复扣款）。停止再优化同一 log 截口：须对 Delta 的正幂或更大的短内容真实符号主体引入新算术相消，或真实历史同源映射。原 13/10 全局能量障碍、最终正性与外部条件仍 OPEN。未证明新增子域为主要质量。

check.js 实际运行整数线性方程非零 delta 计数、固定 delta 步长、真实 primitive 整除样本及 harmonic 壳计数、指数核对。有限诊断不证明渐近估计。无 Lean、独立第二审查或同行评审。NOT_PROVED。
