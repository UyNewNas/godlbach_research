# R34 导子线：原端点相位的短频带准入、聚集大筛及精确停止

日期：2026-12-09，Asia/Shanghai。继承 R33，不改冻结文件。**强哥德巴赫仍为 NOT_PROVED。**

本轮接续 NEXT33-CBAND。新的局部结论是：原端点随 h 的变化可以直接吸收到实际圆频率中；不把它假装成任意 h 独立方向，也不要求先支付 R22 的逐 h 分离范数。本稿完成这一原端点频带桥，并计算其所有频带及 Fejér 常数项的费用。关键平方能量上角仍是 1.58，所需门为 1.45−2ω−ε，故核心未闭合。

## 1. 原来源与量词

原计数见冻结 R21 §5、R22、R26.C2 与 R33 §§1、6。固定原浅因子后，写
\[
u_0=D_0st,\qquad c=pr,\qquad
\frac{x}{2u_0}<z\le \frac{x}{u_0},\quad
z\equiv N\overline{u_0}\pmod c,\qquad x=2N/3.
\tag{34.C1}
\]
在本稿带费用的坏盒分支，D₀=1，p、r 是不平衡的不同真素数，
\[
p\asymp x^\pi,\quad r\asymp x^\rho,\quad
\pi\in(.18,.20],\quad\rho\in(.33,.35],\quad \Gamma=\pi+\rho.
\]
原不交真素数列 \(\mathcal A\subset[A_0,2A_0]\)、\(\mathcal B\subset[B_0,2B_0]\)，
\[
A_0\asymp x^u,\quad B_0\asymp x^v,\quad
u\in(.28,.285],\quad v\in(.29,.295],\quad b_*=u+v,\quad M=A_0B_0.
\tag{34.C2}
\]
整数积 m=st 唯一，属于 [M,4M]。以下确定性引理也允许一般固定正整数 D₀，只要求 \((ND_0,c)=1\) 且所有 m 是 c 的单位。若 \((N,c)>1\)，用 R33 已隔离的非单位来源，不套用频率置换。

令 \(\mathcal P_c\) 为保留全部原 h 独立掩码后的积标签，或在完整积窗中把删去的系数置零。允许任意依赖 c 的复系数 a_c(m)，但必须不依赖 h，且
\[
|a_c(m)|\le1,\quad J_c=|\mathcal P_c|\le|\mathcal A||\mathcal B|\le O(M),
\quad A_{2,c}=\sum_{m\in\mathcal P_c}|a_c(m)|^2\le J_c.
\tag{34.C3}
\]
这包含原分支的乘积方向和 h 独立算术删点；不包含未辨明的任意 h 依赖方向。h 依赖性只在下列**准确原端点**中处理：
\[
H_{0,c}=\frac{cD_0M}{x},\qquad
\theta_{c,T}(m)=-\frac{N\overline{D_0m}}c+\frac{T}{cD_0m}\pmod1,
\]
\[
S_{c,T}(h)=\sum_m a_c(m)e(h\theta_{c,T}(m)),\quad
\Delta_c(h)=S_{c,x}(h)-S_{c,x/2}(h).
\tag{34.C4}
\]
保留原同一个 N、两个端点、频带与系数，不选“好 h”替换实际和。坏盒内 \(H_{0,c}=x^{b_*+\Gamma-1+o(1)}\to\infty\)。以下取 \(H_{0,c}\ge1\)，原截断
\[
K_c=\lceil x^\kappa H_{0,c}\rceil,\qquad \kappa>0\ \text{固定}.
\tag{34.C5}
\]
用 κ 表示截断余量，以免与目标的严格节省 ε 混淆。尚未支付的全源分离/重组价格仍记为 \(x^{\omega+o(1)}\)，不能假定 ω=0。

## 2. 容许碰撞的确定性大筛

### 引理 C34-CLUSTER

对圆上任意有限频率多重集 \(\Theta=(\theta_j)\) 及整数 H≥2，定义
\[
\mathcal D_H(\Theta)=\sup_t\#\{j:\theta_j\in[t,t+1/H]\pmod1\}.
\]
对任意 H 个连续整数 I_H 与任意复系数 a_j，
\[
\boxed{\sum_{h\in I_H}\left|\sum_j a_je(h\theta_j)\right|^2
\le4H\mathcal D_H(\Theta)\sum_j|a_j|^2.}
\tag{34.C6}
\]
H=1 时用 Cauchy 直接得到同样的宽松界。

证明：对两个圆距离小于 1/H 的标签连边，包括重合频率的不同标签。每个顶点的邻居包含于左右两个长度 1/H 的闭弧，因此度至多 \(2\mathcal D_H-2\)。贪心着色至多 \(2\mathcal D_H-1\) 色，每个色类频率间距至少 1/H。对每类用 Montgomery–Vaughan [S1, Theorem 1 与 §2 duality] 的对偶大筛，常数为 \(H+H=2H\)；只有一个频率的色类直接计算。再对色类和用 Cauchy，得 (34.C6)。没有把变化后的频率仍当成间距 1/c 的网格。证毕。

### 引理 C34-ENDPOINT

记 \(D_c=1+\lfloor3M/c\rfloor\)。对 (34.C4) 的原频率以及任意 \(T\in[x/2,x]\)，
\[
\mathcal D_H(\Theta_{c,T})
\le D_c\left(2+\frac cH+\frac{3c}{4H_{0,c}}\right)
\ll D_c(1+c/H+c/H_{0,c}).
\tag{34.C7}
\]
因此
\[
\boxed{\frac1H\sum_{h\in I_H}|S_{c,T}(h)|^2
\ll D_c A_{2,c}(1+c/H+c/H_{0,c}).}
\tag{34.C8}
\]

证明：基本频率 \(-N\overline{D_0m}/c\) 是单位剩余类网格的置换；每一剩余类至多 D_c 个整数积。端点扰动 \(T/(cD_0m)\) 全部位于一个长度不超过 \(3/(4H_{0,c})\) 的实区间。任何扰动后长度 1/H 的圆弧，其原像基本频率位于长度 \(1/H+3/(4H_{0,c})\) 的圆弧（若长度超过1，使用完整圆即可）。网格点数至多 \(2+c/H+3c/(4H_{0,c})\)。应用 (34.C6)。证毕。

本步已经把 R33 §6 未覆盖的原端点 h 依赖合法接入。它对实际 h 独立的非可分离掩码也成立；不能据此允许其它任意 h 依赖掩码。

## 3. 原两端点差保住低频因子；全部频带费用

准确的微积分恒等式是
\[
\Delta_c(h)=\frac{2\pi i h}{H_{0,c}}
\int_{1/2}^{1}\sum_m a_c(m)\frac{M}{m}
e\left(h\left[-\frac{N\overline{D_0m}}c+
\frac{tx}{cD_0m}\right]\right)\,dt.
\tag{34.C9}
\]
因为 \(M/m\le1\)，(34.C8) 对积分内系数仍有相同 A₂ 上界。在 \(H\le |h|<2H\) 的每个正或负带使用 Minkowski；较大 H 则分别控制两个端点。得到
\[
\left(\frac1H\sum_{h\asymp H}|\Delta_c(h)|^2\right)^{1/2}
\ll \min(1,H/H_{0,c})
\sqrt{D_cA_{2,c}(1+c/H+c/H_{0,c})}.
\tag{34.C10}
\]
隐常数吸收半开带、截断末带及负频率的有限倍数。原 Vaaler 系数对两端点相同，模至多常数/|h|；由 Cauchy，每个带的绝对调和价格至多 (34.C10) 右侧。

当 H≤H₀ 时，
\[
(H/H_0)^2(1+c/H+c/H_0)
\le (H/H_0)(1+2c/H_0).
\]
其 dyadic 平方根和是几何级数，不出现低频对数发散。H≥H₀ 的带各以同一量控制，数量为 \(O(1+\log(2+K_c/H_0))\)。于是
\[
\boxed{
\sum_{0<|h|\le K_c}\frac{|\Delta_c(h)|}{|h|}
\ll \sqrt{D_cA_{2,c}(1+c/H_{0,c})}
\left[1+\log(2+K_c/H_{0,c})\right].}
\tag{34.C11}
\]
本界保留全部原 h，没有 R22 逐 h 分离再取范数时的幂价格 \((K_c/H_0)^{1/2}\)。这是均方后求和的结果；不声称逐 h 的分离范数本身改善。

Fejér 误差的非零系数模至多 \(C/K_c\)。对每个端点单独作 dyadic Cauchy，利用
\[
\sum_{H\le K_c}\frac H{K_c}\sqrt{1+c/H+c/H_0}
\ll \sqrt{1+c/H_0}+\sqrt{c/K_c},
\]
有
\[
\boxed{\frac1{K_c}\sum_{0<|h|\le K_c}|S_{c,T}(h)|
\ll \sqrt{D_cA_{2,c}(1+c/H_0)},\qquad K_c\ge H_0.}
\tag{34.C12}
\]
Fejér 常数项 **另为** \(O(J_c/K_c)\)，不能删掉。这里处理的是原端点来源的局部 Fourier 展开，未认定所有原浅因子与全部来源均已准入。

## 4. 原坏盒结算：桥已补，核心仍越界

取 D₀=1。坏盒中 M>c 且 \(c/H_0=x/M\to\infty\)，所以
\[
D_c\ll M/c,\qquad A_{2,c}\ll M,\qquad
D_cA_{2,c}(1+c/H_0)\ll M^2/H_0.
\tag{34.C13}
\]
把 (34.C11)–(34.C12) 对所有原 p、r 求和，其振幅价格至多
\[
x^{\Gamma+b_*-(b_*+\Gamma-1)/2+o(1)}
=x^{(1+b_*+\Gamma)/2+o(1)}.
\]
因此原上角给
\[
\boxed{\text{振幅 }x^{1.065+\omega+o(1)},\qquad
\text{关键带平方能量 }x^{1+b_*+o(1)}\le x^{1.58+o(1)}.}
\tag{34.C14}
\]
Fejér 常数项对固定指数盒的总价至多
\[
\sum_{p,r}J_c/K_c\ll x^{1-\kappa+o(1)}.
\tag{34.C15}
\]
这是用 \(J_c\le O(M)\)、\(H_0=cM/x\) 及 \(\sum_{p,r}c^{-1}\ll x^{o(1)}\)；若再付 \(x^\omega\)，需要 κ>ω 才有严格幂余量。本稿没有证明实际全源 ω，也没有以一个形式可选 κ 消去全源开口。

与 R33 的准确平方能量充分门比较，
\[
\mathcal E_{\rm band}\ll x^{2-\Gamma-2\omega-\varepsilon}
\quad(\varepsilon>0),
\tag{34.C16}
\]
在上角要求 1.45−2ω−ε。现成 1.58 主控距它还差平方能量幂 .13+2ω+ε；开方后的幅度缺口是 .065+ω+ε/2。**这只是当前上界的缺口，不是原和的正下界。**

R33 的低导子与非单位扇区价沿用原声明；本稿没有给完整导子剥离后的 h 依赖方向另外编造 Gram 身份。若用全核实际端点 (34.C14) 的能量界去控制已减去低导子后的核心，须另按三角/Minkowski 加入旧扇区；不能把两类费用当作相互抵消。

## 5. 跨领域尝试一：短时频率集中，及其实际范数停止

Slepian 的时间—频率集中问题 [S3] 提醒我们：频率多并不使短时间矩阵自动小。这里不调用未核对的 DPSS 渐近定理，而对**原端点差矩阵**直接作有限线性代数。

取 \(H_0\ge4\)，实际整数带
\[
\mathcal I_c=\{\lceil H_0\rceil,\ldots,\lfloor3H_0/2\rfloor\},
\quad L_c=|\mathcal I_c|\asymp H_0,
\]
\[
\mathsf E_{h,m}=e_c(-Nh\overline{D_0m})
\left(e\left(\frac{hx}{cD_0m}\right)
-e\left(\frac{hx}{2cD_0m}\right)\right).
\tag{34.C17}
\]
因 m∈[M,4M]，
\[
\frac18\le \frac{hM}{2H_0m}\le\frac34,\qquad
|\mathsf E_{h,m}|^2
=4\sin^2\left(\frac{\pi hM}{2H_0m}\right)\ge2-\sqrt2.
\]
故矩阵的 Hilbert–Schmidt 范数与秩给
\[
\|\mathsf E\|_{\rm HS}^2\ge(2-\sqrt2)L_cJ_c,\quad
\operatorname{rank}\mathsf E\le L_c,
\]
\[
\boxed{\|\mathsf E\|_{\rm op}^2\ge(2-\sqrt2)J_c.}
\tag{34.C18}
\]
因此对“展平后的任意积系数、只知道 ℓ² 范数”的统一平均能量界，算子常数至少为 \(\gg J_c/H_0\)。完整真素数窗有 \(J_c=M/x^{o(1)}\)；此量与 (34.C13) 除以 A₂ 后的 \(M/H_0\) 同幂。不能在这个放松类上取得固定幂的普遍改善。这里“展平”指把 (s,t) 标签合为 m=st，不是要求所有系数等模。

**停止 C34-NORMONLY：** 放弃仅凭展平后的任意 ℓ² 系数类或无符号局部点数来省核心幂。此停止**不适用于**原实际方向、原可分离/乘积系数类；(34.C18) 的极端向量不保证有原乘积结构，也不保证原逐项模长限制或跨 c 兼容。它不是 Goldbach 反例，也不是排除进一步保留原结构的定理。

## 6. 跨领域尝试二：局部带符号能量，而非正聚集数

用 Gallagher 型局部化机制 [S2]，在圆上有以下自足接口。任取整数中心 h₀、δ=1/(4H) 和有限频率 θ_m，令
\[
\mathcal F_{c,h_0,H}(t)
=\sum_m a_c(m)e(h_0\theta_m)
1_{\{\theta_m\in(t,t+\delta]\pmod1\}}.
\tag{34.C19}
\]
圆 Fourier–Parseval 给准确恒等式
\[
\int_0^1|\mathcal F(t)|^2dt
=\sum_{k\in\mathbb Z}
\left|\widehat{1_{(0,\delta]}}(k)\right|^2
\left|\sum_m a_c(m)e((h_0+k)\theta_m)\right|^2.
\tag{34.C20}
\]
符号 k 可重标；模平方不受弧指标端点的零测差异影响。对 |k|≤H，
\[
\left|\widehat{1_{(0,\delta]}}(k)\right|
=\left|\frac{\sin(\pi k\delta)}{\pi k}\right|
\ge2\delta/\pi,
\]
k=0 用连续值 δ。因此
\[
\boxed{\frac1H\sum_{|h-h_0|\le H}|S_c(h)|^2
\ll H\int_0^1|\mathcal F_{c,h_0,H}(t)|^2dt.}
\tag{34.C21}
\]
对本稿原端点 θ 使用此式合法；两端点可分别代入，或沿 (34.C9) 保留导数积分。它指出下一步真正需要的量：**带有原相位 \(e(h_0\theta_m)\) 的局部和能量**。把其中 a 或相位取绝对值，只回到聚集大筛。

### 实际算术续推：共同 N 的近频率对

继续取 D₀=1，T=x/2 或 x，H≈H₀。先按冻结 R30 原规则隔离整除 N 的列素数，沿用其局部 .845+ω 费用；本段只讨论 \((N,m_1m_2)=1\) 的保留部分。若
\[
\|\theta_{c,T}(m_1)-\theta_{c,T}(m_2)\|\le C/H_0,
\]
则基本频率差有一个整数代表 d，满足
\[
|d|\ll c/H_0\asymp N/M,\qquad
N(m_1-m_2)\equiv d m_1m_2\pmod c.
\tag{34.C22}
\]
理由是两个端点扰动相差至多 \(3/(4H_0)\)，基本逆元差乘 \(m_1m_2\) 正是 \(N(m_1-m_2)\)。这没有把各 c 的 d 当作同一个整数；计数时对所有许可 d 求和。

设 \(F=N(m_1-m_2)-d m_1m_2\)。若 F=0，因 \((N,m_1m_2)=1\)，有 \(m_1m_2\mid m_1-m_2\)。对 M>3，\(|m_1-m_2|\le3M<M^2\le m_1m_2\)，故仅剩 m₁=m₂、d=0。这个准确对角不可放进“非零整数的除子数”中。

F≠0 时，每个 \((m_1,m_2,d)\) 只容许 \(x^{o(1)}\) 个原模数 c，因为 c|F，且 F 的大小至多固定幂 x；原不交 p、r 窗使一个 c 至多一个角色分解。因此无符号近频率对总数满足
\[
\boxed{\#\{\text{近频率对}\}
\ll |\mathcal Q|J+(1+N/M)J^2x^{o(1)}
\ll x^{\Gamma+b_*+o(1)}+x^{1+b_*+o(1)}.}
\tag{34.C23}
\]
这里 J 用完整积支持的上界统一控制各 c，\(\mathcal Q\) 是原模数集合。首项是准确对角，次项是非零整数除子计数。上角还是 1.58，未供给 (34.C16) 的节省。

**停止 C34-POSPAIR：** 同一个 N 与原素数积唯一分解已经用于 (34.C22)–(34.C23)，但只数正近邻仍达不到门。重开必须控制 (34.C19) 的原带符号能量、利用原乘积系数或提供另一个明确的跨 c、h 抵消；不把随机相位、RIP 或概率独立性当成默认算术事实。仅写 (34.C21) 仍是候选接口，尚无新的原相位供应者。

## 7. 本轮停止表和费用边界

| 节点 | 本轮数学结果 | 停止或重开条件 |
|---|---|---|
| C34-CLUSTER | 有限频率多重集的聚集大筛 | 已证局部引理，外部输入为 [S1] |
| C34-ENDPOINT | 原端点频率扰动准入及 (34.C8) | 保留 h 独立基础系数；其它 h 权另审 |
| C34-ALLBANDS | 原两端点差的全调和频带与 Fejér 非零项 | 常数项 (34.C15) 与重组费必须另计 |
| C34-NORMONLY | 原短带矩阵迹/秩障碍 | 展平后的任意 ℓ² 放松类不能统一省固定幂 |
| C34-POSPAIR | 同 N 近频率对整除关系和非零除子界 | 仍 1.58；需要原带符号能量输入 |
| C34-CORE | 真正所需平方能量 1.45−2ω−ε | 全源、浅因子、所有实际权、有效严格余量均未闭合 |

本轮没有新增完整来源的数值预算价格。\(0.00000401Q_N\) 的 R25 既付项只计一次；\(0.000191335Q_N\) 仍是未证目标。这里任何局部幂节省都不作为完成强哥德巴赫的证书。

有限核验只检查：真素数积唯一性、准确有理圆频率、扰动聚集计数、着色间距、原端点差相位范围、近频率整除及零例外、全角点有理指数。不以有限样本证明上述渐近不等式，也没有运行 Lean 核验证。

## 原始来源与准入级别

- **[S1] H. L. Montgomery 与 R. C. Vaughan, The large sieve**, Mathematika 20 (1973), 119–134，DOI 10.1112/S0025579300004708。作者全文：https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf 。本轮核读 Theorem 1、§2 的 duality 和证明；准入其 H+δ⁻¹ 的确定性不等式，(34.C6)–(34.C15) 是本稿推导。
- **[S2] Giovanni Coppola 与 Maurizio Laporta, A generalization of Gallagher's lemma for exponential sums**, arXiv:1411.1739v1（2014-10-21），后刊 Siauliai Mathematical Seminar 10(18), 29–47 (2015)。https://arxiv.org/html/1411.1739v1 。核读 §1 Lemma 的 Fourier 下界假设、§2 Plancherel 证明；本稿用圆上有限版本自证 (34.C20)–(34.C21)，没有直接搬用实线积分到离散整数频率。
- **[S3] D. Slepian, Prolate Spheroidal Wave Functions, Fourier Analysis, and Uncertainty—V: The Discrete Case**, Bell System Technical Journal 57 (1978), 1371–1430，DOI 10.1002/j.1538-7305.1978.tb02104.x。https://onlinelibrary.wiley.com/doi/abs/10.1002/j.1538-7305.1978.tb02104.x 。本轮取得原出版摘要；另定位作者 1983 年评论原文。只作时间—频率集中机制的来源，不把未核读的 DPSS 定理列为本稿输入；(34.C18) 是直接证明的有限矩阵事实。

对 Gallagher 推广、Slepian 离散情形、大筛以及近期 Kloosterman 界作 correction/erratum/withdrawn 检索。此次未发现改变 [S1]–[S2] 本次所用声明的作者修订；这只是本次覆盖记录。最新 Kloosterman 大分子/任意方向接法与旧轮去重，不再次把它登记成已支付原关键带；版本和准入边界见总来源卡。
