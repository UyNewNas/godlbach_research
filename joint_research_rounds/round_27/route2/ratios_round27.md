# Round 27 · Ratios：真实条件均值的影响预算与粗糙符号障碍

日期：2026-12-08，Asia/Shanghai。Round 26 及此前文件只读。

**结果。** 本轮没有证明原粗糙符号相消。新增一个定量桥：真实条件均值的总坐标影响若为 \(o(\lambda_N)\)，便足以控制 R26 剩余协方差，无须证明整个粗糙部分与小因子独立。对偶常数精确可算，渐近为 \(1/(4\lambda_N)\)。另证明这个门槛不受零概率小因子状态的延拓影响，并支付原 \(\kappa_N\) 中 \(\log m\) 分母冻结的费用。

噪声、差分、信息论、交换对及秩分解均落实到条件和反模型。没有找到从现有输入推出该影响预算的定理；原中央窗口严格阻断了保持其他因子不动的单坐标插入/删除链。停止信号只针对明确机制，不宣称算术不可能。E25、剩余目标和其他冻结对象不变。

## 1. 最强上游输入的复核

本轮重读 R23 主稿及独立复核、R24 正质量倾斜、R26 全标记过程及独立审查，并重新打开 Gorodetsky 正式刊本和 Henriot 正式勘误。沿用
\[
L=\log N,\quad t=16\log L,\quad\delta=t/L,\quad
v=4\log t,\quad y=e^{v/\delta},\quad h=11/27.
\]
令 R24 真实正基测度明确为
\[
\nu_N^0(\{m\})=
\frac{\log(N-m)f_\delta(m)}{\delta N\mathfrak S(N)}
1_{\{N-m\in[8N/27,19N/27]\cap\mathbb P,\ \mu^2(m)=1,\ (m,N)=1\}},
\qquad f_\delta(m)=\prod_{\ell\mid m}(1-\ell^{-\delta}).
\]
设 \(h_N=\nu_N^0(1)\)，
\[
P_N=\nu_N^0/h_N,\qquad
e_N=d_{\rm TV}(\mathcal L_{P_N}(\mathbf X),Q_N)=o(1),
\tag{27.R1}
\]
其中 \(\mathbf X=(1_{\ell\mid m})_{\ell\le y,\ell\nmid N}\)，\(Q_N\) 为原 Bernoulli 产品律，
\[
q_\ell=\frac{a_\ell}{1+a_\ell},\qquad
a_\ell=\frac{\ell-1}{\ell(\ell-2)}(1-\ell^{-\delta}),
\]
\(h_N=h+o(1)\)。由于 N 为偶数，\(\ell=2\) 不进入坐标。活跃集为
\(\mathcal P_C=(e^{1/\delta},e^{C_N/\delta}]\cap\{\ell\nmid N\}\)，
\(1<C_N\le v\)，\(\lambda_N\sim\log C_N\to\infty\)。
TV 使用事件上确界约定。

重点检查的风险：

- R23 使用一般筛序列定理，而非把固定移位推论的参数换成 \(-N\)。BV 的最大剩余类覆盖增长中心；稀有正权归一化后的必要误差 \(\tau_N/(\delta\mathfrak S(N))=o(1)\) 在原参数下有余量。
- R24 补回粗糙正权前先证明正质量规模，因此 \(1-f_\delta(B_y)\le uy^{-\delta}\) 不额外支付 \(1/\delta\)。
- R26 的条件化概率趋于1，费用为 \(2d/p_P\)。它只比较小因子及标记，**不表示每个具体历史的条件 TV 都一致小**。
- R26 测试及重复标签延拓均只能读过去；原 \(\kappa_N\mu(B_y)\) 未被纳入该控制。

未发现这些明确步骤的新漏洞；本轮不重新形式化认证全部上游证明。Gorodetsky 刊本仍有一般 Theorem 2.3；新增 Remark 5.2 后，R23 的尾和推论在刊本中编号为 Corollary 5.3，须按版本对照。[S1] Henriot 的跨坐标局部条件继续使用正式勘误。[S2]

## 2. 原协方差与真实回归函数

令
\[
U_N(m)=w_N(N-m)\kappa_N(m)\mu(B_y(m)),\qquad |U_N|\le1,
\]
\[
F_N(\mathbf x)=E_{P_N}[U_N\mid\mathbf X=\mathbf x].
\tag{27.R2}
\]
零概率状态任取模长不超过1的延拓。所有原反射素数、切口及粗糙符号仍在真实条件均值中。

对 R26 的活跃集合 \(\mathcal P_C\)，记
\[
\chi_C=(-1)^{\Omega_C},\quad
\chi_{\rm out}=\mu(A_{\rm out}),\quad
\lambda=\sum_{\ell\in\mathcal P_C}q_\ell\to\infty.
\]
TV 对未知而有界的 N 依赖函数也适用，因此
\[
E_{P_N}[w_N\kappa_N\mu(m)]
=E_{Q_N}[\chi_C\chi_{\rm out}F_N]+O(e_N).
\tag{27.R3}
\]
此合法回归转移在 R23 已有前身，不计为新相消。

当前目标是
\[
\mathcal C_N=
E_{P_N^*}\!\left[
\mu(A_{\rm out})
\operatorname{Cov}((-1)^R,U_N\mid\mathscr G_K)\right].
\]
由 R26 精确分解和 \(L^1\) 重构，
\[
h_NE_{P_N}[w_N\kappa_N\mu(m)]
=(-1)^KM_N\mathcal C_N+o(1),\qquad M_N=h+o(1).
\tag{27.R4}
\]
因此下面的新估计确实针对原剩余协方差，而不是另换符号源。

## 3. 新定量桥：奇偶的谱度数与 Dirichlet 对偶

所有差分只沿活跃坐标，其他小因子完整保留。置
\[
\psi_\ell=\frac{X_\ell-q_\ell}{\sqrt{q_\ell(1-q_\ell)}},
\qquad \psi_S=\prod_{\ell\in S}\psi_\ell.
\]
这是不齐次偏置产品律的正交基。逐坐标展开给
\[
\chi_C=\sum_{S\subset\mathcal P_C}c_S\psi_S,
\quad
c_S=(-2)^{|S|}
\prod_{\ell\in S}\sqrt{q_\ell(1-q_\ell)}
\prod_{\ell\notin S}(1-2q_\ell).
\tag{27.R5}
\]
令
\[
r_\ell=4q_\ell(1-q_\ell),\quad
\rho_N=\sum r_\ell=4\lambda+O(\delta^2),\quad
D_N=\sum_{\ell\in\mathcal P_C}{\rm Bernoulli}(r_\ell).
\]
因 \((1-2q_\ell)^2+r_\ell=1\)，有精确身份
\[
\sum_{|S|=j}c_S^2=\Pr(D_N=j).                         \tag{27.R6}
\]
目标奇偶的谱度数集中在 \(4\lambda\) 附近，不是一个固定阶数。

定义总坐标影响
\[
\mathcal I_N(F)=
\sum_{\ell\in\mathcal P_C}q_\ell(1-q_\ell)
E_{Q_{-\ell}}|F(\mathbf X_{-\ell},1)-F(\mathbf X_{-\ell},0)|^2.
\tag{27.R7}
\]
正交展开给 \(\mathcal I_N(F)=\sum_{S\ne\varnothing}|S|E_{\rm out}|\widehat F(S)|^2\)。这是一项具体的相邻小因子条件均值差预算；一般概率定理不提供它在本算术源上的大小。

**定理 27.R1。** 令
\[
a_N=E_Q\chi_C=\prod_\ell(1-2q_\ell),\qquad
V_N=\sum_{S\ne\varnothing}\frac{c_S^2}{|S|}
=E\left[\frac{1_{\{D_N>0\}}}{D_N}\right].
\]
对任意 \(|F|\le1\)，
\[
\boxed{
|E_Q[\chi_C\chi_{\rm out}F]|
\le |a_N|+\sqrt{V_N\mathcal I_N(F)}.}
\tag{27.R8}
\]
在本参数下，
\[
|a_N|=e^{-2\lambda+O(\delta^2)},\qquad
V_N=\frac{1+o(1)}{4\lambda}.                         \tag{27.R9}
\]
因此足够的新算术输入是
\[
\boxed{\mathcal I_N(F_N)=o(\lambda_N).}               \tag{27.R10}
\]

**证明。** 对非空 S 使用带权 Cauchy：
\[
\left|\sum_{S\ne\varnothing}c_S
E_{\rm out}[\chi_{\rm out}\widehat F(S)]\right|^2
\le V_N\sum_{S\ne\varnothing}|S|E_{\rm out}|\widehat F(S)|^2.
\]
常数项模长至多 \(|a_N|\)。由 \(\sum q_\ell^2=O(\delta^2)\) 得 a 的估计。
D 的均值为 \(\rho_N\)、方差至多 \(\rho_N\)。Chernoff 下尾给
\[
V_N\le
\frac1{(1-\rho_N^{-1/4})\rho_N}+e^{-c\sqrt{\rho_N}}.
\]
另一方面 Cauchy 给 \(\rho_NV_N\ge\Pr(D_N>0)^2\to1\)。证毕。

这允许影响总量增长，不要求整个粗糙联合分布趋向独立。尺度也不能普遍改善：反模型 \(F=\chi_C\chi_{\rm out}\) 有相关1及
\(\mathcal I_N(F)=\rho_N\sim4\lambda\)，渐近达到上述尺度。它不是一个真实 Goldbach 反例。

## 4. 噪声与高阶差分的实际准入条件

令 \(T_\zeta\) 以概率 \(1-\zeta\) 从原参数重抽每个活跃坐标，其他坐标不动。其在 \(\psi_S\) 上的特征值为 \(\zeta^{|S|}\)，故
\[
\|T_\zeta\chi_C\|_2^2
=\prod_\ell[1-(1-\zeta^2)r_\ell]
\le e^{-(1-\zeta^2)\rho_N}.
\tag{27.R11}
\]
自伴性给
\[
|E_Q[\chi_C\chi_{\rm out}F]|
\le\|F-T_\zeta F\|_2
+e^{-(1-\zeta^2)\rho_N/2}.                           \tag{27.R12}
\]
所以一个可尝试条件是存在 \(\eta_N\) 满足
\[
\eta_N\lambda_N\to\infty,\qquad
\|F_N-T_{1-\eta_N}F_N\|_2=o(1).                      \tag{27.R13}
\]
已有正边际不证明第二项条件。由
\(\|F-T_{1-\eta}F\|_2^2\le2\eta\mathcal I_N(F)\)，(27.R10) 可供应一种符合此要求的尺度选择。

BKS 原文以 Fourier–Walsh 谱组织噪声敏感性，但明确未处理偏置参数随维数变化的情形。[S3] 本题参数不齐次且趋零，以上身份均重新自证，未搬用不匹配的超收缩常数。

逐坐标中心化还严格给
\[
E[(X_\ell-q_\ell)F]
=q_\ell(1-q_\ell)E[\Delta_\ell F],
\]
进而
\[
\widehat F(S)=
\prod_{\ell\in S}\sqrt{q_\ell(1-q_\ell)}\,E[\Delta_SF].
\tag{27.R14}
\]
所需差分属于**原真实条件均值**，不是仅属于正权。若存在次数不超过 \(d_N\) 的近似 G，满足
\[
\|F_N-G_N\|_2=o(1),\quad
d_N\le(4-\epsilon)\lambda_N,\quad \|G_N\|_2=O(1),
\]
则 (27.R6) 和 Chernoff 给相消。有限阶矩相似不能替代这个高阶谱尾条件。

另实际读取 OpenAI007 原文固定提交的 quantitative/04-paths-trace.tex，标签 q:mixed-difference 与 q:word-product。[S5] 其单坐标中心化把均匀剩余类的指标换成“强制该剩余类减原状态”的差分；随后使用的是特定删点 Boolean 事件及对 P 坐标不变的剩余权。本文 (27.R14) 是偏置 Bernoulli 的相应基本身份，但原粗糙回归没有这些删点结构。该文迹矩在辅助剩余模型及很长起点区间平均上成立，也不能直接填入固定 N 的原回归影响。

## 5. 新稳定性：零概率状态上的延拓不影响门槛

**引理 27.R2。** 若 \(|F|,|G|\le1\)，仅在 Q 质量为 d 的集合 E 上不同，则
\[
\mathcal I_N(F-G)\le16\lambda d+8\sqrt{\lambda d}.
\tag{27.R15}
\]
故 \(d=o(1)\) 时，是否满足 \(\mathcal I_N(F)=o(\lambda)\) 与该延拓选择无关。

**证明。** 活跃重抽链的总翻转率为
\[
c(\mathbf x)=\sum_\ell
[q_\ell1_{x_\ell=0}+(1-q_\ell)1_{x_\ell=1}]
\le\lambda+\Omega_C(\mathbf x).
\]
写 \(H=F-G\)。可逆性及 \((H(x)-H(x'))^2\le2H(x)^2+2H(x')^2\) 给
\[
\mathcal I_N(H)\le2E[cH^2]\le8E[(\lambda+\Omega_C)1_E].
\]
再用
\(E[\Omega_C1_E]\le\lambda d+\sqrt{\lambda d}\)
即得。最后对 Dirichlet 半范数用三角不等式。证毕。

实际零概率状态集合的 Q 质量至多 \(e_N=o(1)\)，因此该引理确实处理了本题延拓歧义。它没有控制正实际概率状态上的粗糙条件符号。

## 6. 信息论：充分条件和联合奇偶反模型

在 R26 实际条件标记空间中，令 \(A=(-1)^R\)、\(U=U_N\)，过去为 \(\mathscr G_K\)。以自然对数定义
\(\mathcal J_N=I(A;U\mid\mathscr G_K)\)。条件 Pinsker 给
\[
\left|E[\mu(A_{\rm out})
\operatorname{Cov}(A,U\mid\mathscr G_K)]\right|
\le\sqrt{2\mathcal J_N}.                              \tag{27.R16}
\]
具体是在每个历史上比较联合律与条件边际乘积，模长1测试误差至多两倍 TV，再用 \({\rm TV}\le\sqrt{D_{\rm KL}/2}\) 和 Jensen。故 \(\mathcal J_N=o(1)\) 足够，但尚无本原源估计。

不能用一坐标信息很少替代联合条件。独立活跃坐标附加
\(U=\chi_C\)，记 \(a=\prod(1-2q_\ell)\)、
\(a_{-\ell}=\prod_{j\ne\ell}(1-2q_j)\)，则精确有
\[
I(X_\ell;U)=
H_{\rm bin}((1+a)/2)-H_{\rm bin}((1+a_{-\ell})/2).
\]
由熵亏损的导数为 \(\operatorname{arctanh}z\)，当 \(\lambda\to\infty\)、\(\max q_\ell\to0\) 时，一致有 \(|a_{-\ell}|\to0\)。取充分大 N 使 \(|a_{-\ell}|\le1/2\)，则区间上 \(|\operatorname{arctanh}z|\le2|z|\)，从而
\[
\sum_\ell I(X_\ell;U)
\le\sum_\ell r_\ell a_{-\ell}^2
\le(4\lambda+o(1))e^{-4\lambda+o(1)}\to0.              \tag{27.R17}
\]
但 \(I(\mathbf X;U)=H(U)\to\log2\)，且 \(E[\chi_CU]=1\)。相应一坐标联合 TV 也精确为
\[
2q_\ell(1-q_\ell)|a_{-\ell}|.
\]
所有一坐标相关之和趋零，仍可与完整奇偶锁定共存。

R26 的 \(E|E[A\mid\mathscr G_K]|=o(1)\) 只说明
\(H(A\mid\mathscr G_K)\to\log2\)；它没有说明 U 不携带这近一比特的未来奇偶信息。不能把高熵误认为与 U 独立。

## 7. 原 kappa 的可付局部项及秩障碍

准确形式仍为
\[
\kappa_N(m)=
\sum_{\substack{q\mid m,\ q\ {\rm prime}\\1<m/q\le D}}
\frac{\log q}{\log m}\chi_N(N-m,m/q,q),\qquad D\le N^{2/3}.
\]
实际补回的 R23 仍以“全部原联合切口”保留 \(\chi_N\)，没有给其坐标 Lipschitz 或可分离范数；不能凭有界性补上这种结构。

**可以直接支付的一项。** 在中央窗口 \(\log m=L+O(1)\)，故
\[
\widetilde\kappa_N(m)=
\frac1L\sum_q\log q\,\chi_N(N-m,m/q,q)
=\kappa_N(m)\frac{\log m}{L},
\qquad
|\widetilde\kappa_N-\kappa_N|\ll L^{-1}.               \tag{27.R18}
\]
原归一化符号和只付 \(O(L^{-1})\)。对应真实回归函数在实际正概率状态上的差一致为 \(O(L^{-1})\)；在零概率状态选择协调延拓，例如两者都置零，便得到全空间同一上界。其影响能量至多 \(O(\lambda/L^2)\)，所以不改变 (27.R10)；其他有界延拓可再用§5比较。这仅支付对数分母，没有处理标签切换、切口、中央权或粗糙符号。

**逐点少标签不等于低秩。** 每个 q 都满足 \(q\ge m/D\gg N^{1/3}>y\)。充分大 N 时每个 m 至多有3个不同标签：若有4个，
\[
(m/D)^4\le m,\qquad m^3\le D^4\le N^{8/3},
\]
与 \(m\ge8N/27\) 矛盾，例如 \(N>(27/8)^9\) 足够。

标签却可以随 m 改变。每行至多一个非零元的矩阵就可以有任意大秩，不能将“每点至多3项”当成全局秩3。单独低张量秩也不够：\(\chi_C=\prod_\ell(1-2X_\ell)\) 本身秩1，却与目标奇偶完全相关。需要的是带可付坐标影响或差分预算的分解，而不是秩这个数字。

## 8. 交换对/谱隙的实际中央窗口障碍

原测度支撑
\[
m\in[8N/27,19N/27],\qquad N-m\ {\rm prime}.
\]
若固定其余全部因子及粗糙余因子，仅插入/删除一枚活跃素数 \(\ell\)，两整数之比为 \(\ell>e^{1/\delta}>19/8\)。但两中央整数之比至多 \(19/8\)。因此这种单坐标非平凡提议必然离开原窗口，接受概率为零，尚不必检查反射素性。

改成删除一枚、插入另一枚的纯小因子交换，则保持活跃因子数的奇偶；目标奇偶是不变函数，该链不能混合两个奇偶类。要改变奇偶并留在窗口内，必须同时重配粗糙余因子及反射素数，需新的实际算术耦合。

Chatterjee 定理要求实际交换性与反对称条件漂移身份。[S4] 在产品模型造独立重抽样本不满足原反射素数源上的这些条件。本段只排除上述具体提议，不排除所有多坐标、粗糙部分共同改变的可逆链。

## 9. 粗糙截断与较弱的对角化目标

R23 已证明可在原正质量下局部化到
\(A_y=N^{o(1)}\)、\(B_y\ge(8/27)N^{1-o(1)}\)。
因此截成 \(B_y\le N^\beta\)、固定 \(\beta<1\)，不能由一个小的绝对尾预算支付。这是沿用事实，不重报为新进展。粗糙素因子数截至固定阶也没有已证小尾；\(\Omega(B_y)\le u\to\infty\) 和至多3个大标签均不提供该尾概率。

对角化可以比“每个固定参数对都趋零”更弱。只需某条固定参数序列 \((K_j,C_j)\) 满足支撑尾 \(r_j\to0\)，并对原完整带符号混合证明
\[
\limsup_{N\to\infty}|\mathcal B_N(K_j,C_j)|
\le\eta_j,\qquad\eta_j\to0.                           \tag{27.R19}
\]
这里 \(\mathcal B_N\) 包含原 kappa、反射素数与完整 Beta 积分。逐 j 选择规模阈值，再作阶梯增长，即由 R26 重构闭合；不必证明所有参数对或所有固定 s 的定理，但必须证明这个同源标量界。

影响桥供应一个新的充分路线：沿某个 \(C_j\to\infty\)，证明
\[
\limsup_{N\to\infty}
\frac{\mathcal I_{N,C_j}(F_N)}{\Lambda(C_j)}
\le\eta_j\to0,\qquad\Lambda(C)=I(C)-I(1).              \tag{27.R20}
\]
再令 \(K_j/\Lambda(C_j)\to\theta\in(0,1)\)，可合法对角化。该算术条件尚未供应。

## 10. 停止信号

| 机制 | 本轮可核验结果 | 继续所需真实输入 |
|---|---|---|
| Fourier–Walsh/Dirichlet | 常数 \(V_N\sim1/(4\lambda_N)\) | 原回归影响 \(o(\lambda_N)\) |
| 噪声算子 | 完整误差分解 (27.R12) | \(\eta\lambda\to\infty\) 时原回归噪声稳定 |
| 高阶差分 | 中心化身份和谱截止条件 | 原条件均值的高阶谱尾界 |
| 条件互信息 | (27.R16) | 联合条件信息小量，一坐标信息不足 |
| 原 kappa | 分母冻结 \(O(1/L)\)、至多3标签 | 标签/切口/粗糙符号的影响预算 |
| 交换对 | 单坐标链无边、纯交换保持奇偶 | 保留实际源且能改变奇偶的粗糙耦合 |
| 粗糙截断 | 粗糙变量仍接近 N 尺度 | 真正可付的粗糙符号尾 |
| 对角化 | 一条同源参数序列已足够 | (27.R19) 或 (27.R20) |

下一步最具体的算术量是 (27.R7)。本轮只支付了原 kappa 对数分母造成的影响；其余没有取得亚线性预算，强哥德巴赫仍未完成。

## 11. 原始来源、修订及有限证书

- **[S1]** O. Gorodetsky, *A Kubilius model for sieve-theoretic sequences*：[arXiv v1](https://arxiv.org/html/2608.14190v1)，[正式刊本](https://link.springer.com/content/pdf/10.1007/s10476-026-00178-w.pdf)。核读一般 Theorem 2.3 与尾和入口；刊本新增 Remark 5.2 后，相关推论编号为5.3。refs：turn989216736view0、turn989216736view2、turn489132510view2、turn489132510view3、turn528505834view3。没有把未检出新勘误解释为不存在勘误。
- **[S2]** K. Henriot，[正式勘误](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nairtenenbaum_uniform_with_respect_to_the_discriminanterratum.pdf)，2014；ref turn233915351view3。跨坐标局部条件仍按修正版本消费。
- **[S3]** Benjamini–Kalai–Schramm，[Noise sensitivity of boolean functions and applications to percolation](https://www.numdam.org/article/PMIHES_1999__90__5_0.pdf)，IHÉS 90 (1999), 5–43。核读 §§1.5–1.7 的谱表述与偏置量词；refs turn233915351view0、turn989216736view3。未把其固定偏置定理直接用于本题趋零且不齐次的参数。
- **[S4]** S. Chatterjee，[Stein’s method for concentration inequalities, v2](https://arxiv.org/html/math/0604352v2)，2006修订、2007发表。核读 Theorem1.5 与独立重抽示例；refs turn489132510view0、turn528505834view5。其交换性与条件漂移假设不自动适用于原素数源。
- **[S5]** OpenAI math 固定提交 231fff3d84657fd4e36282e32c099d048bbe6b68，[quantitative/04-paths-trace.tex](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/build/quantitative/04-paths-trace.tex)。通过 GitHub fetch 实际取得全文；核读 q:word-product、q:mixed-difference、q:trace 的定义与量词。这里只核对接口，不独立认证全篇未发表证明。
- 另检索 Fedotov–Harremoës–Topsøe, *Refinements of Pinsker’s inequality*, IEEE TIT 49 (2003), DOI 10.1109/TIT.2003.811927；正式全文接口未成功，未使用其高阶改进。本文仅用标准 Pinsker，并在§6明示 TV 规范及条件化。

本地输入为 round27/dependencies/ratios_round23.md 及其独立复核、原 round24_bundle 的 ratios_round24.md、冻结 R26 Ratios 主稿及交审。

ratios_round27_certificate.py 使用有理数核验偏置正交展开、谱度数、影响/对偶界、噪声身份、延拓能量、坐标相关反模型及实际中央整数的单因子无边性质。有限证书不证明逐 N 的影响预算，没有 Lean 核验或 Goldbach 完成声明。

