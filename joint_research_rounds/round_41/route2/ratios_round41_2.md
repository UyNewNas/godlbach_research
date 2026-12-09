# 41.2 Ratios：原下亏损中的真实粗因子奇偶性必要条件（不再做截断）

日期 2026-12-09。数学/Git 基线 080241d624382b8507f57dee8a8a0bd9fe6e9ad4。固定每个充分大偶数 N，完整继承 R29/R32/R36/R37.2/R38.2/R39.2/R40.2；不改原 Omega_N, omega_m, Z_N, A_c,B_c,A_c^kappa,w,chi, eta, J_c, rho_c,m_c,sigma_c，原 ABS 与 signed fiber energy 不变。NOT_PROVED。三条冻结路线不动。

## 1. 结果定位

本轮不再增加 T4 的尺度截断。尝试直接证明原 ABS 后，未得到新的真实 B 下界或 T4^sep 的匹配上界。得到的是两个原算术量的严格必要条件：较强的 V_N^-=o(Z_N) 必须消除某个真实加权粗因子奇偶偏差；原 ABS（较弱）亦要求在实际标签显著的情况下有足够的相反奇偶源。两者不能混为必要充分等价，不能据此领取任何新正质量。具体公式如下。

沿用 L=log N,t=16log L,delta=t/L,v=4log t,y=N^(v/t),u=t/v,ell=log u,eta=ell^-A0（固定 A0>0）。k(m)=# {q>y:q prime,q|m}, k_c=k(c)，原正源平方自由。取 D=N^gamma,固定 gamma in [1/2,2/3]（同样可在固定区间一致使用），K_D(m)=sum_{q>y,q|m,1<m/q<=D}log q/log m，为 R37.2 未插入原 w,chi 的正参考单标签质量。定义
\[
S_{N,D}:=\sum_{m\in\Omega_N}\omega_m (-1)^{k(m)}K_D(m).
\]
这是同一固定 N 的真实加权符号和，不是 Poisson 模型。新结论
\[
\boxed{|S_{N,D}|\le \sqrt{(\gamma+o(1))Z_N V_N^-}+o(Z_N).}\tag{41.2.1}
\]
因此 V_N^-=o(Z_N) 蕴含 S_{N,D}=o(Z_N)，T4^sep 匹配上界也蕴含之。**这只是该较强充分路线的必要条件，不声称 S 小量足以支付 V^-，也不声称原 ABS 必然推出 S 小量。**

对原 w,chi 未选定的幅度，直接令
\(G^\epsilon=\sum_{c:k_c\equiv\epsilon(2)}A_c^\kappa/J_c\)，
\(G_{\rm bad}^\epsilon\) 为同奇偶层上的原坏标签质量。用真实概率 P_N=omega/Z_N，有
\[
\boxed{
G_{\rm bad}^\epsilon\ge G^\epsilon-\frac{Z_N}{\eta}\left[
\frac C\ell P_N(k(m)\equiv\epsilon\ (2))
+O(u^{-I(1/2)})\right].
}\tag{41.2.2}
\]
其中 \(I(a)=1-a+a\log a\)，常数绝对（继承原 R29 的正尾界）。如果沿某子序列 G^epsilon>=c0 Z_N/ell² 且 ABS 成立，则 P_N(k≡epsilon)>>_{c0} eta/ell；不要求完整奇偶平衡。两条式子只揭示障碍和必要真实输入；不是对实际 N 存在奇偶偏差的证明。

## 2. 参考奇偶均衡：真实显式 Euler 参考测度，而非真实素数独立性

令 g_N(c)=mu²(c)1_(c,N)=1 f_delta(c) prod_{p|c}(p-1)/(p-2)，N 偶排除 p=2；z_c=log c/L。继承 R37.2 (37.2.4)–(37.2.6) 的正测度 xi_N=t^-1 sum_c g_N(c)/c delta_{z_c}，Laplace 变换趋 1/s，及其在有界区间上的 Lebesgue 极限。沿用原 reference mass
\(\mu_c^{ref}=\rho_c\sigma_c^2 m_c/J_c\)。
本轮证明在 0<=b1<=b2<=2/3 的完整壳层（或任意固定 3/4 以下）
\[
\sum_{N^{b1}<c\le N^{b2},\,c>1}
(-1)^{k_c}\mu_c^{ref}=o(Z_N).\tag{41.2.3}
\]
证明：对每个固定 s>0，倾斜 e^-sz xi_N 的归一化概率具有精确平方自由 Bernoulli Euler 展开，p∤N,p>=3 的纳入率 q_{p,s}=b_{p,s}/(1+b_{p,s}), b_{p,s}=((p-1)/(p-2))(1-p^-delta)p^(-1-s/L)。p|N 固定0。总和有限，故乘积定义合法。对 p>y，
\(\sum q_{p,s}=\ell+O_s(1)\)：
p∈(y,N] 的素数倒数和 =ell+O(1)；p^-delta<=t^-4 误差 o(1)；p^-s/L 改动用 sum log p/p=O(L) 支付 O_s(1)；p>N 尾由 log p 的 dyadic 分层与 Mertens 给 O_s(1)；p|N,p>y 的删除代价 O(L/(y log y))，平方纳入率及 (p-1)/(p-2) 修正可和。因 q_{p,s}<1/2 对 p>y 充分大 N 一致，独立参考乘积给
\[
\left|\int e^{-s z}(-1)^{k_c}\,d\xi_N\right|
=\left(\int e^{-s z}d\xi_N\right)\left|\prod_{p>y}(1-2q_{p,s})\right|=o(1).
\]
这里 (-1)^{k_c} 实际定义在 c 上，积分是按 c 的带符号离散测度，非单值 z 的独立函数假设。为把 Laplace 主项接回完整壳层，用 e^-z 倾斜后的 U=e^-z in [0,1]，每个整数 j>=0 的带符号 j 次矩趋0（取 s=j+1）。其总变差被相应正倾斜测度支配，正测度弱趋 U 的均匀律（R37.2）。多项式一致逼近及连续上下近似有界 z 区间的指标，因极限无端点原子，得到有界壳层上带符号质量 o(1)，再乘回 e^z。可用固定细网格和正质量支配使端点一致。
R37.2 §2.1 已证明 sigma_c²/J_c→2 的参考加权 L1 控制，rho_c/(1-z_c)=1+O(1/L)。乘 (-1)^k 不增加 L1 误差；归一化 Z_N=(a0+o(1))delta N S(N) 仍继承。剔除 c=1 仅 o(Z_N)。故得 (41.2.3)。特别
\[
T_{0,\epsilon}:=\sum_{1<c<=D,\ k_c\equiv\epsilon}\mu_c^{ref}
=(\gamma+o(1))Z_N,\quad \epsilon=0,1.
\tag{41.2.4}
\]
这里只在显式 Euler 参考测度上使用独立性；绝不能把该式免费推广成真实源的奇偶平衡。

## 3. 原真实 T1 的奇偶分层：同一个 m 的所有 B 标签保持 parity

记 T_{1,epsilon}=sum_{c:k_c≡epsilon} rho_c sigma_c B_c/J_c。每个真实 m=crs 贡献的两个 r,s>y，故 k_c=k(m)-2，原 parity 与 m 相同。R37.2 §3 的真实换序及 W_D(m) 到 K_D(m) 的有界 L1 误差，对于任意乘以绝对值<=1 的 m 测试仍成立：其逐 m 的系数误差在 R29 低 k 尾可忽略；E_true|W_D-K_D|=o(1)。因此不需新的素数分布定理就有
\[
T_{1,\epsilon}=2\sum_{m\in\Omega_N}\omega_m 1_{k(m)\equiv\epsilon}K_D(m)+o(Z_N).
\tag{41.2.5}
\]
R39.2 已证明 E_true K_D=gamma+o(1)（gamma≥1/2），而 S_{N,D} 保留符号，不从无符号主项推断其小量。于是
\(T_{1,0}=\gamma Z_N+S_{N,D}+o(Z_N)\)，
\(T_{1,1}=\gamma Z_N-S_{N,D}+o(Z_N)\)。

## 4. 下亏损的真实 Cauchy 消费者

原 V_N^-=sum_c mu_c^ref (1-b_c)_+²，其中 b_c=B_c/(sigma_c m_c)。参考量严格正，不需要假设 A_c>0。对每个奇偶层 I_e，正部及 Cauchy 给准确有限不等式
\[
(T_{0,e}-T_{1,e})_+
\le\sum_{c\in I_e}\mu_c^{ref}(1-b_c)_+
\le (T_{0,e} V_N^-)^{1/2}.
\]
若层空则左侧为0。结合 (41.2.4),(41.2.5)，选择 S_{N,D} 正负号对应的亏损层，得 (41.2.1)。
R40.2 已付 T4^sep 的截断且 R39.2 给中心化主项，故若 T4^sep<=2gamma Z_N+o(Z_N)，则完整 V_N=o(Z_N)，V^-<=V，亦必须满足 S_{N,D}=o(Z_N)。本结论不反向推出任何这些上界。它把此前较强正供应充分门内隐的真实奇偶相消明确暴露出来；尚无一般参数证明 S 小量。原符号纤维能量包含额外真实 w,chi 与条件 X 的相邻纤维比较，不能与 S 认作相同对象。

## 5. 原 ABS 的较弱必要条件，保留真实选择标签

对于原非坏 c（B_c>=eta A_c），A_c^kappa<=rho_c A_c<=rho_c B_c/eta。求和于固定 c parity 得
\[
G^\epsilon-G_{\rm bad}^\epsilon\le\eta^{-1}
\sum_{c:k_c\equiv\epsilon}\rho_c B_c/J_c .
\]
这没有把原 w,chi 设置为1。按真实 m=crs 换序，k_c=k-2,J_c=k(k+1)/2。因为 m∈[alpha N,beta N]，令 a_q=log q/log m，则 rho_c=1-log c/log(beta N) <= a_r+a_s+C/L，一致。所有无序粗素数对中 sum(a_r+a_s)=(k-1)sum_{q>y}a_q<=k-1，故每个 m 的原配对总标签系数在 k>=2 时 <=2/k+O(1/L)。k>=ell/2 时 O(1/ell)；k<ell/2 时用 rho_c<=1 与 #pairs/J_c<=1；k<2 没有配对。R29 (29.R9) 真实低层概率 O(u^-I(1/2))，故得 (41.2.2)。因 u=e^ell，低尾乘 eta^-1 ell² 仍趋0。若 G^epsilon>=c0 Z_N/ell² 且 G_bad=o(Z_N/ell²)，直接推出 P_N(k parity epsilon)>>eta/ell。
一个精确结构诊断：若只保留真实源中某一种 k parity 的端点（这不是原目标的源），任何 A_c>0 的 c 必属相反 parity，任何 B_c>0 的 c 必属同 parity，故 A 与 B 支持完全不交，原同类坏选择器覆盖全部 A 标签。它与 R32 的真实 shadow 恒等式兼容，且 R29 已证明正矩集中不能排除纯 parity。此诊断不宣称原全源是单一 parity，也不宣称修改源后全部此前主项仍成立；其用途是指出真实符号供应为何不能从候选因子扩展和正边际集中自动取得。有限真实数据的 parity 限制测试仅核这一精确结构。

## 6. 新文献尝试与停止

尝试直接使用 Chen 或移动模数筛下界；R32 §7.3 的准入障碍未改变：A+B 的正下界不推出 B 的正下界，必须另有严格超越 A 的下界或真恰二粗素因子结果；原 c 可达 N^(2/3)，固定 N 的 cd 余类条件及 w,chi 必须保留。重新检索 Chen in arithmetic progressions 和 Harman sieve 分布的摘要（https://arxiv.org/abs/2602.20917），未取得能匹配原真双反射相关、恰二因子或单侧亏损的定理；未核全文，不宣称排除全部变体。
本轮还检查 Chowla/Elliott 的奇偶输入：Tao 2015 https://arxiv.org/abs/1509.05422 和 Tao–Teravainen 2017 https://arxiv.org/abs/1708.02610 的摘要所述结果针对有界乘法函数的对数平均/结构；这里的权含真实 prime indicator、随 N 增长的反射中心、原 f_delta、粗截点及 K_D，量词与对象不同。没有合法的从这些定理到 S_{N,D} 的转换。即使普通两点 Liouville 相消已知，也不能直接换成含 Lambda 的实际移动反射加权式。新搜索没有发现可接入的无条件供应。本轮不依靠新文献断言来证明上述不等式，而是使用原换序、显式 Euler 乘积和 Cauchy。
停止：不能从参考奇偶平衡、真实粗因子数量集中、已付一阶主项或尺度分离直接推出原下亏损；不能把必要门重命名当作正性进展。若后续攻 V^- 或 T4^sep，至少需要真实 S_{N,D}=o(Z_N)（仍非充分）及其余非奇偶亏损控制；或直接绕开较强门攻击原 ABS，按 (41.2.2) 保留实际权。原 signed fiber energy 继续独立开放。未取得新原 ABS 正付款，本轮记账为必要性/方法障碍，不是新闭合。
check.js 实际运行真实有限反射支集的单/双标签奇偶分层、纯 parity 诊断、有限下亏损 Cauchy、精确 Bernoulli 乘积。使用 y=3 和整数替身权，不代替原渐近参数。无 Lean、独立第二审查或人类同行评审。NOT_PROVED。
