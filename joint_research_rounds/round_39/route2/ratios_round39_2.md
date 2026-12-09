# 39.2 Ratios：精确软平方自由筛与 BV，扩展真实中心化一阶质量到平方根端点

日期 2026-12-09。数学/Git 基线 57e897e9de655ff0d0614372f54eb845bc51850e（R38）。固定每个充分大偶数 N；保持 R36/R37.2/R38.2 原 core、真实反射素数、原 w,chi、原 ABS 与 signed fiber energy。NOT_PROVED；四全异 T4^S 的匹配上界仍开放。

## 1. 新结论与旧边界

沿用 L=log N, t=16log L, delta=t/L, v=4log t, y=N^(v/t), u=t/v, ell=log u, alpha=8/27,beta=19/27,a0=11/27。真实源 Omega_N={m:N-m in [alpha N,beta N] cap P,mu²(m)=1,(m,N)=1}, omega_m=log(N-m) f_delta(m), Z_N=sum omega_m，f_delta(m)=prod_{p|m}(1-p^-delta)。R37.2 的参考质量 (37.2.6)、配对到单标签 (37.2.1)、R29 的 Z_N>>delta N 与集中性均继承。D=N^gamma<=N^(2/3)，B_c^S 与原 T4^S 继承 R38.2 的短长截断，不变原权。

R37.2 的绝对除数尾与 BV 要 eta>1/8, eta+a<1/2，故只证 a<3/8。新方法精确利用 f_delta 与平方自由支持的正乘积结构，不修改 delta、t 或原源，证明
\[
\boxed{\frac1{Z_N}\sum_{m\in\Omega_N}\omega_m
\sum_{\substack{q\mid m\\q\in P,\ q\le N^a}}\frac{\log q}{\log m}
=a+o(1)\quad(0\le a\le 1/2),}\tag{39.2.1}
\]
误差在整个固定区间一致。端点通过原 A_c 包络的窄带夹逼，不宣称 BV 能控制恰好平方根或超过平方根的模数。由此
\[
\boxed{T_1=2\gamma Z_N+o(Z_N),\qquad
V_N=T_4^S-2\gamma Z_N+o(Z_N)
\quad(1/2\le\gamma\le2/3).}\tag{39.2.2}
\]
R38.2 的截断误差已付，因此 T1^S 同主项；新增的是原 1/2<=gamma<=5/8 范围的一阶中心化，而不是 T4 的匹配上界。本轮同时给出真实短因子供应在该完整区间上的非平凡参考质量比例下界，但这不是原 A^kappa 加权 ABS 小量。

## 2. 精确软平方自由权的截断：相对误差，不付 delta^-2

令 z=N^(1/sqrt(t))。对一般 m<=N 先保留与 N 互素的条件，设
\[
F_z(m)=\prod_{\substack{p\mid m\\p\le z}}(1-p^{-\delta})
\prod_{\substack{p\le z\\p^2\mid m}}0.
\]
空乘积为1；即只要求小 p 平方自由。若无 p>z 的平方整除 m，则原 F(m)=mu²(m) f_delta(m) 和 F_z(m) 满足
\[
(1-\epsilon_t)F_z(m)\le F(m)\le F_z(m),\qquad
\epsilon_t=\sqrt t\,e^{-\sqrt t}=o(1).
\tag{39.2.3}
\]
理由：p>z 的不同素因子至多 L/log z=sqrt t 个，各 p^-delta<=exp(-sqrt t)；用 prod(1-x)>=1-sum x。这个逐 m 乘法比较不受 F_z 的小均值影响。若存在 p>z 的平方因子，原 F=0；全部中央真反射素数对应的 m 都是不同整数，直接去掉素性与其它条件仅用于正上界：
\[
\sum_{\substack{m\le N\\\exists p>z,\ p^2\mid m}}\log N\ll NL/z=o(\delta N).
\tag{39.2.4}
\]
无论是否带标记 sum_{q|m}log q/L<=1，均付同一尾。故可先对原正权的 F_z 计算主项，再由相对误差及 (39.2.4) 恢复原 F。也可直接以继承 Z_N>>delta N 从 (39.2.3)–(39.2.4) 得小权总量 Z_z=(1+o(1))Z_N，不会把 O(e^-sqrt t) 的绝对误差误除 delta。

## 3. 精确随机筛表示及标准基本引理

对有限集合 p<=z,p∤N，各独立选 e_p=1 的概率 p^-delta，选 e_p=2 的概率 1-p^-delta。这里随机性只用于表示一个已知确定非负乘法权，并非假设真反射素数独立。逐 m,(m,N)=1 精确有
\[
F_z(m)=\mathbf E_e \prod_{p\le z,p\nmid N}1_{p^{e_p}\nmid m}.
\tag{39.2.5}
\]
因为 p∤m 时局部期望1，p||m 时为1-p^-delta，p²|m 时为0。没有把非平方自由整数的负系数当作概率。固定 e 后，令坏事件 E_p={p^{e_p}|m}；对平方自由 d|prod_{p<=z,p∤N} p，E_d={D_e(d)|m}, D_e(d)=prod_{p|d}p^{e_p}<=d²。原反射素数 a=N-m 落在互素剩余类 N mod D_e(d)。密度准确 g_e(p)=1/phi(p^{e_p}), g_e(d) 乘法；N 偶使 p=2 排除。对 p>=3 有 g_e(p)<=1/(p-1)<=1/p+O(1/p²), g_e(p)<=1/2。因此 Mertens 型维数1条件 prod_{w<=p<=z}(1-g_e(p))^-1 << log z/log w 统一于 N,e；p|N 删除只降低该产品。可按遗漏 p 定义 g=0。

采用标准 beta sieve 基本引理，任意有限事件 E_p、固定维数1、上述统一乘积条件，层 D_s=z^s 支持的平方自由系数 |lambda_d^±|<=1，对无事件指示逐点夹逼，主项为 prod(1-g_e(p))(1+O(e^-s))。实读 Tao, 254A Notes 4: Some sieve theory, Proposition 14, (20)–(22), Lemma 17, Corollary 19:
https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/
该陈述允许任意事件而非只 d|m，故用 p² 事件合法，维数及所有模数变换如下核对。未使用该页孪生素数应用作为原供应。

固定 a_*<1/2，选 eta>0 且 a_*+2eta<1/2，取层 D_s=N^eta，s=eta sqrt t→infty。为严格使用 p<z 的版本可将 z 换为 z+1 或在相邻实数间选同一素数集合，log z 不变主阶。设 S_e=prod_{p<=z,p∤N}(1-g_e(p))。未标记的实际中央素数 theta 权总量按该基本引理和 BV 得
\[
\sum_{\substack{p'\in I_N\cap P\\p'\nmid N}}\log p'
\prod_{p<=z,p\nmid N}1_{p^{e_p}\nmid N-p'}
=a_0 N S_e(1+O(e^{-s}))+O_A(N L^{-A}).
\tag{39.2.6}
\]
固定 e 的 d→D_e(d) 单射，因为其素因子集恢复 d；模数 <=N^(2eta)，所以 BV 最大互素类误差可直接求和。中央闭区间两端用 theta 差，端点 O(N^(2eta)L) 可吸收；p'|N 排除的附加误差至多 O(L) 原中央素数只可能 N/2，或粗 O(L²)；在模数>1 的互素类中不出现该 p'，模数1 单独付。BV 使用普通无条件最大余类版本和真素数 theta，不要求 N 固定为独立于模数的常数；参考 Tao 254A Notes 3 以及 R37.2 已核版本。常数统一于 e。平均 (39.2.6) 得 Z_z=a0 N S_z(1+O(e^-s))+O_A(NL^-A)，S_z=E_e S_e=prod_{p<=z,p∤N}(1-p^-delta/(p-1)-(1-p^-delta)/(p(p-1)))。由 (39.2.3)–(39.2.4) 和 Z_N>>delta N，有 a0 N S_z/Z_N→1。这里无须用误差 e^-s 与 delta 的绝对大小比较，因为它是**相对 S_e** 的统一误差，平均仍相对 S_z。大 sieve 余项单独取 A>3。

## 4. 真实标记的 BV 聚合：平方根以内不再损失 1/8

对 z<q<=N^a, q prime, q∤N，同时加条件 q|m，使用同一固定 e 的事件 E_p。因为 q>z，与 D_e(d) 互素，实际模数 n=qD_e(d) <= N^(a_*+2eta)；密度 g_e(d)/(q-1)。关键是求所有 q 的误差时，**不乘 q 的数量**。固定 e 时 (q,d)→n 单射：n 恰有一枚大于 z 的素因子 q（指数1），其余素因子集给 d；原标记系数 log q/L<=1。使用基本引理的逐点夹逼于每个 q 的非负权，再以 log q/L 求和，主误差为 O(e^-s) 相对主项总量，而加性余项仍被同一个 BV 最大互素类误差和 O_A(N L^-A) 控制（端点按总模数数目支付）。于是
\[
\sum_{\substack{p'\in I_N\cap P\\p'\nmid N}}\log p'
\prod_{p\le z,p\nmid N}1_{p^{e_p}\nmid m}
\sum_{\substack{q\mid m\\z<q\le N^a\\q\in P}}\frac{\log q}{L}
=a_0 N S_e(1+O(e^{-s}))
\sum_{\substack{z<q\le N^a\\q\nmid N}}\frac{\log q}{L(q-1)}
+O_A(N L^{-A}).
\tag{39.2.7}
\]
这里 m=N-p'；若 N^a<=z 左右标记和为空，按0处理，不把负的 Mertens 差当成质量。对 e 平均不会增加 BV 误差；恢复原平方自由及完整 f_delta 由 (39.2.3)–(39.2.4)，因真实标记总量逐 m<=1。Mertens 加权素数和给
\[
\frac1L\sum_{\substack{z<q\le N^a\\q\nmid N}}\frac{\log q}{q-1}
=(a-\log z/L)_+ + O(\log L/L)
=a+o(1)
\]
一致于 0<=a<=a_*。被删 q|N 的项可用 q<=L² 的 Mertens 估计及 q>L² 的 sum_{q|N}log q<=L 支付；或在 q>z 上直接至多 1/(z-1)。对 q<=z 的真实标记质量，用 R37.2 (37.2.2) 已证明任意固定 a_1 in (0,3/8) 的上界：充分大 N 时 z<N^a1，故 limsup 归一化小标签质量<=a1；令 a1→0 即为 o(1)。最后 log m=L+O(1)，恢复 log q/log m 只付 O(1/L) 相对归一化。得到 (39.2.1) 在任意固定 [0,a_*] 内一致。若希望更强 o(1/t) 精度，小标记以及 R37.2 的其他继承近似需重新定量，本轮不领取。

## 5. 平方根端点及原真实一阶中心化

不是在 a=1/2 免费使用 BV。对任意小固定 h>0，a in [1/2-h,1/2] 的新增标记 q∈[N^(1/2-h),N^(1/2)] 对应实际 c=m/q∈[alpha N^(1/2),beta N^(1/2+h)]。充分大 N 时 q>y, 1<c<=N^(3/4)；每个标记正质量<=omega_m。由 R37.2 §3 扩到 c<=N^(3/4) 的实际 A_c<=C m_c 与 (37.2.5) 的参考质量，整个带的实际标记质量 <=C'(h+o(1))Z_N（常数中央窗只使对数端点移 O(1/L)，可用一致 CDF）。先固定 h 取 N 极限，再 h→0。结合 §4 的内部一致结果，得到 (39.2.1) 在全 [0,1/2] 一致。相同论证可覆盖 N^a 乘固定窗常数产生的窄带。

在原 D=N^gamma, 1/2<=gamma<=2/3 时，R37.2 定义 K_D(m)=sum_{q|m,q>y,1<m/q<=D}log q/log m。实际阈值 q>=m/D 的指数为 1-gamma+O(1/L)，落在 [1/3,1/2]+O(1/L)。利用 (39.2.1)、上述窄带控制及平方自由原源上 sum_{q|m}log q/log m=1，得到 E_true K_D=gamma+o(1)。q=m 的无 core 例由继承 R29 真实 k<=1 的小概率支付。因 R37.2 (37.2.1) 是整个 D<=N^(2/3) 的准确配对转移，原 T1=2gamma Z_N+o(Z_N)。T0=2gamma Z_N+o(Z_N) 继承 R37.2；R36 D0+D1=o(Z_N)、R38.2 T4-T4^S=o(Z_N) 皆保留。因此 (39.2.2) 成立。特别对任意固定完整 shell 1/2<=gamma1<gamma2<=2/3，相减得到 shell 的 T0,T1,T1^S 主项 2(gamma2-gamma1)Z_N+o(Z_N)。非负平方给该 shell T4^S>=2(gamma2-gamma1)Z_N-o(Z_N)；匹配上界依旧未证明。

### 5.1 原短供给的真实正参考质量（不是 ABS 完成）

在任意上述固定非零宽度 shell，令 mu_c^ref=rho_c sigma_c² m_c/J_c，b_c^S=B_c^S/(sigma_c m_c)。R38.2 真实上筛给 0<=b_c^S<=C_B，统一绝对常数 C_B>=1（可取更大以吸收 sigma/ell）；T0=summed mu^ref，T1^S=sum mu^ref b_c^S。由已付主项 E_ref b_c^S=1+o(1)。因此对原坏标签的供给阈值 tau_N=C_E eta/min sigma_c=o(1)，
\[
\frac{\sum_{c:b_c^S>\tau_N}\mu_c^{ref}}{\sum_c\mu_c^{ref}}
\ge (1-o(1))/C_B.
\]
证明仅用 E b<=tau_N+C_B P(b>tau_N)。这些 c 满足 B_c>=B_c^S>C_E eta m_c>=eta A_c，所以不可能为原坏 c。它证明新中心化 shell 中存在定量非坏参考质量，不把参考测度冒充实际 A_c^kappa 标签测度。原实际坏质量仍可能集中在其余 c；常数比例不能推出 G_bad=o(Z_N/ell²)。同理上筛常数仅给 V_N^- 的常数倍界，不得说中心化 T4 已付。该结果只用于新真实供应域的定量定位。

## 6. 停止与重启

旧绝对卷积截断 a<3/8 不再限制此一阶消费者；原经典 BV 的 a_*+2eta<1/2 必须保留，端点仅靠窄带。若需要 a>1/2（gamma<1/2）或额外 1/t 速率，须新供应，不无限调整同一个 sieve 参数。当前四全异 T4^S 保留同一个 N，两枚短粗素数、两枚长粗素数、两枚真实反射素数及原 core 权，短 r,r' 和长 s,s' 的联合相关仍无匹配上界；一次标记 BV 和精确软筛只处理单枚反射素数。没有把真实素性当独立 Bernoulli；概率仅用于确定权恒等式。下一步仍须攻原 T4^S 匹配上界或更弱 V^-_{N,S}=o(Z_N)/ABS，原 signed fiber energy 继续独立开放。导子/P5/P7/四元数保持冻结。

本轮实际读取 Tao 基本引理陈述/证明入口与事件版推论，检查统一维数及模数单射，使用经典无条件 BV 与 Mertens。没有调用未经核对的移动剩余类高水平定理。check.js 实际执行精确整数软筛权、局部密度、标记模数单射及实际有限反射素数 CRT 核验；有理概率替身非渐近 delta。无 Lean、独立第二审查或人类同行评审。NOT_PROVED。
