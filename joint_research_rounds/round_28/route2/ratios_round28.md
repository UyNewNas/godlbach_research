# Round 28 · Ratios：真实纤维能量、统一权量词与宏观权的可付部分

日期：2026-12-08，Asia/Shanghai。R27 及以前文件全部冻结。

**结论。** 本轮没有证明原 \(F_N\) 的 \(\mathcal I_N(F_N)=o(\lambda_N)\)，没有证明强哥德巴赫。新增四项可独立核查的局部结果：

1. 仅用已付全向量 TV，可把产品影响转到真实小因子分布的热浴边能量；误差无坐标总数费用，也不要求逐历史的条件 TV。
2. 该真实能量可写成同一个 N 下相邻粗糙纤维的明确非负二次和。它给耦合方法一个保留原反射素数和原 \(\kappa_N\) 的准确入口。
3. 固定 \(\kappa_N,\chi_N\) 后，若扩张到所有 \(0\le w_N\le1\)，统一的亚线性影响预算当且仅当原 \(\kappa_N\) 正质量消失。这是实际源上的量词定理，没有假设正质量下界已知。
4. 正源中单独的宏观有界变差权 \(g_N((N-m)/N)\) 的真实回归确有低影响。完整原符号仍须保留；若将来对每个固定宏观子区间证明同源符号预算，则统一有界变差的外权可由本轮结果接回。

跨域检索落实到实际核、算法或量词。严格 SDPI 收缩在完整条件纤维核上不可能成立，其系数精确为1；但重新分配粗糙部分的实际可逆耦合存在，不能把 R27 单因子插删无边扩大成否定所有耦合。

## 1. 冻结源的怀疑复核

继续使用
\[
L=\log N,\quad t=16\log L,\quad\delta=t/L,\quad
v=4\log t,\quad y=e^{v/\delta},\quad h=11/27,
\]
及
\[
\nu_N^0(\{m\})=
\frac{\log(N-m)f_\delta(m)}{\delta N\mathfrak S(N)}
1_{\{N-m\in I_N\cap\mathbb P,\ \mu^2(m)=1,\ (m,N)=1\}},
\quad I_N=[8N/27,19N/27].
\]
写 \(h_N=\nu_N^0(1)\to h\)、\(P_N=\nu_N^0/h_N\)，
\(\mathbf X=(1_{\ell\mid m})_{\ell\le y,\ell\nmid N}\)，
\(\pi_N=\mathcal L_{P_N}(\mathbf X)\)。已付输入为
\[
e_N=d_{\rm TV}(\pi_N,Q_N)=o(1),                     \tag{28.R1}
\]
其中 Q 为 R24 的完整独立 Bernoulli 律。所有以下影响只沿 R26 活跃坐标
\(\mathcal P_C=(e^{1/\delta},e^{C_N/\delta}]\)，
\[
q_\ell=\frac{a_\ell}{1+a_\ell},\quad
a_\ell=\frac{\ell-1}{\ell(\ell-2)}(1-\ell^{-\delta}),
\quad\lambda_N=\sum_{\mathcal P_C}q_\ell\to\infty.
\]

本轮重读 R23 §4、R24 §2、R26 §1 和 R27 全稿。复核尤其保留：BV 对剩余类取最大值；原稀有倾斜归一化的 TV 精度；补 \(f_\delta(B_y)\) 前先有正质量；大平方因子的直接整数计数；中央素数同时整除 N 的有限例外。没有发现这些明确步骤的新阻断。本轮不重新认证全部上游定理。

当前记录仅明确
\[
0\le w_N\le1,\quad \operatorname{supp}w_N\subset I_N,
\]
\[
\kappa_N(m)=\sum_{\substack{q\mid m,\ q\in\mathbb P\\1<m/q\le D}}
\frac{\log q}{\log m}\chi_N(N-m,m/q,q),\quad0\le\kappa_N\le1.
\]
没有从旧稿恢复额外的 w 或 \(\chi_N\) 正则性。下文凡限制宏观变差都会作为新增条件写出，不把它偷偷施加到原固定权上。

原真实回归是
\[
F_w(x)=E_{P_N}[w_N(N-m)\kappa_N(m)\mu(B_y(m))\mid\mathbf X=x].
\tag{28.R2}
\]
零概率状态协调置零。R27 的 Dirichlet 对偶桥已付，本轮只引用，不重新认领其证明。

## 2. 新比较：TV 足以控制从真实边能量到产品影响的误差

省略 N。对小因子分布 \(\pi\)，令
\[
\pi_i^\epsilon(x_{-i})=\pi(X_{-i}=x_{-i},X_i=\epsilon),
\quad
c_{\pi,i}(x_{-i})=
\frac{\pi_i^0\pi_i^1}{\pi_i^0+\pi_i^1},
\]
零分母时定义为0。真实热浴能量为
\[
\mathcal D_\pi(F)=
\sum_{i\in\mathcal P_C}\sum_{x_{-i}}
c_{\pi,i}(x_{-i})|F(x_{-i},1)-F(x_{-i},0)|^2.
\tag{28.R3}
\]
产品能量 \(\mathcal I_Q\) 的对应边权是
\(c_{Q,i}=q_i(1-q_i)Q_{-i}(x_{-i})\)。

**定理 28.R1。** 对任意 \(|F|\le1\) 和 \(0<\tau<1\)，置
\[
E=\{x:\pi(x)<(1-\tau)Q(x)\},\quad d=Q(E)\le e/\tau.
\]
则
\[
\boxed{\mathcal I_Q(F)\le
\frac{\mathcal D_\pi(F)}{1-\tau}
+8\lambda d+4\sqrt{\lambda d}.}                     \tag{28.R4}
\]
故可取 \(\tau_N=\max(\sqrt{e_N},\lambda_N^{-1/2})\)，得到
\[
\mathcal I_{Q_N}(F)
\le(1+o(1))\mathcal D_{\pi_N}(F)+o(\lambda_N)
\tag{28.R5}
\]
，对所有上述 F 一致。这里只需要原定性的 \(e_N=o(1)\)。

**证明。** 记 \(f=\pi/Q\)。若一条边的两端均不在 E，
\[
\frac{c_{\pi,i}}{c_{Q,i}}
=\frac{f_0f_1}{(1-q_i)f_0+q_if_1}\ge1-\tau.
\]
这是加权调和平均的下界，无须 f 的上界。坏边用差的平方至多4，再按端点计数：
\[
\sum_{\text{坏边}}c_{Q,i}|\Delta_iF|^2
\le4E_Q[c(X)1_E],
\]
\[
c(X)=\sum_i[q_i1_{X_i=0}+(1-q_i)1_{X_i=1}]
\le\lambda+\Omega_C.
\]
由 \(E_Q\Omega_C=\lambda\)、\(\operatorname{Var}_Q\Omega_C\le\lambda\)，
\[
E_Q[\Omega_C1_E]\le\lambda d+\sqrt{\lambda d}.
\]
最后 \(e=\sum_x(Q(x)-\pi(x))_+\ge\tau Q(E)\)。证毕。

这没有把小概率条件事件的误差除以其逐点概率。也没有证明反向全能量比较；没有必要把真实坏集上可能很大的跳率纳入一个未付的反向结论。

### 2.1 供后文使用的连续性界

对 \(|H|\le B\)，同一跳率估计给
\[
\boxed{\mathcal I_Q(H)\le
4\lambda E_Q|H|^2+2B\sqrt{\lambda E_Q|H|^2}.}        \tag{28.R6}
\]
证明由 \(\mathcal I_Q(H)\le2E[c|H|^2]\)，再对
\(E[(\Omega_C-\lambda)|H|^2]\) 作 Cauchy。
若 \(E|H|=d\)，右侧可进一步上界为
\(4B\lambda d+2B\sqrt{\lambda Bd}\)。
因此有界函数的 \(L^1(Q)\) 小量，确能转成 \(o(\lambda)\) 的影响费用；这是后续实际权逼近的支付方式。

## 3. 同一个 N 的精确算术纤维

固定活跃素数 \(\ell\)。其余全部小因子状态对应
\[
r=\prod_{\substack{q\le y,\ q\nmid N\\q\ne\ell}}q^{x_q},
\qquad(r\ell,N)=1,\quad \mu^2(r)=1.
\]
令 \(\epsilon\in\{0,1\}\)，\(m=r\ell^\epsilon b\)，并令 \(\mathcal B_\epsilon(r)\) 包含满足
\[
P^-(b)>y,\quad\mu^2(b)=1,\quad(b,N)=1,\quad
p_\epsilon=N-r\ell^\epsilon b\in I_N\cap\mathbb P
\]
的所有 b；允许 b=1，约定 \(P^-(1)=\infty\)。定义真实正和与符号和
\[
Z_\epsilon(r)=\sum_{b\in\mathcal B_\epsilon(r)}
\log p_\epsilon\,f_\delta(b),
\]
\[
A_\epsilon(r)=\sum_{b\in\mathcal B_\epsilon(r)}
\log p_\epsilon\,f_\delta(b)\,
w_N(p_\epsilon)\kappa_N(r\ell^\epsilon b)\mu(b).
\tag{28.R7}
\]
于是非空纤维上有精确式
\[
F_\epsilon=A_\epsilon/Z_\epsilon,\qquad
F_1-F_0=\frac{A_1Z_0-A_0Z_1}{Z_0Z_1}.             \tag{28.R8}
\]
置 \(\beta_\ell=1-\ell^{-\delta}\)，
\(C_r=f_\delta(r)/(\delta N\mathfrak S(N)h_N)\)，则
\[
\pi_\ell^0=C_rZ_0,\quad \pi_\ell^1=C_r\beta_\ell Z_1,
\quad
\frac{\Pr(X_\ell=1\mid X_{-\ell})}
     {\Pr(X_\ell=0\mid X_{-\ell})}
=\beta_\ell Z_1/Z_0.
\]
因此 (28.R3) 恰为
\[
\boxed{
\mathcal D_{\pi_N}(F_w)=
\sum_{\ell,r}
C_r\,
\frac{\beta_\ell(A_1Z_0-A_0Z_1)^2}
{Z_0Z_1(Z_0+\beta_\ell Z_1)}.}
\tag{28.R9}
\]
任一 Z 为0时该项为0。

这是一项具体、同 N、保留真素数与原联合切口的非负二次目标。结合 (28.R5)，证明 (28.R9) 为 \(o(\lambda_N)\) 足够。BV/Kubilius 的已付比较约束正边际及 Z 的汇总，不控制分子中的 A。使用 \(|A_\epsilon|\le Z_\epsilon\) 只给每边 \(4c_{\pi,\ell}\)，没有亚线性收益；不能把“均值型大筛”口号当作 A 的估计。

## 4. 实际可逆耦合存在，但完整纤维没有严格信息收缩

### 4.1 一个合法的耦合入口

对两条非空相邻纤维，记实际条件律 \(P_0,P_1\)。任取它们之间的耦合 \(\Gamma_{\ell,r}\)，Jensen 给
\[
|F_1-F_0|^2\le
E_{\Gamma_{\ell,r}}|U(m_1)-U(m_0)|^2,\quad
U=w_N\kappa_N\mu(B_y).
\]
所以若能实际证明
\[
\sum_{\ell,r}c_{\pi,\ell}(r)
E_{\Gamma_{\ell,r}}|U(m_1)-U(m_0)|^2=o(\lambda_N),
\tag{28.R10}
\]
则完成新入口。

这不是保持粗糙 b 不动的插删。可用边流
\(c_{\pi,\ell}(r)\Gamma_{\ell,r}(dm_0,dm_1)\)
和其反向定义一条对 \(P_N\) 可逆的链：从某端点纤维发出的总率正是相应真实热浴翻转率。所有链状态自动保留中央反射素数条件。独立耦合总是存在，但仅供应平凡费用，尚未供应 (28.R10)。谱隙或可逆性本身不会把未知 U 的该费用变小。

### 4.2 真实纤维的严格 SDPI 障碍

\(\mathbf X\) 是 m 的确定性函数。Bayes 核
\[
K(x,dm)=P_N(dm\mid\mathbf X=x)
\]
在不同 x 上具有互不相交的支撑。对任意替代小因子分布 \(R\ll\pi_N\)，
\[
\boxed{D_{\rm KL}(RK\Vert P_N)
=D_{\rm KL}(R\Vert\pi_N).}                          \tag{28.R11}
\]
因为在第 x 条纤维上，密度比恰为 \(R(x)/\pi_N(x)\)。同样对 \(\chi^2\) 等 f 散度成立。因此只要 \(\pi_N\) 非退化，该核的 SDPI 系数及平方最大相关系数均为1。正向确定性核 \(m\mapsto\mathbf X\) 也可用仅改变纤维质量的替代分布取到等号。

这是实际源的身份，不是人工概率反例。[S1] 中的严格收缩工具需要另一个有噪声或被限制的通道；不能直接套在本完整条件期望核上。

更具体地，相邻纤维中的粗糙 b 分别位于
\[
[8N/(27r),19N/(27r)],\quad
[8N/(27r\ell),19N/(27r\ell)].
\]
活跃 \(\ell>19/8\) 时二者不交，因此两个 b 条件律的 TV 精确为1。任何“保持 b 相等”的最大耦合都失败。不同 b 仍可能具有相同 \(\mu(b)\)；能否以低费用配对这种符号正是未证算术内容，(28.R11) 没有否定该特定观测量的耦合。

## 5. 新的真实源量词定理：所有有界 w 的统一预算

本节固定原 \(\kappa_N,\chi_N\)、原正源和所有参数，只让 w 在中央素数 p 上取任意 \([0,1]\) 值。w 可读完整 p；因 N 已固定，这也允许其读 \(m=N-p\)，并非只读小因子过去历史。

记
\[
M_N=E_{P_N}\kappa_N(m),\qquad
S_N=E_{P_N}\kappa_N(m)\mu(m).
\]
精确对偶恒等式为
\[
\boxed{\sup_{0\le w\le1}|E_{P_N}[w(N-m)\kappa_N(m)\mu(m)]|
=\frac{M_N+|S_N|}{2}.}                             \tag{28.R12}
\]
取
\(w_\pm(p)=1_{\{\mu(N-p)=\pm1\}}\)
即可达到两个符号质量中的较大者。这两个权在实际平方自由源上定义，中央窗外置零。没有更改 \(\kappa_N\)，也没有构造外加随机符号。

**定理 28.R2。** 在原 TV 输入及 \(\lambda_N\to\infty\) 下，
\[
\boxed{
\sup_{0\le w_N\le1}\mathcal I_{Q_N}(F_w)=o(\lambda_N)
\quad\Longleftrightarrow\quad M_N=o(1).}
\tag{28.R13}
\]

**必要性。** R27 已付桥和有界 TV 转移给
\[
\sup_w\mathcal I_Q(F_w)\ge
\frac{(M_N/2-2e_N-|a_N|)_+^2}{V_N},
\quad a_N=E_Q\chi_C,\quad V_N\sim(4\lambda_N)^{-1}.
\tag{28.R14}
\]
若 M 不趋零，某子序列上的右侧是正比例 \(\lambda_N\)。

**充分性。** 令
\(K_N(x)=E_{P_N}[\kappa_N(m)\mid\mathbf X=x]\)，零概率状态置零。
有 \(|F_w|\le K_N\le1\) 且
\[
d_N:=E_QK_N\le M_N+e_N.
\]
(28.R6) 因而一致给
\[
\sup_w\mathcal I_Q(F_w)\le4\lambda_Nd_N
+2\sqrt{\lambda_Nd_N}=o(\lambda_N).
\]
证毕。

本稿没有证明 M 有正极限、正下界或趋零。(28.R13) 只准确划定统一量词的含义。它不说明原已冻结的某个 \(w_N\) 具有大影响，更不替换原目标为 \(w_\pm\)。任何后续声称“对任意有界原权均得低影响”的定理，必须同时承担 M 趋零这一更强后果。

## 6. 一个真正可付的部分：宏观位置权的正源回归

令 \(J\subset[8/27,19/27]\) 为固定正长度区间。把 R23 的 prime 区间改成 \(NJ\)：BV 仍是两个端点之差，\(\Pi_{N,J}\sim |J|N/L\)，小因子局部函数及 \(Z_N/(\delta\mathfrak S(N))\) 都不变。一般 Kubilius 定理的常数可依赖这个固定 J，不随 N 增长。

随后逐项重复 R24 的稀有倾斜、粗糙正权补回、大平方因子计数、有限互素例外及 \(\log p/L=1+O(1/L)\)，得
\[
\sup_{|G_N|\le1}
\left|\int1_{\{(N-m)/N\in J\}}G_N(\mathbf X)\,d\nu_N^0
-|J|E_QG_N\right|=o_J(1).
\tag{28.R15}
\]
没有将固定子区间结论宣称为短区间统一定理。

对任意固定有限分箱 \(\mathcal J=(J_1,\ldots,J_k)\)，(28.R15) 在有限个箱上相加，得到
\[
d_{\rm TV}\big(\mathcal L_{P_N}(\mathbf X,\operatorname{bin}((N-m)/N)),
Q_N\otimes (|J_j|/h)_{j=1}^k\big)=o_\mathcal J(1).
\tag{28.R16}
\]
此处只给离散分箱的 TV；没有错误地将离散素数位置与连续均匀律作 TV 比较。

**定理 28.R3。** 设 \(0\le g_N\le1\) 且在固定宏观中央区间上
\(\operatorname{Var}(g_N)\le V<\infty\)，这里 Var 表示总变差。令
\[
H_{g,N}(x)=E_{P_N}[g_N((N-m)/N)\mid\mathbf X=x],\quad
\bar g_N=h^{-1}\int_{8/27}^{19/27}g_N(t)\,dt.
\]
则对上述整个权族一致有
\[
E_Q|H_{g,N}-\bar g_N|=o(1),\qquad
\boxed{\mathcal I_Q(H_{g,N})=o(\lambda_N).}          \tag{28.R17}
\]

**证明。** 分成 k 个等长的固定箱，用每箱的代表值构造阶梯 \(g_{N,k}\)。箱内振幅总和不超过 V，故连续均匀律中的 \(L^1\) 误差至多 V/k；由 (28.R15)，实际位置中的误差也至多 \(V/k+o_k(1)\)，对 g 一致。

对于阶梯权，(28.R16) 对任意小因子测试和任意有界箱系数均统一，所以其真实回归在 \(L^1(Q)\) 中离箱均值为 \(o_k(1)\)。原回归与阶梯回归的差由条件 Jensen 和原 TV 支付。于是
\[
\limsup_{N\to\infty}\sup_g E_Q|H_{g,N}-\bar g_N|
\le 2V/k.
\]
先固定 k 取 N 极限，再令 k 增长。最后对
\(H_{g,N}-\bar g_N\) 用 (28.R6)，得到影响结论。证毕。

这项结果没有含 \(\kappa_N\mu(B_y)\)，所以不能据乘积结构把它乘回后仍宣称低影响。它支付的是原正源中的宏观位置依赖，并准确显示正 BV 输入能走到哪里。

### 6.1 完整符号的区间测试原则

固定同一个 \(\kappa_N,\chi_N\)。假设未来对每个固定宏观中央子区间 J 都证明
\[
\mathcal I_Q\!\left(
E_{P_N}[1_{\{(N-m)/N\in J\}}\kappa_N\mu(B_y)\mid\mathbf X]
\right)=o(\lambda_N).                              \tag{28.R18}
\]
则对所有 \(w_N(p)=g_N(p/N)\)、\(0\le g_N\le1\)、总变差统一有界的权族，原完整 \(F_w\) 的影响也是 \(o(\lambda_N)\)。

证明对固定 k 的阶梯用 Dirichlet 半范数三角不等式；有限个区间测试各为小量，箱系数可随 N 变化。阶梯逼近误差 H 满足
\[
|H(x)|\le E_{P_N}[\kappa_N|w_N-w_{N,k}|\mid\mathbf X=x],
\]
故其 Q 二阶质量至多 \(V/k+o_k(1)\)。由 (28.R6)，归一化影响费用为 \(O(V/k)+o_k(1)\)，再让 k 增长。

仅证明整窗的 \(w\equiv1\) 不足以覆盖 (28.R18)。逻辑反模型为：小因子 X 与两等质量宏观箱独立，令 U 为完整奇偶乘箱号 \(\pm1\)。整窗回归为0，单箱回归为奇偶的一半。该反模型只说明量词不能删，不声称实际算术 U 如此。当前原权没有已登记的统一总变差条件；(28.R18) 也尚未证明。

## 7. 跨域接入：一个算法性充分门和三个明确停止

### 7.1 加权 revealment 是可尝试的独立输入

设一个算法只通过查询坐标访问 x，使用独立随机种子 R，输出 \(Z(x,R)\in[-1,1]\)，并满足
\(F(x)=E_R Z(x,R)\)。令 \(\delta_i\) 为在 Q 与 R 下查询第 i 坐标的概率。查询决定在读到第 i 位之前不依赖其值，故用相同 R 同时运行两端点可得
\[
E_{Q_{-i}}|\Delta_iF|^2\le4\delta_i.
\]
因此
\[
\boxed{\mathcal I_Q(F)\le
4\sum_i q_i(1-q_i)\delta_i.}                        \tag{28.R19}
\]
若该加权查询量为 \(o(\lambda)\)，便提供新的算法入口；若只是一个 \(L^1(Q)\) 逼近，再用 (28.R6) 支付误差。

原真实条件均值需要合法的反射素数/粗糙条件采样，不能把产品重抽代替它。没有构造满足上述查询预算的算法。OSSS 原文的主要不等式给方差的下界方向；(28.R19) 是这里另行自证的简单查询上界，未混淆二者。[S4]

### 7.2 光有谱隙、Efron–Stein 或小单坐标影响不够

产品 Q 已有最强的谱独立性，但 Poincaré/Efron–Stein 给的是
\(\operatorname{Var}(F)\le\mathcal I_Q(F)\)，不能反向提供所需上界。[S2] 的 Glauber 结论还要求所有钉住坐标后的谱条件；原 TV 不自动供应这些条件。

对任何 \(|F|\le1\)，单坐标影响已自动有
\[
\operatorname{Inf}_i(F)\le4q_i(1-q_i)\to0
\]
，因为活跃坐标的 \(\max q_i\to0\)。完整奇偶仍有总影响约 \(4\lambda\)。MOO 的不变性定理另外承担最小原子概率、矩/超收缩常数、次数或平滑谱尾；这些量在本题不能删除。[S3] 没有从“每一坐标小”供应原总影响预算。

Malliavin add-one 与 Stein 独立重抽同样只能把当前差分重新表达；若实际动作不同时重配粗糙变量，会落回 R27 无边问题；若重配，则须支付 (28.R10) 或等价的真实条件差。一般概率恒等式不产生这个算术费用。

## 8. 一手阅读、修正搜索及准入表

本轮新读4项原始论文；另外复用已核对的 Gorodetsky/Henriot 上游，不宣称重新认证其全部证明。

| 一手文献 | 实际核读 | 当前准入 |
|---|---|---|
| [S1] Raginsky, Strong Data Processing Inequalities and Φ-Sobolev Inequalities for Discrete Channels，[arXiv v4](https://arxiv.org/pdf/1411.3575)，2016-03-30 | Definition 3.1、Proposition 3.1、Theorem 3.2 与最大相关/算子形式 | 规范与定义可用；实际完整纤维核由 (28.R11) 精确达到系数1，严格收缩不能直接准入。 |
| [S2] Anari–Liu–Oveis Gharan, Spectral Independence in High-Dimensional Expanders and Applications to the Hardcore Model，[v3](https://arxiv.org/pdf/2001.00303)，2020-09-17；[正式刊本记录](https://epubs.siam.org/doi/abs/10.1137/20M1367696) | Definitions 1.1–1.2、Theorem 1.3 的全部条件钉住量词和 Glauber 定义 | 没有原条件谱输入，也不提供某特定 U 的能量上界。刊本2021上线、编入2024卷期，未把两个日期当成矛盾。 |
| [S3] Mossel–O’Donnell–Oleszkiewicz，[Annals 正式全文](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n1-p05-p.pdf)，2010 | Hypotheses 2–3、Theorems 3.18–3.20、最小原子参数与平滑条件 | 个别影响小在本题自动成立；偏置趋零与谱尾费用未付，不能免费搬到 Gaussian。 |
| [S4] O’Donnell–Saks–Schramm–Servedio，[作者原文](https://www.cs.columbia.edu/~rocco/Public/focs05osss.pdf)，FOCS 2005，作者副本标2005-12-22 | 方差—revealment 主不等式、查询概率定义 | 不把其方向倒置；本轮 (28.R19) 直接证明，但实际算法预算未供给。 |

实际反向查询包括上述四个完整题名配 erratum/correction，以及谱独立性的条件量词、低影响的 atom 条件。检索找到了版本记录与较后证明/推广，没有取得推翻此处所用定义的正式勘误；这不是对“绝无勘误”的保证。Raginsky 最初误试不存在的 HTML v3 接口失败，随后实际读取了 PDF v4，没有拿失败页当全文。

主要检索 refs 及原稿 SHA 由伴随 sources JSON 登记。此处全部新算术桥均有稿内证明，外部定理没有替代原符号输入。

## 9. 本轮停止信号与下一项

最具体的继续目标是 (28.R9) 的同 N 真实二次纤维和，或 (28.R10) 的原 U 低费用耦合。正宏观回归已支付，不能再次把它当成粗糙符号独立。任意有界 w 的统一目标被 (28.R13) 精确改写为正质量消失；后续应保留固定原 w，或先证明其可消费的正则性，而非扩大权类。

(28.R18) 的每个固定宏观区间符号定理也是合法入口，可再作对角化。当前没有证明 (28.R9)、(28.R10)、(28.R18) 或原 \(\mathcal I_N(F_N)=o(\lambda_N)\)。E25 和剩余目标继续冻结为原状态。

