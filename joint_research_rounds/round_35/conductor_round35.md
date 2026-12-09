# R35 导子线：原端点平方展开的共同素因子层与张量恢复准入

日期：2026-12-09，Asia/Shanghai。父版本：`ec256c41eb9e0136901d3029aa2e7b66d47bccbe`，联合 R34。状态：**局部解析引理已给出证明；完整强哥德巴赫 NOT_PROVED。**

## 1. 本轮接续的准确目标

沿用 R34.C1–C5 的原端点，不改同一个偶数 N，不改变原模数与素数标签。令 x=2N/3，固定浅因子 D₀=1，

\[
p\asymp x^\pi,\quad r\asymp x^\rho,\quad c=pr,\quad
\pi\in(.18,.20],\quad\rho\in(.33,.35],\quad\Gamma=\pi+\rho.
\]

原两列是不交的真素数集合 \(\mathcal A\subset[A_0,2A_0]\)、\(\mathcal B\subset[B_0,2B_0]\)，其中

\[
A_0\asymp x^u,\quad B_0\asymp x^v,\quad
u\in(.28,.285],\quad v\in(.29,.295],\quad M=A_0B_0.
\]

写 a=|𝒜|、b=|ℬ|、J=ab、C\asymp x^Γ，模数集合为 𝒬。原单位分支满足 `(N,cst)=1`。整除 N 的列、非单位模数及频率仍须按以前的原分支另计；不能从此稿消失。

两列不交且为素数，所以 m=st 的有序表示唯一。允许所有原 h 独立掩码和 c 依赖系数，用零延拓写成

\[
|a_c(s,t)|\le1,\qquad
\theta_{c,T}(s,t)=-N\overline{st}/c+T/(cst)\pmod1,
\quad T\in[x/2,x].
\]

定义

\[
\Delta_c(h)=\sum_{s,t}a_c(s,t)
\{e(h\theta_{c,x}(s,t))-e(h\theta_{c,x/2}(s,t))\},
\quad H_{0,c}=cM/x.
\tag{35.C1}
\]

所有频率均为原随 h 的端点；没有冻结端点后把别的相位当原式。以下关键带 \(I_c\) 为任意 H_c 个连续整数，\(H_c\asymp H_{0,c}\)，隐常数固定。其绝对起点不影响 Dirichlet 核估计。

本轮的进展是把原平方能量中的**共同一枚素因子的非对角层**单独控制到 `1.295`，不是仅重做准确对角。剩余四枚全异素数层仍缺 `0.13+2ω+ε` 的平方能量节省。

## 2. 将平方展开按实际标签分类

令

\[
\mathcal E=\sum_{c\in\mathcal Q}\frac1{H_c}
\sum_{h\in I_c}|\Delta_c(h)|^2.
\]

把展开中的有序标签对分为：

1. D：`s₁=s₂` 且 `t₁=t₂`；
2. O：恰好一个坐标相同；
3. F：`s₁≠s₂` 且 `t₁≠t₂`。

𝒜 与 ℬ 不交，所以 F 确有四枚全异素数，亦等价于 gcd(m₁,m₂)=1；O 恰好共一枚素因子。分别保留原 a、原四个端点项及其正负号，得到准确分解

\[
\mathcal E=\mathcal E_D+\mathcal E_O+\mathcal E_F.
\tag{35.C2}
\]

每部分因对换两标签和两端点而为实数，但 **O、F 不保证非负**。下文证明的是 \(|\mathcal E_D+\mathcal E_O|\) 的上界；不把每一个局部配对当正能量，也不把 E_F 自动识别成独立的平方范数。

## 3. 原端点的近频率整除，包含异端点交叉项

对 T,U∈[x/2,x]，设

\[
\|\theta_{c,T}(m_1)-\theta_{c,U}(m_2)\|\le\delta_c.
\]

两个实扰动的差的绝对值至多 x/(cM)=1/H₀,c。基本频率的最小绝对整数代表 d 因此满足

\[
|d|\le c\delta_c+x/M,
\qquad
c\mid F_d:=N(m_1-m_2)-dm_1m_2.
\tag{35.C3}
\]

这里 d 可以随 c、端点及配对改变；计数确实遍历全部允许 d。公式来自
\(-N\bar m_1+N\bar m_2\equiv N(m_1-m_2)\overline{m_1m_2}\pmod c\)。

若 m₁≠m₂，因 `(N,m₁m₂)=1`，等式 F_d=0 会强迫 m₁m₂ 整除 m₁−m₂。M>3 时，\(|m₁−m₂|\le3M<M²\le m₁m₂\)，矛盾。所以 O、F 层的 F_d 均非零。准确对角必须单列，不能错误地向零整数应用除子数界。

对固定 m₁,m₂,d，原 c 是非零整数 F_d 的除子。原 p、r 窗不交，因此每个 c 至多对应一个原模数角色对。所有变量与 d 在固定 x 幂范围，故对任意固定 ε>0，允许的 c 数为 \(O_\varepsilon(x^\varepsilon)\)。这是确定性除子计数，不依赖平均 N，也没有借素数分布猜测。

O 层的有序标签对总数准确为

\[
L_O=ab(b-1)+ba(a-1)=ab(a+b-2).
\tag{35.C4}
\]

以 \(\delta_c=2^j/H_c\)、\(H_c\asymp cM/x\) 代入 (35.C3)，得到 O 层在全部模数中的近频率对数

\[
\mathcal N_O(j;T,U)
\ll_\varepsilon 2^j(x/M)L_Ox^\varepsilon.
\tag{35.C5}
\]

实际主幂范围有 x/M→∞；一般有限版本可将 x/M 换为 1+x/M。T、U 也可随 c 改变，证明使用的扰动上界完全一致。

## 4. 用全部 Dirichlet 核完成关键带，不只数最近邻

对 H 个连续整数，准确的几何级数给

\[
\left|\frac1H\sum_{h\in I}e(h\alpha)\right|
\le \min\{1,(2H\|\alpha\|)^{-1}\}.
\tag{35.C6}
\]

按 \(\|\alpha\|\le1/H\) 及 \(2^{j-1}/H<\|\alpha\|\le2^j/H\) 分层，(35.C5) 的 `2^j` 被核权的 `2^{-j}` 抵消。层数 O(log x)，收入 x^ε。四种端点组合逐项计价，|a|≤1，因而

\[
\boxed{|\mathcal E_O|
\ll_\varepsilon (x/M)ab(a+b)x^\varepsilon.}
\tag{35.C7}
\]

对 D 层直接使用每个端点差模至多2，得

\[
0\le\mathcal E_D\le4|\mathcal Q|ab.
\]

合并为本轮主引理：

\[
\boxed{
|\mathcal E_D+\mathcal E_O|
\ll_\varepsilon x^\varepsilon
\{ |\mathcal Q|ab+(x/M)ab(a+b)\}.
}
\tag{35.C8}
\]

它对 c 依赖的原 h 独立系数和任意原删点一致；不需要这些系数在 s,t 上可分离。独立性与随机权完全未用。

## 5. 低频、远频与全部原 h 的边界

此节延伸的对象仍只是原 D、O 配对贡献，**不声称四全异部分已受控**。

任意 H 带的异端点计数把 (35.C5) 的基本因子替换为 `1+C/H+x/M`。所以 H≥H₀,c 时，(35.C8) 同幂成立；上限 K≤x^C₀ 的全部高频带只有 O(log x) 个。

H≤H₀,c 时，沿用准确积分身份

\[
e(h\theta_{c,x}(m))-e(h\theta_{c,x/2}(m))
=\frac{2\pi ih}{H_{0,c}}\int_{1/2}^1
\frac M m e\!\left(h[-N\bar m/c+tx/(cm)]\right)dt.
\tag{35.C9}
\]

在平方中保留两个积分变量，各自的 M/m≤1。加权几何和
\(H^{-1}\sum_{h\in I}(h/H)^2e(h\alpha)\)
经有限求和分部仍以固定常数乘 (35.C6) 控制，前提是原 dyadic 带 \(H\le |h|<2H\)。因此低带 O 层增加 `(H/H₀)^2`，乘上 `C/H+x/M` 后相对关键带至多 `O(H/H₀)`；D 层增加平方因子。低频 dyadic 求和为收敛几何级数。没有遗漏 h 权变化，也没有为单个配对错误使用 Minkowski。

Fejér 非零项如果按两个单端点处理，同样可使用 (35.C3)–(35.C8) 的标签分类；其常数项和完整源重组费仍按 R34 另计。若基底方向另有未经证明的 h 依赖，本稿不能接管。

## 6. 原指数盒的精确结算与还缺什么

只用 a≪x^u、b≪x^v、|𝒬|≪x^Γ 得

\[
\mathcal E_D=O(x^{\Gamma+u+v}),\qquad
|\mathcal E_O|\ll_\varepsilon x^{1+\max(u,v)+\varepsilon}.
\]

全上角分别为

\[
\boxed{1.13,\qquad1.295=259/200.}
\tag{35.C10}
\]

R34 的准确充分门为 `2−Γ−2ω−η`，其中 ω≥0 是尚未支付的全源重组价格，η>0 是严格节省。于是 D、O 误差处在这个门内的充分条件是

\[
2\omega+\eta+\varepsilon<31/200=0.155.
\tag{35.C11}
\]

例如只比较最有利的 ω=0 情形，本层有0.155的平方能量幂余量；**没有由此证明实际 ω=0**。若通过外层 Cauchy 换算这一能量误差的振幅费用，最高为
\(x^{(.55+1.295)/2+\omega+o(1)}=x^{369/400+\omega+o(1)}\)。这只是能量分解中可吸收的误差费用，不是一个独立原振幅子和。

留下的确切开口是原四全异项的实部单侧上界：

\[
\boxed{\mathcal E_F\le x^{2-\Gamma-2\omega-\eta}}
\tag{35.C12}
\]

（可容固定常数，仍需严格指数余量及实际原权）。若证明更强的绝对值界也足够，但不是必须。E_F 不必为正，负值会帮助原总能量；不能取每项绝对值后声称利用了符号。

继续对 F 层套同一个除子计数，配对数约 `a²b²`，费用恢复 `x·M=x^{1+u+v}`，上角1.58。因此本轮确实清理了原共同因子层，但**没有改善最困难四全异层的1.58上界**。不把这一局部清理登记为完整 Q_N 数值预算付款，旧0.000191335 Q_N目标仍未证。

## 7. 跨领域再尝试：保留乘积结构的张量 RIP，及准确停止

压缩感知中的低秩张量理论提示：把 a(s,t) 展平成任意向量可能丢失重要乘积结构。因此我们检查原每个模数短带能否直接套低秩恢复的 restricted isometry property（RIP）。相关原文为 Iwen–Needell–Perlmutter–Rebrova 的 *Modewise Operators, the Tensor Restricted Isometry Property, and Low-Rank Tensor Recovery*（arXiv:2109.10454）及 Suryanarayanan–Rebrova 的 *On Trimming Tensor-structured Measurements and Efficient Low-rank Tensor Recovery*（arXiv:2502.02843）。其随机测量、随机 Fourier 或局部 trimming 的保证，均不是原确定短带的已证性质。正文核对范围另见来源记录；本段不依赖任何未核对外部定理。

对原每个 c，定义原端点差测量映射

\[
\mathscr T_c(A)_h=\sum_{s,t}A_{s,t}
\{e(h\theta_{c,x}(s,t))-e(h\theta_{c,x/2}(s,t))\},\quad h\in I_c.
\]

固定一个原 s=s₀，仅允许该行的 b 个系数自由。此时是从 ℂ^b 到 ℂ^{H_c} 的线性映射；原幂次有
\(H_c=x^{u+v+\Gamma-1+o(1)}\le x^{.13+o(1)}\)，而完整素数窗 b=x^{v+o(1)}、v>.29。因此充分大 x 时 H_c<b。秩—零化度定理给非零 β 使

\[
A=e_{s_0}\beta^T\ne0,\quad\operatorname{rank}(A)=1,
\qquad\mathscr T_c(A)=0.
\tag{35.C13}
\]

β可统一缩放至逐项模≤1。故**该原单模数短带在全部秩一输入上不可能满足正的统一 RIP 下界**。删去测量的 trimming 不会提高秩；把所有模数叠加则是另一对象，此反例未覆盖。若原支持删点后 b≤H，此维数结论也不直接适用。

这个停止只排除“先证明原短带具有通常双侧 RIP，再调用低秩恢复”这条接法。Goldbach 实际需要的是单侧上界，且方向特定；(35.C13) 不否定上界型的乘积结构估计，不给 Goldbach 反例，也不声称原实际系数恰是核向量。与 R34 任意展平向量的上范数障碍相比，这是另一个准入检查，不代替算术核心。

## 8. 停止信号与下一命题

| 机制 | 本轮状态 | 停止信号 / 重启条件 |
|---|---|---|
| 原共同素因子配对 | (35.C8) 已给一般证明；全上角1.295 | 不重复优化已可吸收层；保留原 h 独立、单位分支及 ω条件 |
| 四全异配对继续绝对计数 | 仍1.58 | 到达原门1.45−2ω以前不能称闭合；须新增带符号或更精确除子分布信息 |
| 单模数短带双侧张量RIP | H_c<b 的完整列范围被 (35.C13) 排除 | 改成实际方向的上界；或明确新增跨模数结构，不能换名重复RIP |
| 全源、浅因子、有限阈值 | 未付 | 必须列实际供应者和兼容常数，不能把局部 o(x) 当每个偶数的素数正性 |

本轮最高价值下一命题是 (35.C12)：保留原端点和所有原权，对四枚全异素数的配对给一个跨 c、h 的单侧节省。可先尝试其更局部的固定 dyadic 盒，而不是继续估计共同因子层。

## 9. 证据

一般性由 §§2–6 的解析证明承担。`conductor_round35_certificate.py` 只重放有限有理相位、异端点整除、非零例外分类、配对计数、四角指数和秩门参数；不以有限样本证明渐近估计，也不运行 Lean。所有原文与新来源的核对等级见 `source_cards_round35.md`；未认证外部整个研究项目。
