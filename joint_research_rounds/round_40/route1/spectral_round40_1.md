# 40.1 谱线：零行列式的真实 Möbius 倍数和与零/近硬窗交叉

2026-12-09. 数学与 Git 基线 231948348380a4a72de531a4bb51c59b1a8de8a0。60/40 是研究重点而非实测算力。仅谱线与 Ratios；导子/P5/P7/四元数按 R37.3–37.5 冻结。全局 NOT_PROVED。

## 1. 原声明域与新结论

沿用 R32 (32.1)–(32.4), R36 (36.3)–(36.4), R37.1, R38.1, R39.1 的明确 canonical matching，固定共同 ND、真实 Lambda(d)mu(n)、固定光滑窗口、原全部 F,Q,Z_p,varpi_p=nu(p)/(X sqrt p)、V_nu=sup_p|varpi_p|。尺度 T=X^(7/40), M=X^(1/2), B=TM=X^(27/40), H=L_f=X^(13/40), p~Qscale=X^(13/20)；各侧尺度仅需固定比例。L_f 为频率尺度，log X 另记 L. 原子 b_alpha=z_1 z_2/(p tau)，z_i 如 R32 (32.2)。令 A 为 R39.1 的非零近 delta 源 (0<|h1 D2-h2 D1|<=p Delta, Delta=X^(3/20)L^6)；令 O 为同一 canonical pre-matching 中全部 h1 D2=h2 D1 的原子。两者保留 p∤h_iD_i，真实完整 Lambda 与 mu。O 不提前加未知历史删点。

本轮证明：
\[
|\mathcal G_{O\leftarrow A}|\ll_\epsilon V_\nu^2 X^{29/20+\epsilon}.\tag{40.1.1}
\]
对称端点亦同；对任意固定配对掩码 |M(alpha,beta)|<=1，包括满足声明域的实际硬窗。这里是逐原子绝对上界。
再令 C_{0,r}(tau)=sum_{alpha in O,row r} b_alpha(tau) 为**完整、可分离固定窗口**的真实带符号零行列式聚合，证明对每个固定 A_0>0
\[
\mathcal V_0:=\sum_p|\varpi_p|^2\int_1^2
 \|Q_p F^{-1/2} C_0\|_2^2+
 \|Q_p F^{-1/2} C_0'\|_2^2\,d\tau
\ll_{A_0} V_\nu^2 X^{8/5}(\log X)^{-A_0}.
\tag{40.1.2}
\]
积分括号含两个项。这个结果达到原局部 8/5 对数预算，但不是严格幂节省至 canonical 全局 13/10 门，也不代表任意零-零硬掩码获得带符号相消。历史实际 SOURCE、完整掩码、其它 delta、非匹配中心化、真实全局外权、条件输入仍开放。

## 2. 零行列式原子的本原分解与正包络

精确 h1 D2=h2 D1, D_i>0, h_i≠0，当且仅当存在唯一 gcd(a,b)=1, b>0, a≠0 和正整数 k_i 使 (h_i,D_i)=k_i(a,b)。行条件为 a=rb mod p。实际 p∤a b k_i。令 K=B/b，固定比例 D_i~B 给 k_i~K；K>=固定正数、K<=C B。对 K 作二进区间分层（最小层可从固定正常数开始），J=1 或 2^j>=2 标记 1+|a|K/L_f 的二进尺度。对固定层，
\[
b\ll B/K,\quad |a|\ll L_fJ/K,\quad K\ll L_fJ .
\]
最后条件由 a 非零；每个本原方向乘数配对 O(K²)，每个 D 的真实 Lambda 标签重数 O(1)（R38.1 §5，固定 d 窗内每基素数最多固定个，最大素数幂的乘积整除 D）。每个原子 C^1 范数 O_A(L² J^-A)，H1 H2/p~1，来自 R39 P11 对真实固定窗口的 Schwartz 衰减。原正包络 O_r=sum||b_alpha||C1 仍 <=K_env F_r, K_env<=4 (R32 (32.4)). 为方便引入方向计数上界 Pbar_r，只在估计中使用，不替换 F 或实际原子。

所有行合计的本原方向数至多 O(B L_f J/K²)：b 与非零 a 的整数区间计数（若任一上界小于1则空；K 接近常数也无碍）。固定 r 时由 R32 Lemma32.1 的本原点角序计数：
\[
\#\{(a,b)\}\ll 1+B L_f J/(pK²).
\]
于是每 K,J 层正总量和逐行上界分别为 O_A(B L_f L² J^{1-A})、O_A((K²+B L_f J/p)L² J^-A)。对 O(log X) 个 K、全部 J>=1 以 A>5 求和，使用 K<<L_fJ：
\[
\sum_r O_r\ll X L^3,\qquad O_r\ll X^{13/20}L^3. \tag{40.1.3}
\]
更精确地，可用 Pbar_r=sum_{primitive dirs} K² L²(1+|a|K/L_f)^-A 的常数倍上界（对两侧固定尺度比例统一），同样满足 (40.1.3)。短方向 K<=X^(1/4) 部分 Pbar_r^sh 还满足
\[
\sup_r Pbar_r^{sh}\ll X^{1/2}L^3,\quad \sum_rPbar_r^{sh}\ll XL^3.\tag{40.1.4}
\]
这不是把非零行列式的格点密度直接移植给共线点；没有截掉任何频率尾，J 的无限级数已付。p|D 不会出现在原支持内，因为 d,n 分别小于 p。负 a 和两侧所有实际标签均保留。

## 3. 直接支付原零/非零近 delta 硬配对

R39.1 (39.1.3) 给 A_r<<X^(1/2+eps), A_r<=K_env F_r；R37.1 的中小删量及 R36 高尾给**全体坏行** |B_bad|<<X^(183/800+eps)，好行 F_r>>X^(7/10)，Z_p^-1<<X^(1/20)。这些在同一冻结 ND/固定 tau* 范围继承。原投影 Q_p=I-gg*/Z_p, g_r=F_r^-1/2。对任意固定硬掩码绝对值<=1，由 H1 Cauchy 逐原子后按行求和：
\[
|\mathcal G_{O\leftarrow A,p}|
\le 2|\varpi_p|²\left(\sum_r O_r A_r/F_r
+ Z_p^{-1}(\sum_r O_r/F_r)(\sum_s A_s/F_s)\right).
\]
好行恒等部分（单 p）价 X^(1+1/2-7/10+eps)，坏行用 O_r/F_r<=K_env，价 X^(183/800+1/2+eps)。低模的两项和分别为 X^(1-7/10+eps)+X^(183/800+eps)、X^(13/20+1/2-7/10+eps)+X^(183/800+eps)。乘 Z^-1、模数个数 O(X^(13/20))，总指数：
- 好行恒等 29/20；坏行 1103/800；
- 低模 13/20+1/20+3/10+9/20=29/20。
Q=I 时低模删去。吸收 L^C 得 (40.1.1)。不要求掩码正定，也不从真实有符号和中删去负贡献。零-零任意硬掩码绝对值界只得到 X^(8/5)L^C；不可领取后述带符号节省。

## 4. 长本原方向上的真实 Möbius 相消

### 4.1 统一互素 Möbius 和

经典无条件 zeta 零点自由区给 M(x)=sum_{j<=x}mu(j)<<_A x(log(2x))^-A，每固定 A（例如 Koukoulopoulos, The Distribution of Prime Numbers, 2019, Exercise 8.4 的经典 Mertens 界；这里只用其较弱对数形式，不需要 GRH 或字符均匀零区）。本轮将其扩展为足够的统一互素版本：固定 C,c>0, b<=X^C, Y>=X^c, Y<=X^C,
\[
\sum_{j\le Y,\ (j,b)=1}\mu(j)\ll_{A,C,c}Y(\log X)^{-A}.\tag{40.1.5}
\]
证明 μ(j)1_(j,b)=1 = μ * 1_{d|b^∞} 的 Dirichlet 卷积（左侧意为带互素指标），按 d<=sqrt Y 和余尾拆。前者使用 M(Y/d)，乘 prod_{p|b}(1-1/p)^-1=b/phi(b)<<log(2X)，选择更高 log 指数。后者用 |M(Y/d)|<=Y/d、Rankin 估计
\[
\sum_{d|b^\infty,\ d>\sqrt Y}1/d
\le Y^{-1/4}\prod_{p|b}(1-p^{-1/2})^{-1}
\le Y^{-1/4}\exp(O_C(\sqrt{\log X})).
\]
最后一步将 p<=log X 用全部整数平方根倒数和，p>log X 用 ω(b)<=C log X/log2；有限小素数常数吸收。故为严格幂小量，证毕。仅用 zeta 的经典 Mertens 界，无 Dirichlet L 的 Siegel 零问题。这种乘法支持卷积与本原方向缩放相结合是本轮新增使用点。

### 4.2 保留完整 Lambda 与 mu 的逐方向聚合

在同一明确 O 源上，对固定 primitive (a,b)，两侧因子完全分离：
\[
S_i(a,b;\tau)=\sum_{k:\,bk\asymp B_i}\sum_{d|bk}
\Lambda(d)\mu(bk/d)\rho_i(d/T_i)\eta_i(bk/(dM_i))
\widehat F_i(ak/p;bk,\tau).
\]
实际非零固定窗口决定支撑，无额外复杂 k 掩码；p∤a b 可提前限制，p∤k 自动由原 d,n<p 得到。完整零源的 C0 是同一行所有 S1 S2/(p tau) 之和。注意 d 可为任意真实素数幂，未把它当素数。

若 K=B/b>X^(1/4)，固定 d~T、g=gcd(b,d)，则 d|bk 等价 k=(d/g)j；n=(b/g)j。准确
\[
\mu(n)=\mu(b/g)\mu(j)1_{(j,b/g)=1}.
\]
若 b/g 非平方自由，两边皆零。j 在固定比例 Y_d=K g/d 区间内，Y_d>>X^(1/4-7/40)=X^(3/40)，且 <=C B。对 j 上的前缀和使用 (40.1.5)（若在正比例区间，前缀为两个 Mertens 和的差）。固定 d 后，光滑权与其 τ 一阶导数的 sup 与沿 j 的总变差均
\[
\ll_A H_i (1+|a|K/L_f)^{-A}.
\]
理由：R39 P11 的 D∂D、h∂h 和普通 τ 导数，D,h 随 j 成比例，j 在固定正比例区间；h∂h 多出 |a|K/L_f 由更高固定 Schwartz 阶吸收。∫dj/j 有固定上界，η 同理。硬端点固定区间只增加两次 sup；任意复杂删点不在此论证内。Abel 求和后
\[
\|S_i\|_{C^1}\ll_A H_i K (1+|a|K/L_f)^{-A}L^{-A}
\sum_{d\asymp T_i}\Lambda(d)\gcd(b,d)/d.
\]
指数 A 可任意固定取大。最后和 O(L)：对基素数不整除 b 的 d 用 Chebyshev sum Lambda(d)/d=O(1)；对基素数 q|b，每个固定比例 d 窗中至多 O(1) 枚 q^j，g/d<=1，故其总价 O(sum_{q|b}log q)=O(log b)。因此长方向乘积（含 τ 导数）/p tau 具有任意 log 节省：
\[
\|S_1 S_2/(p\tau)\|_{C^1}\ll_{A} K²(1+|a|K/L_f)^{-A} L^{-A}.
\tag{40.1.6}
\]
比 §2 的方向正包络多任意对数节省。没有将 μ(n) 当成平滑函数，也没有假设双 Möbius 独立；相消发生在每个固定 d 的真实长倍数和上。若原额外掩码耦合 k1,k2 或按复杂算术条件删 j，S1S2 分离不成立，不能沿用。

## 5. 接入原局部投影能量

在固定好行 G，F_r>>X^(.7)。用 §2 短方向 Pbar^sh 的 sup 与 sum，得 sum_r |C0^sh|_{C1}²<<X^1.5 L^6。长方向用 (40.1.6) 及 §2 全方向上界，sum_r |C0^long|_{C1}²<<_A X^1.65 L^-A。这里先取 Schwartz 阶>=6，独立选择 Mertens log 指数足够大以支付 L^3；任意固定所需 A 均可。坏行不需要同样的符号收益，由实际正包络 |C0|+|C0'|<=O_r<=K_env F_r 及 (40.1.3)，每行能量 <=K_env O_r<<X^.65 L^3。投影 Q 是固定正交投影，能量收缩；原 Q/F/Z 无重选。按模数合计：
\[
\mathcal V_0\ll_A V_\nu²\left(X^{29/20}L^6+X^{8/5}L^{-A}+X^{1223/800+\epsilon}\right).
\]
坏行指数 13/20+183/800+13/20=1223/800，小于 8/5。取足够小 epsilon，吸收固定对数得 (40.1.2)。此为完整 canonical 零行列式有符号聚合，不是任意硬掩码 Gram。若实际消费者正好完整零-零聚合则可用；不能用聚合能量抵消替代尚未恢复的原独立硬窗。也未声称其能量达到 R38.1 的 13/10 全局充分门。

## 6. 全局、停止和文献检查

(40.1.1) 的 29/20 与 (40.1.2) 的 8/5 均为局部价格。R39.1 的实际外权对账 w_p=Qscale nu(p)（若沿用同一个 C）与未恢复历史 SOURCE 问题原样开放。尝试按本原斜率作加法互易 e(N a b^-1/p)=e(-N a p^-1/b)e(Na/(bp))；若想在 p 上进一步抵消，需实际 nu(p) 和 p 依赖 Fourier 幅度的合法供应，不能对未知有界 nu 免费使用素数 AP 或无权 Kloosterman 界。因此不登记全局增量。经典 Mertens 上界的文献线索：Koukoulopoulos 2019 Exercise 8.4；检索 https://mathoverflow.net/questions/293738/best-estimate-of-the-mertens-function-without-assuming-the-riemann-hypothesis 只用于定位经典零区，未把论坛当新算术证明。互素卷积的相关检索 https://arxiv.org/abs/2610.17720 只读摘要/索引，本稿 40.1.5 独立推导，不调用该预印本的定理。几何部分用冻结 R32 自足角序计数。

停止：声明域内不再重复 O-A 硬窗计数、完整平滑 O 的局部 8/5 对数预算；不要宣称未知删点的零-零掩码已付，或把任意对数节省冒作 13/10 的幂节省。重启：历史 SOURCE 与实际外权/全局合成，实际复杂零-零掩码若存在，远 delta 和非匹配中心化项，真正双 Möbius 基底协方差。完整逐偶数正性、有限阈值及全部条件输入未解决。三条冻结路线不动。

有限诊断 check.js 实际执行：互素卷积、真实素数幂的倍数分解、primitive boxes、零行列式有序对分组及精确指数。有限替身权不证明渐近 Möbius 相消。未运行 Lean、独立第二审查或同行评审。NOT_PROVED。
