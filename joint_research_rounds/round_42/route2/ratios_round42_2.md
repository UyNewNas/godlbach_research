# 42.2 Ratios：直接 ABS 的完整小因子纤维奇偶重叠必要门

日期 2026-12-09。数学/Git 基线 c32b8495fde89ff8247ecb130b050c038dcbf93e。保持固定每个充分大偶数 N、原 Omega_N, omega_m, Z_N, A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c 及 ABS/原 signed fiber energy；不重复 R38/R40 的截断或 R39 的一阶主项。三条冻结线不动。NOT_PROVED。

## 1. 新必要门，不是正付款

继承 R29 真实概率 P_N(m)=omega_m/Z_N，k(m)=#粗素因子 q>y，ell=log u，eta=ell^-A0。完整小因子历史 X(m) 是 R32 的原纤维变量：对 m=cq 和 m'=crs，q,r,s>y 均不会改变该历史，X(m)=X(c)=X(m')。取其完整确定分区，绝不合并可能对原符号能量有作用的历史。令
\[
p_{x,e}=P_N(X=x,\ k(m)\equiv e\ (2)),\qquad
M_N=\sum_x\min(p_{x,0},p_{x,1}).
\tag{42.2.1}
\]
M_N 是真实原源在每个小因子纤维内的少数奇偶质量，不是参考产品测度；0<=M_N<=1/2。记 G=sum_c A_c^kappa/J_c、G_bad 原坏标签质量。新结论：
\[
\boxed{G-G_{\rm bad}\ll \frac{Z_N}{\eta\ell} M_N
+Z_N(1+\eta^{-1})u^{-I(1/2)}.}
\tag{42.2.2}
\]
其中 I(a)=1-a+a log a，继承 R29 (29.R9)。特别若 M_N=o(eta/ell)，则 G-G_bad=o(Z_N/ell²)。若沿子序列 G>=c0 Z_N/ell² 且原 ABS 成立，则必有
\[
M_N\gg_{c0}\eta/\ell.
\tag{42.2.3}
\]
这是真实原标签的直接 ABS 必要条件，比 R41 单一全局奇偶层必要量更局部。它不要求完整奇偶平衡，不需要先证明强 V^- 或 T4；亦不证明 M_N 的实际下界，不能登记 ABS 已付款。

## 2. 精确纤维分组与两种原标签的收费

每个 x 选一个多数奇偶 e_x（平局任取固定一边），定义少数事件 E={m:k(m) mod2=1-e_X(m)}。其 P_N 概率准确为 M_N。A 标签 m=cq 的 k(m)=k_c+1；B 标签 m'=crs 的 k(m')=k_c+2。因为 q,r,s>y、平方自由，两种标签均保留完整 X；故在每个 x 内 A 与 B 来自相反奇偶的真实端点。

分解 G-G_bad 为来自多数端点的非坏 A 标签与来自少数端点的非坏 A 标签。不改实际 w_N,chi_N，不把 B_c 换成带选择器 B_c^kappa。

(1) 少数端点。用原 R32 (32.R20–21) 精确换序，m 的有效标签 J_c=(k+1)(k+2)/2，且 sum_q w_N(N-m)chi_N(...)log q/log m<=1。对 k>=ell/2，其总系数 O(ell^-2)，对 k<ell/2 至多1。于是
\[
G_{\rm good,minor}\ll Z_N(\ell^{-2}M_N+P_N(k<\ell/2)).
\tag{42.2.4}
\]

(2) 多数端点。其 core 奇偶为 1-e_x，所有该 core 的 B 端点都在少数事件 E。对每个原非坏 c，B_c>=eta A_c 且 A_c^kappa<=rho_c A_c，所以
\[
G_{\rm good,major}\le \eta^{-1}\sum_{c:k_c=1-e_{X(c)}\ (2)}\rho_c B_c/J_c.
\tag{42.2.5}
\]
这里把该类非坏 c 扩大到所有相应 c 仅用于非负上界。按真实 m'=crs 换序，少数事件 E 保留。R41.2 §5 的逐 m 原系数界：k>=2 时 J_c=k(k+1)/2，rho_c<=log r/log m+log s/log m+O(1/L)，所有无序粗对的对数份额之和<=k-1，故总标签系数 O(1/k+1/L)；也可用 rho_c<=1、#pairs/J_c<=1 给统一 cap 1。对 k>=ell/2 费用 O(1/ell)，对低 k 费用<=1，k<2 无配对。于是
\[
G_{\rm good,major}\ll Z_N\eta^{-1}(\ell^{-1}M_N+P_N(k<\ell/2)).
\tag{42.2.6}
\]
合并两项，R29 低尾 P_N(k<ell/2)<<u^-I(1/2)，因 eta=ell^-A0、u=e^ell，该尾乘 (1+eta^-1)ell² 仍趋0，得 (42.2.2–3)。若 G=o(Z_N/ell²)，原 R32 的零幅度分支照旧，不能由 (42.2.3) 反推未知 G 正下界。

## 3. 与原真实奇偶性关系：完整纤维，而非仅全局

令 sigma=(-1)^k，则
\[
M_N=\tfrac12(1-E_{P_N}|E_{P_N}(\sigma\mid X)|).
\]
这是概率的有限恒等式，不是原 signed fiber energy 的等价形式（后者有实际 w,chi 与原回归消费者）。即使 E sigma=0，仍可能所有纤维各自单一 parity，只是不同纤维方向相反。此抽象诊断与固定原 X 的分组恒等式相容；它不是实际反射素数源反例，也未验证之前所有一阶算术主项在修改源后保持。若 M_N=0，则 A 和 B 在所有实际 core 上不相交，非坏正标签为0（无需渐近估计）。R29 原小因子过程 TV 控制的是 X 的边际，不能单独推出 M_N 下界：必须供应包含真实粗符号的联合分布。R41 的 S_N,D=o(Z_N) 即使得到，也不够替代局部 M_N。原 ABS 若成立且 G 显著，需要至少 eta/ell 量级的真实条件奇偶重叠，但即使此必要条件成立，也仍须控制实际 B 对原 A 标签的覆盖。未引入任意权或改变原目标。

## 4. 实际文献尝试与停止

本轮检索了 Lu–Cai, Chen's theorem in arithmetical progressions（https://files.sciengine.com/pdfs/1006-9283/F7uXvE8XGALZNrTfe.pdf ，仅检索摘要摘录，未核全文），其摘要为几乎所有 q<=N^(1/37) 的至多两因子结果，且剩余类 l_i 与 q 互素；不能直接供应 N-cn 的原恰二粗因子、全 c<=N^(2/3) 或条件纤维。Lewulis, Chen primes in arithmetic progressions, https://arxiv.org/abs/1601.02873 摘要是固定移位 2、q<=log^M x，仍不适用。Lichtman, Averages of the Möbius function on shifted primes, https://arxiv.org/abs/2009.08969 摘要给对足量移位平均而非每个固定移动反射中心；Matomäki–Radziwiłł–Tao–Teräväinen–Ziegler, Higher uniformity of bounded multiplicative functions in short intervals on average, https://annals.math.princeton.edu/2023/197-2/p03 的公开摘要给短区间平均多项式相消，未供应逐 N 的真实 prime indicator 与完整 X 条件。均仅做摘要级量词/对象准入，不宣称穷尽其它定理，未将其作为上述有限推导输入。
本轮直接 ABS 攻击没有取得新的真实 B 下界、M_N 下界、T4^sep 匹配上界或原符号能量。记账为 NECESSARY_CONDITIONAL_PARITY_GATE，NEW_PAID_ABS=0。继续停止正矩/尺度截断/参考独立性替代，不能把新的必要条件反复当作正性进度。重开需实际固定 N 的原带权 B 覆盖或条件奇偶联合算术供应且能传递到原 ABS，或者真实 T4^sep/V^- 估计。原 signed fiber energy 保留独立义务。有限 check.js 实际执行真实有限反射素数标签与历史分组、整数替身权的非坏多数标签界及抽象平衡纯纤维诊断，非渐近权或算术证明。无 Lean、独立第二审查、同行评审。NOT_PROVED。
