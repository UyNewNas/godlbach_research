# 38.2 Ratios：原四全异项的短因子截断，直接支付双大因子区域

日期 2026-12-09。数学/Git 基线 48ff0b0e05a9684243a56b69e55ad499096dcf1a。严格继承 R36 Ratios 与 R37.2，固定每一个充分大偶数 N，不平均 N。全局 NOT_PROVED。保留实际 w,chi 标签、原 Z_N 与原反射素数。其余三线冻结。

## 1. 新结果与原量

原 L=log N, t=16 log L, delta=t/L, v=4 log t, y=N^(v/t), u=t/v, ell=log u。alpha=8/27,beta=19/27,a0=11/27；x_c=N/c, h_c=log x_c, 1<c<=D<=N^(2/3)，c 平方自由与 N 互素。R36 的
\[
B_c=\sum_{\substack{y<r<s\ {\rm prime}\\crs\in\Omega_N}}\omega_{crs},\quad
m_c=a_0 f_\delta(c)\mathfrak S_2(cN)x_c/h_c,\quad
a_c^*=\rho_c/(J_c m_c),\quad \sigma_c=\log(h_c/\log y-1)
\]
与原 A_c,A_c^kappa,G_bad 不改。R37.2 (37.2.6) 在完整原参考 core 域给 sum rho_c m_c/J_c=O(Z_N/ell²) 一致 D，继承该归一化与 R29 集中输入。本轮不重证它们。T4 是 R36 (36.11) 有序、四粗素数全异、两枚真反射素数的原二阶项。

新证明全 c 一致
\[
B_c\ll \ell m_c,\qquad
B_c^{>R}\ll (1+\log(1/\epsilon_N))m_c,
\quad R=N^{\epsilon_N},\quad \epsilon_N=e^{-\sqrt\ell},
\tag{38.2.1}
\]
其中 B_c^{>R} 是两枚粗素数都大于 R 的真实原子。定义 B_c^S=B_c-B_c^{>R}，T4^S 在每对真实无序素数对中要求较小素数<=R，其余原条件和权重完全不变。则
\[
0\le T_4-T_4^S\ll Z_N/\sqrt\ell=o(Z_N).
\tag{38.2.2}
\]
并支付 T1、完整平方 V_N 和单侧 V_N^- 的相应截断误差 O(Z_N/sqrt ell)。因此 R37.2 大 core 区间的充分门可直接只攻短因子四全异项，D=N^(2/3) 时仍需 T4^S<=4 Z_N/3+o(Z_N)。原核心上界没有证明，本轮未支付全域 ABS 或 signed fiber energy。

## 2. 保留同一固定 N 的统一上筛

固定原 c 与较小素因子 r。若真实项非空，则 r∤cN 且 y<r<=sqrt(beta x_c)。置 X'=x_c/r; 有 X' >= sqrt(x_c/beta) >> N^(1/6)，s∈[alpha X',beta X']，s 与 N-crs 均为真实素数，且 N-crs 位于原中央窗。两线性形式乘积 s(N-crs) 在素数模 q 的根数准确为 1 若 q|crN，否则 2；理由 gcd(cr,N)=1，N 偶。此处使用 R36 (36.5)–(36.8) 的有限 Selberg 上筛证明，参数改为 z=floor((X')^(1/8))。两枚真素数均>z，CRT 根数误差与增长系数 cr 无关，平方自由筛模数的误差 O(z^4)=O((X')^(1/2))。R36 证明 G(z)>> (log z)^2/S2(crN) 的 Euler 乘积/Markov 下界同样统一，所以
\[
\#\{s\in[\alpha X',\beta X']:s,N-crs\ \mathrm{prime}\}
\ll \frac{\mathfrak S_2(crN) X'}{(\log X')^2}.
\tag{38.2.3}
\]
这里删去 s>r、原平方自由与其它额外限制只用于正上界；不宣称这两线性形式有正下界。R36 证明并不要求 c'<=N^(2/3) 本身，只需要 X' 正幂增长、两枚素数大于 z 及统一根数；这里 X'>=N^(1/6) 满足它。S2(crN)=S2(cN)(r-1)/(r-2) <=2 S2(cN)，因为 r>y→infty 且 r∤cN。log X' >= h_c/2-O(1)；L/h_c<=3。真实权 omega_crs <= L f_delta(c)（没有改权，只在非负上界使用）。故固定 r 的贡献
\[
\sum_s\omega_{crs}\ll
L f_\delta(c)\mathfrak S_2(cN)\frac{x_c}{r h_c^2}
\ll m_c/r.
\tag{38.2.4}
\]
对原合法 r 求和，经典 Mertens 素数倒数和给
\[
\sum_{y<r\le\sqrt{\beta x_c}}\frac1r
\le \log(\log N/\log y)+O(1)=\ell+O(1).
\]
若 R=N^epsilon_N，epsilon_N=e^-sqrt ell，则 epsilon_N→0、epsilon_N/(1/u)=exp(ell-sqrt ell)→infty；所以 y<R<N^(1/6) 充分大 N 成立，R→infty。若 r>R，则
\[
\sum_{R<r\le\sqrt{\beta x_c}}\frac1r\le \log(1/\epsilon_N)+O(1).
\]
空和取0，不需要下限与上限有序时强行使用负的 Mertens 差。两式与 38.2.4 证明 (38.2.1)。

## 3. 真正的二阶消费者

令 E_c 是原 B_c 的真实边集合（无序 r<s），E_c^S=E_c cap {r<=R}。B_c^S 仅是原和的子集；不替换原 ABS。R36 的 T4 及 T4^S 用相同有序对、完全不同粗素数的限制和 a_c^*，删去至少一边属于 E_c\\E_c^S 的非负配对。准确有
\[
0\le T_4-T_4^S
\le \sum_c a_c^*(B_c^2-(B_c^S)^2)
\le 2\sum_c a_c^*B_c B_c^{>R}.
\tag{38.2.5}
\]
用 38.2.1 与 R37.2 (37.2.6)，得到
\[
\ll \ell(1+\sqrt\ell)\sum_c\rho_c m_c/J_c
\ll Z_N/\sqrt\ell.
\]
这直接支付真实四全异相关中的一个区域，不是使用独立素数模型，也不要求删除的 B_c 质量逐 core 有渐近式。两类重合项仍由 R36 D0+D1=o(Z_N/t^B) 支配；截断后只减少非负项。对 T1，差为 sum a_c^* sigma_c m_c B_c^{>R}，sigma_c=ell+O(1)，同阶上界。完整平方 V_N^S=sum a_c^*(B_c^S-sigma_c m_c)^2 与 V_N 的绝对差<=sum a_c^* B_c^{>R}(B_c+B_c^S+2 sigma_c m_c)，也是 O(Z_N/sqrt ell)。单侧亏损定义 V_{N,S}^-=sum a_c^*(sigma_c m_c-B_c^S)_+²，利用正部1-Lipschitz 与 0<=(sigma m-B)_+<=sigma m，得到
\[
0\le V_{N,S}^- - V_N^-\le 2\sum_c a_c^*\sigma_c m_c B_c^{>R}\ll Z_N/\sqrt\ell.
\tag{38.2.6}
\]
因此原 V_N^-=o(Z_N) 当且仅当截断 V_{N,S}^-=o(Z_N)，在冻结 R36 充分转移内可继续用后者攻原 ABS；也可直接利用 B_c^S<=B_c，在原坏 c 上 B_c^S<eta A_c。不能把这个强充分门说成 ABS 的必要条件。若原需要额外 1/t 速率，当前误差 O(Z_N/sqrt ell) 不够，须重新定量。更一般地只要 log(1/epsilon_N)=o(ell)、epsilon_N→0、R>y，费用为 O(Z_N(1+log(1/epsilon_N))/ell)。不可免费把 R 降为 y^O(1)，因为此时 log(1/epsilon_N)~ell，费用不再是小量。

## 4. 缩减后的剩余硬域

在每对保留的 r<s 内，r<=R=N^{o(1)}，s>=alpha x_c/R>=alpha N^(1/3-o(1))。对充分大 N 有 R<s，故 T4^S 的四全异条件等价于短 r≠r' 和长 s≠s' 两项，短长之间自动不同；反射值 N-crs,N-cr's' 始终真素数、原权、同 N、原 core 保留。这里只自动清除短长角色碰撞，不把两对独立化。D=N^(2/3) 时由 37.2.3 及 (38.2.2)
\[
\mathcal R_N=T_4^S-\tfrac43 Z_N+o(Z_N).
\]
由 V_N>=0 与 R36 重合项小量有 T4^S>=4Z_N/3-o(Z_N)。本轮上筛 (38.2.1) 只能推出 T4^S<=C Z_N，常数不是所需4/3。对于固定 5/8+epsilon<=gamma<=2/3，4/3 改为2gamma；其余 D 只继承 37.2 的准确未求值 T1，不强行外推。

## 5. 新工具搜索与停止

查询了固定 N 的两线性形式 Selberg 上筛、半素数小因子、二元 Goldbach 算术级数。Green–Tao, Restriction theory of the Selberg sieve, https://www.numdam.org/item/JTNB_2006__18_1_147_0/ ，与 Kedlaya 上筛讲义 https://kskedlaya.org/ant/chap-selberg.html （索引/摘要级本轮重查）；实际证明使用 R36 已写出的有限 CRT/二次型推导，不依赖新黑箱。另查 The Goldbach Conjecture With Summands In Arithmetic Progressions, https://academic.oup.com/qjmath/article/73/4/1375/6576399 （摘要级）；其几乎所有剩余类/中心的结论不能免费替换本稿逐偶数 N 的双反射相关。将短因子看作矩阵的列标签、再用 low-rank 或采样估计，仍需要同一个 c 的长素数与反射真素数的联合输入。仅有短因子小、单边际 BV 或固定 a 分布，不能保证逐 core 供给；c r 仍可能>N^(1/2)，不可默认 BV 覆盖。未找到满足该原量及权重的现成渐近上界。跨域使用的是截断误差稳定性与单侧损失的 Lipschitz 估计，实际付款由上筛与原参考质量完成，不虚设独立性。

停止重复全参考 T0、已付大 core T1、D0/D1、双大因子域；除非需要更强 1/t 精度。重开只攻短 r,r'、长 s,s'、同 N 两枚反射素数、完整原 a_c^* 权的 T4^S 匹配上界，或较弱的真实 V^-_{N,S}=o(Z_N)/直接 ABS。原 signed fiber energy 继续独立开放。没有改动冻结三线，没有宣布 Goldbach 无条件证明。

有限诊断 check.js 已实际执行：真实中央反射素数、有限 core、正整数替身权、截断、四全异和正部损失不等式，以及逐素数根数；输出 verification.json。它不模拟渐近 f_delta 或核验无限素数相关；一般证明如上。无 Lean、独立第二审查或人类同行评审。
