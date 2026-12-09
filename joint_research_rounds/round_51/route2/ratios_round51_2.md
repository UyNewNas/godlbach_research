# 51.2 Ratios：共同 core 的精确 Beta 积分权与加权双反射筛接入

日期 2026-12-09。数学/Git 基线 5919c18a622ca62d9f8a2ca7ddad578b46bcd621。固定每个充分大偶数 N，原 R36/R38–50 的 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,m_c,a_c^*,D<=N^(2/3)、完整小因子历史、原 ABS 及 signed fiber energy 不变。其它三线冻结。NOT_PROVED。

## 1. 尝试直接估计原 T4^sep，不增设必要门

继承 R50 的 gcd 切换。真实 quotient u=rs,v=r's' 是原四枚互异粗素数的两组恰 E2，(u,v)=1,(N,uv)=1，u!=v，保留原短长分离。共同 c 满足原平方自由、(c,Nuv)=1、1<c<=D、cu,cv 在中央窗、N-cu,N-cv 都是真素数。对 fixed u,v，将 c 限制在上述真实窗口交集 I_uv，并记 P=N-cu,P'=N-cv。由于 original f_delta(cu)=f_delta(c)f_delta(u)，原有序 pair 的全部归一化权精确为
\[
a_c^*\omega_{cu}\omega_{cv}
=\frac{f_\delta(u)f_\delta(v)}{a_0 N\,\mathfrak S_2(N)}
\,c h_c \rho_c\log P\log P'\,
\frac{f_\delta(c)}{J_c}\prod_{q\mid c}\frac{q-2}{q-1}.
\tag{51.2.1}
\]
这里 h_c=log(N/c), a_0=11/27, 由于 (c,N)=1,N 偶，c 奇且 S2(cN)=S2(N) prod_{q|c}(q-1)/(q-2)。没有删原 c 权。原 J_c=(k_c+2)(k_c+3)/2，k_c=#q>y dividing c。用 Beta 积分恒等式
\[
\frac1{J_c}=2\int_0^1 z^{k_c+1}(1-z)\,dz .
\tag{51.2.2}
\]
定义非负乘法函数
\[
G_z(c)=\mu^2(c)1_{(c,Nuv)=1}f_\delta(c)z^{k_c}
\prod_{q\mid c}\frac{q-2}{q-1},
\]
在偶 c 上置零，z=0 时 z^0=1。它在每个素数幂上介于0与1，且在互素整数上完全乘法分解，亦满足全整数次乘法（重复素因子左侧为零）。于是原 T4^sep 准确重组为
\[
\frac{2}{a_0N\mathfrak S_2(N)}
\sum_{u,v\text{ original quotient pairs}} f_\delta(u)f_\delta(v)
\int_0^1 z(1-z)\!
\sum_{c\in I_{uv}}G_z(c)c h_c\rho_c\log P\log P'\,1_{\{P,P'\in\mathbb P\}}\,dz .
\tag{51.2.3}
\]
I_uv 包含原 core cap 及两份中央窗，实际额外 c 过滤保留在 I_uv 或其指标内。两枚真实反射素数仍必须同时成立。此积分来自原权而非新概率独立假设。尝试以这种非负乘法函数表示进入一般加权多项式相关上筛。

## 2. 实际局部密度不能独立于 u,v

对素数 q，记 gamma_q=G_z(q)。若 q|Nuv，则 gamma_q=0。对有限局部筛约束，精确计算模 q² 的 c 权（squarefree c、(c,Nuv)=1、两反射都不被 q 整除）：
- 若 q|N，则 (q,uv)=1，两反射均只有 c=0 mod q 被禁，局部密度 (q-1)/q。
- 若 q|uv，则 q∤N，且 q 仅整除一个 quotient；c=0 和另一反射的一个非零根被禁，密度 (q-2)/q。
- 若 q∤Nuv，则 c=0 不使两反射被 q 整除；在单位 c 中被禁根数 nu=1 (q|u-v) 或2 (q∤u-v)。单位权为1，c divisible q but not q² 的权为 gamma_q，故准确局部密度
\[
\frac{q-1-\nu}{q}+\frac{q-1}{q^2}\gamma_q .
\tag{51.2.4}
\]
特别 q=3,3∤N，充分大 y>3 时 3∤uv。若 u,v 模3不同，两个非零 c 根全部被禁，c 必为3倍数；局部权为 (1-3^-delta)/9（q<=y，无 z 因子）。若 u,v 模3相同，局部权为 1/3+(1-3^-delta)/9。这个差异来自真实原筛条件，不是对实际素数概率独立的陈述。因 delta→0，不能在固定 u,v 上把带权 c 的局部主项当作与 u,v 无关的相同参考值。它只说明此次加权 c 切换必须保留局部耦合；没有把该恒等式算成新 ABS 付款或新必要门。

## 3. 实际加权上筛尝试与未付的精确常数

先检验普通 Selberg 上筛对 fixed u,v 的 c 消费者。两反射线性式 N-cu,N-cv 的局部根数为1 当且仅当 q|Nuv(u-v)，否则2（由 (u,v)=1,(N,uv)=1）；q=2 属于前者。对 dyadic c~C,N^1/2<=C<=N^(2/3)，实际区间 I_uv∩[C,2C] 长<=C，取 z_s=floor(C^(1/8))，两反射素数均 >>N>z_s。R36 (36.6–8) 的自足 Selberg 主二次型和整数余项计算按这一根数完全适用，给 uniform cap
\[
\#\{c\in I_{uv}\cap[C,2C]:P,P'\text{ prime}\}
\ll C\,\mathfrak S_2(Nuv|u-v|)/(\log C)^2 .
\tag{51.2.5}
\]
只在非负上界中删除其它 c 条件；常数独立 u,v,N。该 cap 未含 G_z。若粗略用 G_z<=1，原 (51.2.3) 的 c 权外因子至多 O(C L^3/N)（S2(N) 有正下界）。每个 quotient u 的实际范围 ~N/C，r∈(y,R],R=N^o(1)，其长素数 s 的 Chebyshev 计数给 quotient 总数 O((N/C) ell/L)，因为 log s≫L，sum_r 1/r<<ell。两边乘积及 (51.2.5) 至多给每 dyadic C 的粗 cap O(N ell² loglog N/L)，这里用了 D'=Nuv|u-v|<=N^O(1) 的 S2(D')<<loglog N（按 q<=log N 与其余 q 分开，用经典 Mertens）。O(L) 个这样的 dyadic C 的 cap 不是原所需匹配上界；甚至不改进原 R38 已得 O(Z_N)。这不是实际 T4 的下界，不能据此否定原 ABS。必须保留 G_z 的实际权而不能把它以1代替后领取付款。

进一步核对 Henriot, Nair–Tenenbaum bounds uniform with respect to the discriminant (2012), https://arxiv.org/abs/1102.1643 的可读正文 Theorem 3, Corollary 1，以及正式 2014 erratum https://doi.org/10.1017/S0305004114000280 的公开 Extract；本次未取得勘误完整定理正文，不能将旧 sharpness 声明当正确新结果。另读 *Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*, https://doi.org/10.1007/s00222-026-01408-6 的 Lemma 8.3；其非负乘法相关的 correct-order upper bound 保留判别式费用与隐常数，原陈述正系数/截距条件也不直接等于本题负斜率 N-cu。此次候选是三个原多项式 c,N-cu,N-cv 的绝对值相关，对后两项以无小素因子的乘法上界替代真素数（仅用于上界），第一项用 (51.2.2) 的 G_z。系数增长、负斜率、判别式与原不平衡窗口需核准完整统一定理；即使获得这种 weighted correct-order bound，也不是 T4^sep<=2 gamma Z_N+o(Z_N)（D=N^(2/3) 时 4Z_N/3+o(Z_N)）的匹配常数。未取得能支付该中心化上界的带符号余项或实际下亏损供应；不登记任何外部定理为新增证明输入。

## 4. 停止与证据

NEW_PAID_ABS=0。保持 R42–50 原停止/重启：此次停止以非负乘法上筛及局部乘积直接替代原匹配常数；原逐固定 N 的真实 B coverage、T4^sep/V^-、ABS 或原 signed fiber energy 仍 OPEN。没有新增必要门或替代目标，没有断言所有 weighted sieve 或 core switching 方法不可能。若取得保留 (51.2.3) 的真实算术相关及足够匹配常数，或原直接下亏损估计，才计核心进展。有限 check.js 核验 Beta 积分有理恒等式、模 q² 局部根数和正有理替身权；不是原渐近 f_delta 或真实素数相关验证。未运行 Lean，无独立第二审查或同行评审。NOT_PROVED。
