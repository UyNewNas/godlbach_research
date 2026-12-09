# 37.2 Ratios：真实一阶中心化主项与显式参考质量的结算

日期：2026-12-09。数学基线 R36 a4407a905d99e0fbe879884d508bdd286625e6c9，直接 Git 父提交 184f770de0a8ccdd06107a03e376386fde692468（37.1 谱线）。本轮仅 Ratios；37.1 原文件不变，旧被取消 R37–50 不继承。全局 NOT_PROVED。

## 1. 结果与准确边界

全部原 R36 route2/ratios_round36.md §1–5 的固定 N、alpha=8/27、beta=19/27、a0=11/27、L=log N、t=16 log L、delta=t/L、v=4 log t、y=N^(v/t)、u=t/v、ell=log u、原 Omega_N、omega_m、Z_N、A_c、B_c、A_c^kappa、rho_c、J_c、m_c、sigma_c 保留。完整正参考域 C_N={1<c<=D,mu²(c)=1,(c,N)=1}, D<=N^(2/3)；若原 w,chi 排除标签，只在原 ABS 左端置零，不对参考域或 B 任意删权。沿用 R29 (36.1) Z_N=(a0+o(1))delta N S(N) 和 R29 (29.R8–11) 真实粗因子数集中输入。两项上游本轮不重证。S(N)=S2(N) 的定义同历史 round_27/dependencies/ratios_round23.md §1。

令 gamma=log D/L。本轮新证明：
\[
T_0=2\gamma Z_N+o(Z_N),\qquad
T_1=2\sum_{m\in\Omega_N}\omega_m K_D(m)+o(Z_N), \tag{37.2.1}
\]
均对 1<D<=N^(2/3) 一致，其中
\(K_D(m)=\sum_{q\mid m,\ q>y,\ q\ {\rm prime},\ 1<m/q\le D}\log q/\log m\) 是原标签在不放 w,chi 时的正包络，而非用它替换实际 A_c^kappa。另证明实际加权素因子对数分布
\[
\frac1{Z_N}\sum_{m\in\Omega_N}\omega_m
 \sum_{\substack{q\mid m\\q\le N^a}}\frac{\log q}{\log m}
=a+o(1) \quad (0\le a\le a_*<3/8), \tag{37.2.2}
\]
其中 q 为素数，a_* 固定，误差对 a 一致。由此对于任意固定 epsilon>0，若 5/8+epsilon<=gamma<=2/3，
\[
T_1=2\gamma Z_N+o(Z_N),\qquad
\mathcal R_N=T_4-2\gamma Z_N+o(Z_N). \tag{37.2.3}
\]
D=N^(2/3) 时 T0,T1 均为 (4/3+o(1))Z_N。T4 的下界由 Cauchy 和原重合项得 T4>=2gamma Z_N-o(Z_N)，所需匹配上界尚未证明；因此 V_N、V_N^-、ABS 全域和原符号能量都未闭合。没有将 (37.2.3) 用于较小 D，或声称原 w,chi 的加权一阶质量已知。

## 2. 全参考 core 的对数尺度测度

定义非负乘法权
\[
g_N(c)=\mu^2(c)1_{(c,N)=1}f_\delta(c)
\prod_{p\mid c}\frac{p-1}{p-2},
\]
乘积只在奇素数上；由于 N 偶，偶 c 置零。则 m_c=a0 S(N) N g_N(c)/(c L(1-z_c)), z_c=log c/L。先在所有 c>=1 上考察测度
\(\xi_N=t^{-1}\sum_c g_N(c)c^{-1}\delta_{z_c}\)。
对固定 s>0，由 Euler 乘积
\[
t\int e^{-s z}d\xi_N(z)=
\prod_{p\nmid N}\left(1+\frac{p-1}{p-2}(1-p^{-\delta})p^{-1-s/L}\right).
\]
设 b_p=(1-p^-delta)p^(-1-s/L)。与 zeta(1+s/L)/zeta(1+(s+t)/L) 比较：后者局部因子为 1+b_p/(1-p^(-1-s/L))。在 p>=3 时，把两个局部因子换成 1+b_p 的对数总误差均为 O(sum b_p/p)=O(delta)，因 1-p^-delta<=delta log p。删除 p|N 的因子费用至多 O(delta sum_{p|N}log p/p)=O(delta log L)=o(1)；分 p<=L² 与 p>L²，前者用 Mertens 加权素数和，后者 <=L/L²。p=2 同样是 O(delta)。因此
\[
\int e^{-s z}d\xi_N(z)=\frac{1+o(1)}t\frac{\zeta(1+s/L)}{\zeta(1+(s+t)/L)}
\longrightarrow \frac1s. \tag{37.2.4}
\]
所有比较对每个充分大偶数 N 成立，无 N 平均。这里仅需 zeta 在 1 的简单极点（也可由积分比较），和 Mertens sum_{p<=x} log p/p=log x+O(1)。

为自足解释测度极限，取倾斜概率 P_N^ref=d(e^-z xi_N)/int e^-z dxi_N。变量 U=e^-z 属于 [0,1]，由 (37.2.4) 其 j 次矩趋于 1/(j+1)，j=0,1,...。多项式一致逼近连续函数，故 U 弱趋于 [0,1] 均匀律，z 在该倾斜概率下弱趋于指数律 e^-z dz。乘回 e^z 并限制任意有界区间（端点在极限下无原子），得 xi_N([0,b])→b；单调 CDF 和连续极限给任意固定 b_max 内的一致收敛（用固定细网格夹逼后令网格宽度趋零）。删除 c=1 只影响 1/t。即
\[
t^{-1}\sum_{1<c\le N^b}g_N(c)/c=b+o(1)
\quad (0\le b\le b_{\max}), \tag{37.2.5}
\]
误差为一致加性 o(1)，不宣称对趋零宽度的相对误差。

### 2.1 在同一个参考权下支付 J_c

这不是假定真实反射素数的素因子独立。上述倾斜概率是显式平方自由 Euler 乘积上的准确独立 Bernoulli，p|N 的坐标固定 0，其余 p 的纳入率为 b'_p/(1+b'_p)，b'_p=((p-1)/(p-2))(1-p^-delta)p^(-1-1/L)。由于总和有限，乘积概率只含有限个纳入素数几乎必然，精确给出上述整数测度。

对 k_c=# {p>y:p|c}，期望为 ell+O(1)：p 在 (y,N] 的主和由 Mertens reciprocal prime sum 给 log(log N/log y)=ell+O(1)；p^-1/L-1 的误差绝对值和 <=L^-1 sum_{p<=N}log p/p=O(1)；p^-delta<=e^-v，故此误差 O(e^-v(ell+1))；平方纳入率修正、p|N 删除均有界。p>N 的尾 sum p^(-1-1/L)=O(1) 由 Mertens 在 log p 的 dyadic 层求和（层 [2^j L,2^(j+1)L] 的素数倒数和 O(1)，衰减 exp(-2^j)）。方差<=期望。独立 Bernoulli Chernoff 给 P(k_c<=ell/2)<<exp(-c ell)（固定 c>0），例如 E 2^-k<=exp(-E k/2)，再乘 2^(ell/2)。因此 k_c/ell→1，且 ell²/J_c→2 于 L1：在 k>=ell/2 时比例有界、依概率收敛，在 k<ell/2 时最多 O(ell²)，乘指数小尾。此结论可在 z<=3/4 上乘 e^z 回到 xi_N。

在 z_c<=3/4，rho_c/(1-z_c)=1+O(1/L) 且 sigma_c=ell+O(1) 一致；故 sigma_c²/J_c→2 具有同样的加权 L1 控制。在 0<=b1<=b2<=3/4 上由 (37.2.5) 得
\[
\sum_{N^{b_1}<c\le N^{b_2}}\frac{\rho_c\sigma_c^2 m_c}{J_c}
=(2(b_2-b_1)+o(1))Z_N,\qquad
\sum_{N^{b_1}<c\le N^{b_2}}\frac{\rho_c m_c}{J_c}
=\frac{(2(b_2-b_1)+o(1))Z_N}{\ell^2}, \tag{37.2.6}
\]
c 限制平方自由、与 N 互素、c>1，m_c 等参考公式在 c<=N^3/4 原样定义。误差一致，继承 Z_N 归一化。第一式 b1=0,b2=gamma 得 T0；两式亦适用于原域与任意单一对数区间交集。由 R36 A_c^kappa<=C_E rho_c m_c，任何宽度 o(1) 的 log c/L 区间（或固定有限个这样的区间）的**实际原坏标签质量**为 o(Z_N/ell²)，无需 B 供应；这是直接付款而非强充分门改名。若只选某个未知散乱子集，不可由此假设其质量小。

此外参考 T0 在 (153/256,2/3] 的质量为 (53/384+o(1))Z_N。R35–36 讨论的移动 AP 水平之外的父 core 并非显式参考零质量，不能以超出分布范围为由免费删除。此处是参考质量，不是该域实际坏标签的下界。

## 3. 原 T1 的两素数对装载换成真实一阶对数质量

在 m∈Omega_N 令 k=#粗素因子、a_q=log q/log m，sum_{q>y}a_q<=1。每个 B_c 项唯一对应 m 和无序 r,s>y、c=m/(rs)；平方自由与互素保持。J_c=k(k+1)/2，rho_c=a_r+a_s+O(1/L)（中央窗 log m=L+O(1)），sigma_c=ell+O(1)。对 k>=2 定义
\[
W_D(m)=(k-1)^{-1}\sum_{r<s,\ r,s>y,\ 1<m/(rs)\le D}(a_r+a_s);
\]
k<2 置零。W∈[0,1]，逐 m 的 T1 系数为
\(2\ell(k-1)W/(k(k+1))+O(1/k+\ell/L)\)（k>=2），因为全部配对标签和 <=k-1，配对数 <=k(k-1)/2。R29 真实正测度下 k/ell→1、低尾 P(k<ell/2)<<exp(-c ell)；该系数在低尾 O(ell)，故 L1 误差 o(1)。得到 T1=2 sum omega W_D+o(Z_N)，一致 D。

对 k>=3，每个合格单标签 q 与所有其余 k-1 个粗素因子配对都合法（剩余至少一枚粗素数，故 core>1）。故 W_D>=K_D。固定 0<theta<1/12，分不合格 q 的补救伙伴 s 为 s>N^theta 和 s<=N^theta。前者最多 1/theta 个（总对数<=L）；后者若使 pair 合法，必有 D<m/q<=DN^theta。于是
\[
0\le W_D-K_D\le \frac1{\theta(k-1)}
+\sum_{\substack{q\mid m,\ q>y\\ D<m/q\le DN^\theta}}a_q. \tag{37.2.7}
\]
k<3 的真实概率趋零，W,K 有界。第一项在高概率 k>=ell/2 上趋零。第二项的 omega 加权总和 <=sum_{D<c<=DN^theta} A_c。R36 §2 的全 core 上筛证明原样扩到 c<=N^3/4：x_c>=N^1/4，L/log x_c<=4 替代 3，z=floor(x_c^1/8) 的平方筛、z^4 误差、所有局部根数不变，仍 A_c<=C m_c，统一绝对 C。由 (37.2.5) 与 (1-z_c)^-1<=4，该带总质量 <= C'(theta+o(1))Z_N。先固定 theta 取 N 极限，再 theta→0，证明 E|W_D-K_D|=o(1) 一致 D。故 (37.2.1) 的 T1 关系成立。这一过程保留真反射素数；没有假设两次抽取独立，也不把原 w,chi 设置成 1 后宣称原幅度已求出。

## 4. 真反射素数源的标记对数分布：新 BV 消费者

关键是不要把 f_delta 与平方自由另作未知条件。对所有 n 定义 F_delta(n)=mu²(n) f_delta(n)，其 Möbius 卷积系数 h=F_delta*mu 为乘法函数，准确有
\[
h(p)=-p^{-\delta},\quad h(p^2)=-(1-p^{-\delta}),\quad h(p^j)=0\ (j\ge3),\qquad
F_\delta(m)=\sum_{d\mid m}h(d). \tag{37.2.8}
\]
h(1)=1，|h|<=1。不改变原平方自由条件。对固定 0<lambda<1，Rankin 加权 Euler 乘积给
\[
\sum_d\frac{|h(d)|d^{\lambda\delta}}{\varphi(d)}
\ll_\lambda \delta^{-1}. \tag{37.2.9}
\]
证明：p 项第一项为 p^(-1-(1-lambda)delta)(1+O(1/p))；第二项 O(p^(-2+2lambda delta)) 可一致求和（delta→0）。与 zeta(1+(1-lambda)delta) 比较得到。故绝对尾 d>R 的 1/phi 权价 <= C delta^-1 R^-lambda delta。

固定 a_*<3/8，选 eta>1/8 使 a_*+eta<1/2，eta<1/2，再选 lambda<1 使 16 lambda eta>2；可再要求 lambda>1/2。截断 R=N^eta。对实际 m=N-p 的真素数源，d|m,(m,N)=1 只含 (d,N)=1。对 R<d<=N^3/4，Brun–Titchmarsh 给中央 p 的 log p 权和 <=C N/phi(d)，因为 log(N/d)>=L/4。对 N^3/4<d<=N，直接数 m 的倍数 <=N/d 并乘 L。对于每个 m，非负标记 sum_{q|m,q<=N^a}log q/L<=1（一般非平方自由整数也成立）；所以两种尾总价统一
\[
\ll N\delta^{-1}L^{-16\lambda\eta}
+NL\delta^{-1}L^{-12\lambda}
=o(\delta N). \tag{37.2.10}
\]
这里第一项除以 delta N 为 L^(2-16lambda eta)/t²，第二项为 L^(3-12lambda)/t²。采用同一估计支付未标记的分母。没有把总绝对尾当成 o(1) 后忘记除 delta。

在截断后的实际标记和中，模数 n=[d,q]<=N^(eta+a_*)。q 为素数，给定 n 与 q|n，满足 [d,q]=n 的 d 最多两个（n,n/q，后者仅 q 在 n 中一次）；系数绝对值 <=1。因此固定 n 的聚合权绝对值 <=2 sum_{q|n} log q/L<=2 log n/L<=1。经典 Bombieri–Vinogradov 对 reduced residue class 取最大值，对任何固定 eta+a_*<1/2、任意 B>0，中央窗口的 theta 误差和 O_B(N L^-B)。余类为 N mod n，始终 (n,N)=1，没有要求固定余类。可从 psi 版去除 prime powers，也可直接用 theta 版；这里只用真素数 theta。中央窗口由两个端点相减，包含端点误差若用闭区间最多 O(N^(eta+a_*)L) 可吸收。截断后去掉 gcd(m,N)>1 的条件只影响 p|N 的中央素数：N 偶且 p∈[8N/27,19N/27] 时充分大 N 只可能 p=N/2，此时 m=p，n<=N^(eta+a_*)<p，只有 n=1 的未标记项有贡献 O(L)，标记 n>=2 无贡献。于是加权素数和化为
\[
a_0N\sum_{\substack{q\le N^a\\q\nmid N}}\frac{\log q}{L}
\sum_{\substack{d\le R\\(d,N)=1}}\frac{h(d)}{\varphi([d,q])}+o(\delta N).
\tag{37.2.11}
\]
不标记时为 a0 N sum h(d)/phi(d)+o(delta N)。

延长 d 至无穷也要支付原归一化。对 d 固定，
\[
\sum_{q\le N^a}\frac{\log q/L}{\varphi([d,q])}
\le \frac{C+\log d/L}{\varphi(d)}
\]
（q|d 时贡献 <=log d/L；否则 phi([d,q])=phi(d)(q-1)，Mertens 加权和 O(L)）。选固定 lambda'∈(lambda,1)，(1+log d/L)d^lambda delta <=C d^lambda' delta，因 delta L=t→∞。用 (37.2.9) 的 lambda' 版本，尾仍 O(delta^-1 R^-lambda delta)=o(delta)，未标记同理。没有把 [d,q] 错当 d q。

令
\[
P_N=\prod_{p\nmid N}F_p,\quad
F_p=1-\frac{p^{-\delta}}{p-1}
-\frac{1-p^{-\delta}}{p(p-1)}
=1-\frac1{p(p-1)}-\frac{p^{-\delta}}p.
\]
p>=3，F_p>= (p-2)/(p-1)>0；绝对收敛由 delta>0。未标记公式给 Z_N=a0 N P_N+o(delta N)。在标记 q∤N 处局部因子从 F_q 精确变为
\[
H_q=\frac{1+h(q)}{q-1}+\frac{h(q^2)}{q(q-1)}
=\frac{1-q^{-\delta}}q. \tag{37.2.12}
\]
其他局部因子不变。故 (37.2.11) 等于 a0 N P_N sum_{q<=N^a,q∤N} (log q/L)H_q/F_q+o(delta N)。由继承 Z_N>>delta N，有 a0 N P_N/Z_N=1+o(1)。由 F_q=1+O(1/q)，Mertens，
\[
\frac1L\sum_{\substack{q\le N^a\\q\nmid N}}\log q\,H_q/F_q
=a+O(1/t)+O(\log L/L).
\]
其中被删 q^-delta 权和 <=L^-1 sum_q log q/q^(1+delta)=O(1/(L delta))，由 Mertens 分部积分；F_q 倒数误差 O(1/L)，p|N 删除 O(log L/L) 如 §2。全部估计对 a∈[0,a_*] 一致。最后 log m=L+O(1)，把 log q/L 恢复成 log q/log m 的总归一化费用 O(1/L)，因为标记和<=1。证毕 (37.2.2)。

具体 D=N^(2/3) 时 a_*=1/3 可用于固定指数主项；为了覆盖 log m/L 的常数带可选择 a_* 略大于 1/3。示例 a=1/3, eta=7/48, lambda=9/10 给 BV 幂余量 1/48，尾对数余量 1/10；也允许 a_* 比 1/3 大一个固定足够小的数。这些余量并非在 a=3/8 端点仍严格成立。

## 5. 实际消费者、局部付款与四全异剩余

对于 D=N^gamma、5/8+epsilon<=gamma<=2/3，阈值 q>=m/D 的对数指数为 1-gamma+O(1/L)。全部有效 q>y（因为 q>=alpha N^(1/3)）；q=m 的无 core 例由真实 R29 k<=1 的小概率支付。用 (37.2.2) 在该阈值的上下固定可容许指数（也可直接用一致 a）夹逼，加上平方自由原源上 sum_{q|m} log q/log m=1，得 E_{P_N^true}K_D=gamma+o(1)。于是 T1 主项 (37.2.3)。gamma 允许随 N 变化但固定 epsilon；这里 P_N^true=omega/Z_N，不是 §2 参考倾斜概率或 §4 Euler 乘积 P_N。

两个高 core 截点相减亦给对于固定 5/8<gamma_1<gamma_2<=2/3 的原完整壳层，T0,T1 均为 (2(gamma_2-gamma_1)+o(1))Z_N。仅限这种完整区间，任意切口权不享受此减法。

由 R36 D0+D1=o(Z_N) 与精确平方展开：
\[
V_N=T_4-2\gamma Z_N+o(Z_N)
\quad(5/8+\epsilon\le\gamma\le2/3).
\]
特别 D=N^(2/3) 时充分门 V_N=o(Z_N) 等价 T4=(4/3+o(1))Z_N。V_N>=0 已给 T4 下界；上界仍需证明。不能把全域一阶正确解释为二阶集中，也不能把较强 V_N 小量当成原 ABS 的必要条件。可继续直接攻较弱 V_N^- 或原坏标签绝对质量。若要更强 1/t 余量，本轮 o(Z_N) 精度不够，须单独提高。原 signed fiber energy 未触动。

## 6. 跨域准入与停止信号

本轮用概率论指数倾斜、紧区间矩问题/连续函数逼近来支付显式参考质量，独立性仅在准确 Euler 乘积上使用，不在固定 N 的反射素数上虚设独立。外部检索包括 Laplace continuity/Karamata、Mertens、BV/BT；主证明的参考测度收敛自足，不调用额外 Tauberian 黑箱。常规数论输入为经典 Mertens、zeta 简单极点、BV、BT；相关陈述核对入口：
- https://terrytao.wordpress.com/2013/12/11/mertens-theorems/
- https://openmaths.org/courses/NT-DIRL/NT-DIRL-15.html （BV 对最大剩余类及 theta/psi 的定义与定理）
- https://encyclopediaofmath.org/wiki/Brun-Titchmarsh_theorem
- https://arxiv.org/abs/2205.13075 （Laplace continuity 的检索线索；本文不依赖此论文的新增结论）
以上只作为经典工具或方法线索，不声称新外部供应证明了 T4。

停止：
* T0 全参考主项已经取得，不再重复显式质量估算；若要求 o(Z_N/t) 的加性精度须重新量化。
* 当前绝对截断+普通 BV 消费者要同时 eta>1/8 与 eta+a<1/2；在 a>=3/8 时这套充分费用不再给严格余量。停止无意义调整同一截断参数；重开需改进绝对尾、利用真实符号、或合法更长模数分布供应。此为方法预算边界，不是素因子分布本身的不可能定理。
* T4 是本轮下一真实困难：同一 N、两反射素数、完整四全异槽位和原 core 权的匹配上界。普通一阶 BV、Euler 乘积、正质量平均均未提供它；只给常数倍上筛不能支付精确相消。
* 原小 D、任意删标签权、V^-、ABS、原带符号能量、逐偶数两素数正下界均保持开放；不推及其它路线。

## 7. 有限核验和诚实边界

check.py 实际运行（标准库）：500 个除数卷积恒等式、24 个局部因子、32 个真实反射素数标记和的精确有理数 regrouping、345 个配对/窄带不等式、BV 与尾余量端点核验。verification.json 为实际输出。测试局部权使用明确有理替身，不模拟渐近 delta；配对权采用归一化非负有理标签来检验组合不等式；有限验证不代替本文渐近证明。自审检查了 p² 系数、gcd、q|d 的模数重复、尾除 delta、中心闭区间、实际与参考测度区分。未执行 Lean，未获得独立第二审查者、人类同行评审或全局证明验收。本轮只在冻结上游供应下证明上述局部结论；NOT_PROVED。
