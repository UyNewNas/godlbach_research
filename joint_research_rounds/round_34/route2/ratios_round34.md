# R34 Ratios：保留原标签的有限时跨秩容量、初始化费用与熵产生边界

日期：2026-12-09，Asia/Shanghai。R33 及此前轮次全部冻结，只读 \(\texttt{prior\_round33}\) 与历史源。

**状态：原 NEXT32-ABS、原带符号纤维能量和强哥德巴赫仍未证明。** 本轮不再移植已停止的 MCC/SCP/强 Rayleigh 性质，而实际研究允许改变粗因子秩的非可逆链。新增的是：

1. 对原真实支集、原非均匀标签，证明任意平稳辅助状态链的 H 步跨秩成功质量的精确最优值。原标签的排序分布必须保留，不能仅用总质量代替。
2. 将辅助状态初始化的密度费用 M 与步数 H 放在同一命题中，给出无需 \(G/Z\) 正下界的 ABS 充分接口；该接口仍缺真实算术成功率。
3. 构造一个无需未知回归均值的原反射素数 Metropolis 提议，并准确算出其首次成功率，定位随机重采样未消去的反射素数存活率。
4. 在冻结的 \(N=10^6\) 原参数完整纤维中，证明一个真实坏 core 同时允许四步必达的平稳辅助链和任意大熵产生。该有限例只校验机制边界，不否定渐近 ABS，也不假设原 \(\chi\) 在某个标签为正。

## 1. 原对象与固定标签

沿用 R33 全部原定义：
\[
\alpha=8/27,\quad\beta=19/27,\quad L=\log N,\quad
t=16\log L,\quad\delta=t/L,\quad v=4\log t,
\]
\[
y=e^{v/\delta},\quad u=L/\log y,\quad\ell=\log u,\quad
\eta=\ell^{-A_0},\qquad A_0>0\text{ 固定}.
\]

以下一般定理处于原充分大范围，特别要求 \(y>\beta/\alpha=19/8\)；§5 的有限原参数例也已严格满足这一条件。

正源为
\[
\Omega_N=\{m:N-m\in[\alpha N,\beta N]\cap\mathbb P,\ 
\mu^2(m)=1,\ (m,N)=1\},
\]
\[
\omega_m=\log(N-m)\prod_{q\mid m}(1-q^{-\delta}),
\quad Z_N=\sum_{\Omega_N}\omega_m,\quad P_N(m)=\omega_m/Z_N.
\]
X 仍记录全部 \(q\le y\) 的因子位。每个链先定义在一个 \(P_N(X=x)>0\) 的完整纤维，故不改变 X。

对 \(1<c\le D\le N^{2/3}\)，定义真实两侧
\[
\mathcal P_c=\{cq\in\Omega_N:q>y,\ q\in\mathbb P\},\quad
\mathcal S_c=\{crs\in\Omega_N:y<r<s,\ r,s\in\mathbb P\}.
\]
两侧都保留原中央窗、互素、平方自由和反射素数条件；它们不交，且有同一个完整 X。

本稿略写
\[
A_c=\sum_{\mathcal P_c}\omega_m,\qquad
B_c=\sum_{\mathcal S_c}\omega_m
\]
分别表示旧 \(\widetilde A_c,\widetilde B_c\)，没有改质量。固定原标签
\[
\vartheta_c(cq)=w_N(N-cq)\,
\frac{\log q}{\log(cq)}\,\chi_N(N-cq,c,q),
\quad A_c^\kappa=\sum_{\mathcal P_c}\omega_m\vartheta_c(m).
\tag{34.R1}
\]
\(\vartheta_c\) 不是未知回归 \(F_N\)，也不是新选的测试；它就是原 \(w,\chi,\kappa\) 展开的该项。所有原 joint cuts 均在 \(\chi_N\) 中。

令 \(k_c=\Omega(B_y(c))\)、\(J_c=(k_c+2)(k_c+3)/2\)，
\[
\mathcal B_N=\{c:B_c<\eta A_c\},\quad
G_{\rm bad}=\sum_{c\in\mathcal B_N}A_c^\kappa/J_c.
\]
目标仍是
\[
G_{\rm bad}=o(Z_N/\ell^2).
\tag{34.ABS}
\]
若 \(A_c=0\)，则 \(A_c^\kappa=0\)，该 core 可略去。若全部原标签质量为零，目标平凡成立，不另假定正质量分支。

沿用 R33 的
\[
\rho_c=1-\frac{\log c}{\log(\beta N)}>0,\qquad
0\le\vartheta_c(m)\le\rho_c.
\tag{34.R2}
\]

## 2. 有限时最优定理：必须同时固定初始辅助律

### 2.1 允许的辅助状态与初始化

固定 c 所在的真实完整 X 纤维 \(\Omega_x\)。设 \(\widehat\Omega_x\) 是有限辅助状态空间，投影 \(\phi:\widehat\Omega_x\to\Omega_x\)，具有正平稳权 \(\widehat\omega\)，满足
\[
\sum_{\hat m:\phi(\hat m)=m}\widehat\omega_{\hat m}=\omega_m.
\tag{34.R3}
\]
链 \(\widehat K\) 保持 \(\widehat\omega\)，可非可逆、可有自环、可不连通。投影的非平凡移动须为原真实合法边。本节上界甚至不要求具体边形状，达到上界的构造只使用原三因子边及投影自环。

记平稳辅助条件律为
\(\widehat\pi_m(\hat m)=\widehat\omega_{\hat m}/\omega_m\)。
从原标签起点 m 出发时，实际辅助初始化为 \(\nu_{c,m}\)。定义密度费用
\[
\nu_{c,m}\ll\widehat\pi_m,\qquad
\frac{d\nu_{c,m}}{d\widehat\pi_m}\le M,\quad M\ge1.
\tag{34.R4}
\]
平稳条件初始化恰为 \(M=1\)。这里比较的是给定同一个 m 后的辅助条件律；原 m 的标签分布没有改。

令
\[
\tau_c=\inf\{j\ge1:\phi(\widehat M_j)\in\mathcal S_c\},
\quad
S_c(H)=\sum_{m\in\mathcal P_c}\omega_m\vartheta_c(m)
\,\mathbb P_{\nu_{c,m}}(\tau_c\le H).
\tag{34.R5}
\]
这是不归一化的原标签成功质量，H 为正整数。

### 2.2 原标签的顶部质量

对 \(0\le s\le A_c\)，定义
\[
\mathscr L_c(s)=
\max_{\substack{0\le\xi_m\le\omega_m\\
\sum_{\mathcal P_c}\xi_m\le s}}
\sum_{\mathcal P_c}\vartheta_c(m)\xi_m.
\tag{34.R6}
\]
有限集合上的最大值存在。按原 \(\vartheta_c\) 从大到小装满预算，最后一项可取分数，即达到最大值。等价地，
\[
\mathscr L_c(s)=
\min_{\lambda\ge0}\left[
\lambda s+\sum_{\mathcal P_c}\omega_m(\vartheta_c(m)-\lambda)_+
\right].
\tag{34.R7}
\]
证明是逐项
\(\vartheta\xi\le\lambda\xi+\omega(\vartheta-\lambda)_+\)，再取处于切分标签高度的 \(\lambda\)。零标签和并列标签允许任意分数切分。这是有限随机化检验的 Neyman–Pearson 排序机制；本题所需有限形式已在此自证。[S2]

特别地，
\[
\mathscr L_c(s)\le\min(A_c^\kappa,\rho_cs).
\tag{34.R8}
\]
原非均匀标签不能一般换成 \((s/A_c)A_c^\kappa\)。

### 定理34.1：带初始化费用的有限时容量，以及平稳初始化下的准确最优值

在 (34.R3)–(34.R5) 的条件下，
\[
\boxed{S_c(H)\le
\mathscr L_c\bigl(\min(A_c,MHB_c)\bigr).}
\tag{34.R9}
\]

当 \(M=1\) 时，若允许在同一真实纤维内选择有限辅助空间和合法链，准确有
\[
\boxed{\max S_c(H)=
\mathscr L_c\bigl(\min(A_c,HB_c)\bigr).}
\tag{34.R10}
\]
达到式 (34.R10) 的链只使用原 \(\mathcal P_c\leftrightarrow\mathcal S_c\) 三因子边与投影自环，且对每个原状态都满足 (34.R3)。不要求原观测、原标签或原回归均值有正下界。

**上界证明。** 令
\[
\xi_m=\omega_m\mathbb P_{\nu_{c,m}}(\tau_c\le H),\quad m\in\mathcal P_c.
\]
显然 \(0\le\xi_m\le\omega_m\)。把起点改为整个纤维的平稳辅助律，再用 (34.R4) 和事件并集界，得到
\[
\begin{aligned}
\sum_{\mathcal P_c}\xi_m
&\le M\sum_{\hat m:\phi(\hat m)\in\mathcal P_c}
\widehat\omega_{\hat m}\,
\mathbb P_{\hat m}(\tau_c\le H)\\
&\le M\sum_{j=1}^H
\sum_{\hat m}\widehat\omega_{\hat m}
\,\mathbb P_{\hat m}\{\phi(\widehat M_j)\in\mathcal S_c\}\\
&=MHB_c.
\end{aligned}
\]
最后一步只用平稳性；不要求时间可逆、不要求 Markov 投影，更未假设原粗因子独立。将 \(\xi\) 代入 (34.R6) 即得。

**匹配构造。** 置 \(s=\min(A_c,HB_c)\)。若 \(s=0\)，全部取自环即得。否则选择 (34.R6) 的一个最优分数子质量 \(\xi\)，并使 \(\sum\xi=s\)；若有零标签，可用它们补足而不改变目标。令
\[
\zeta_n=\frac{s}{HB_c}\omega_n,\quad n\in\mathcal S_c,
\qquad \sum\zeta=s/H.
\]
取以下有限辅助状态：

- 每个 \(m\in\mathcal P_c\) 有 H 个活动副本 \((m,i)\)，\(1\le i\le H\)，每个权为 \(\xi_m/H\)，以及不活动副本，权为 \(\omega_m-\xi_m\)。
- 每个 \(n\in\mathcal S_c\) 有活动副本 \((n,0)\)，权为 \(\zeta_n\)，以及不活动副本，权为 \(\omega_n-\zeta_n\)。
- 纤维中其余原状态保留其全部原权并自环。零权副本略去。

每个活动层的总权都是 \(s/H\)。转移规定：
\[
(m,i)\to(m,i-1)\quad(i\ge2)
\]
为确定性辅助移动，投影仍是 m；从 \((m,1)\) 到活动 S 层按概率 \(\zeta_n/(s/H)\) 抽样；从活动 S 层到 \((m,H)\) 按概率 \(\xi_m/s\) 抽样。不活动副本自环。

逐状态入流核验如下：P 的每个较低层从同 m 的上一层得到 \(\xi_m/H\)；P 的 H 层从 S 层得到 \((s/H)(\xi_m/s)=\xi_m/H\)；S 的活动 n 从 P 的第一层得到 \((s/H)(\zeta_n/(s/H))=\zeta_n\)。所以 \(\widehat\omega\) 平稳，且每个 m 的副本权准确加回 \(\omega_m\)。

真实 P→S 端点为 \(cq\to crs\)。原中央窗和 \(y>19/8\) 排除 \(q=r\) 或 \(q=s\)，否则两端乘积比大于 y。因此每次非平凡投影转移确实改变三枚不同粗素数位；反向同理。所有整数端点、反射素数和完整 X 保留。

按平稳条件律初始化后，一个 P 原状态处于活动副本的概率为 \(\xi_m/\omega_m\)；活动副本都在至多 H 步内到 S，不活动副本永不到 S。因此实际成功子质量就是 \(\xi_m\)，达到 (34.R10)。证毕。

**范围。** 此处选择的是保持原平稳边际的辅助链，允许重新分配原合法边上的流。它不声称保持 R31 某个已固定核的逐边流；Chen–Lovász–Pak 对一个给定 collapsed chain 的 lifting 定义还固定这些流。[S1] 更受限的核当然也满足上界，但未必达到它。上述“步数”是已规定链的转移次数，不是构造全部真实端点或从未知 S 中抽样的计算复杂度。

### 2.3 不收费的辅助重置会破坏结论

若 \(A_c,B_c>0\)，选择整数 \(h\ge A_c/B_c\)，上面构造可令 \(\xi=\omega|_{\mathcal P_c}\)，所以所有 P 点都活动。现在把每个原 m 的辅助初始化强行重置到层1，则一步必达 S，虽然 \(B_c/A_c\) 可以很小。原 m 的分布仍未变，但辅助密度恰为 h，而非1。

故不能从“某个隐藏状态算法一步成功”推出 \(B_c\gtrsim A_c\)。正确收费是 \(MH\)，不是只看 H。这个例子也说明 (34.R4) 是主命题的实质条件，不是技术备注。

## 3. 回到原 ABS：无需标签总质量正下界

对每个有效 core 可使用各自的真实链，但共享一个已证明的初始化上界 \(M_N\) 和步数 \(H_N\)。定义原失败质量
\[
\mathcal F_N(H_N)=
\sum_c\frac{A_c^\kappa-S_c(H_N)}{J_c}\ge0,
\qquad \tau_N=M_NH_N\eta_N.
\tag{34.R11}
\]
这里 \(\tau_N\) 是收费参数，不是前节的随机命中时间。

先登记原标签包络总量
\[
\mathcal R_N=\sum_c\frac{\rho_cA_c}{J_c}.
\]
它满足
\[
\boxed{\mathcal R_N\le(8+o(1))Z_N/\ell^2.}
\tag{34.R12}
\]
这是冻结 R29 粗秩低尾在新加载中的应用，不是新的分布定理。简证：对端点粗秩 K=k≥1，所有合法 \(c=m/q\) 有共同 \(J_c=(k+1)(k+2)/2\)，且
\[
\sum_{q\mid B_y(m)}\rho_{m/q}
=k(1-\log m/\log(\beta N))
+\log B_y(m)/\log(\beta N)
\le1+k\varepsilon_N,
\]
\(\varepsilon_N=\log(\beta/\alpha)/\log(\beta N)\)。
在 \(k\ge\ell/2\) 上装载至多 \(8/\ell^2+4\varepsilon_N/\ell\)；低层由原
\(P_N(K<\ell/2)\ll u^{-I(1/2)}\) 支付。乘 \(\ell^2\) 后两个余量都为 o(1)。限制 c≤D 只减小正和。

### 定理34.2：带原权的有限时充分接口

对任意 \(\tau_N<a<1\)，有
\[
\boxed{
G_{\rm bad}\le a\mathcal R_N+
\frac{\mathcal F_N(H_N)}{1-\tau_N/a}.}
\tag{34.R13}
\]

**证明。** 在 \(A_c>0\) 上设
\(\sigma_c=A_c^\kappa/(\rho_cA_c)\in[0,1]\)。
满足 \(\sigma_c<a\) 的全部标签质量至多 \(a\mathcal R_N\)。其余坏 core 上，定理34.1给
\[
S_c(H_N)\le\rho_cM_NH_NB_c
<\tau_N\rho_cA_c
\le(\tau_N/a)A_c^\kappa.
\]
所以这些坏标签至少有比例 \(1-\tau_N/a\) 留在失败质量中，求和即得。零质量 core 不参与任何除法。证毕。

若 \(\tau_N\to0\)，取 \(a=\sqrt{\tau_N}\)，则
\[
\frac{\ell^2G_{\rm bad}}{Z_N}
\le(8+o(1))\sqrt{\tau_N}
+\frac{\ell^2\mathcal F_N(H_N)/Z_N}{1-\sqrt{\tau_N}}.
\tag{34.R14}
\]
从而以下是一个准确的充分条件：
\[
\boxed{
M_NH_N\eta_N\to0,\qquad
\mathcal F_N(H_N)=o(Z_N/\ell^2)
\quad\Longrightarrow\quad\text{ABS}.}
\tag{34.HIT}
\]

没有使用 \(G_N/Z_N\)、\(A_c^\kappa/A_c\) 的正下界。标签过薄的 core 被 (34.R12) 付掉，而不是假设它们不存在。例如 \(M_N=O(1)\)、\(H_N=\lfloor\ell^{A_0/2}\rfloor\) 满足时间门，余下真正需要的是同一原权的失败质量趋零。

**证据状态。** 本轮没有证明 (34.HIT) 的成功率前提。若仅取 (34.R10) 中针对未知真实 S 质量设计的最优链，再宣称它成功，则没有新增算术：它准确退回原 \(\mathscr L_c(HB_c)\)。原标签排序也可能很尖，因此不能从未收费的平均成功率跳到原坏标签质量。

即使 ABS 最终成立，也不能由此自动推出所有割、Hall 条件或原带符号协方差小；该独立缺口保持原状。

## 4. 一个实际可定义的重采样核：仍需反射素数存活率

为检验“随机换成两个因子”是否直接绕开供应，本节构造不用 \(B_c\)、不用未知 \(F_N\) 的明确核。

使用冻结 R32 的裸集合 \(\mathcal U_{1,c},\mathcal U_{2,c}\)：余因子在 \([\alpha N/c,\beta N/c]\)，分别为一个粗素数、两个不同粗素数，并保留与 cN 互素；只暂不要求反射数为素数。记大小 \(M_{1,c},M_{2,c}\)。原范围上一致有
\[
M_{2,c}/M_{1,c}=(1+o(1))\ell.
\tag{34.R15}
\]

本节取冻结裸计数已保证全部所用 \(M_{1,c},M_{2,c}>0\) 的充分大 N；零标签 core 仍略去，因此下列提议分母均有定义。

从真实 P 点出发，以概率1/2从裸 \(\mathcal U_{2,c}\) 均匀提议；不在真实 \(\mathcal S_c\) 就拒绝。若提议真实 \(n\in\mathcal S_c\)，以
\[
\min\left(1,\frac{\omega_nM_{2,c}}{\omega_mM_{1,c}}\right)
\tag{34.R16}
\]
接受。从真实 S 点对裸 \(\mathcal U_{1,c}\) 对称提议，使用逆比率；其余概率自环，纤维外部原点亦自环。

这是 Hastings 的接受率构造 [S4]，但这里直接核对：
\[
\omega_mK(m,n)=
\frac12\min\left(\frac{\omega_m}{M_{2,c}},
\frac{\omega_n}{M_{1,c}}\right)
=\omega_nK(n,m).
\]
故保持原源；是否有跨秩边由真实 S 决定，不预设连通。原 \(w,\chi\) 只用于起点加权，不偷偷改平稳分布。

由原粗因子权剥离，对同 c 的任何真实 P/S 点，
\(\omega_n/\omega_m=1+O(t^{-4}+L^{-1})\) 一致成立。结合 \(\ell\to\infty\)，充分大 N 后 (34.R16) 的向上接受率全部为1。因此从任意 P 点，单步命中 S 的准确概率是
\[
\gamma_c=\frac{b_c}{2M_{2,c}},
\quad b_c=|\mathcal S_c|.
\tag{34.R17}
\]
未命中时仍在同一 P 点，所以
\[
S_c(H)=A_c^\kappa[1-(1-\gamma_c)^H],\qquad
\mathcal F_N(H)=\sum_c\frac{A_c^\kappa}{J_c}(1-\gamma_c)^H.
\tag{34.R18}
\]
整个式子保留实际非均匀标签，不需它们与提议独立。

若 \(a_c=|\mathcal P_c|>0\)，原权剥离及 (34.R15) 给
\[
\boxed{
\gamma_c=(1+o(1))\frac1{2\ell}
\frac{B_c}{A_c}\frac{a_c}{M_{1,c}}.}
\tag{34.R19}
\]
特别在坏 core 上 \(\gamma_c\le(1+o(1))\eta/(2\ell)\)。多出来的因子 \(a_c/M_{1,c}\) 是**同 c 的真实反射素数存活率**；裸候选计数并没有支付它，原 \(\chi\) 也不能从 (34.R18) 中删去。

这是一项实际提议及其准确失败式。它没有独立证明 (34.HIT)：所需加权几何失败和依然读取 \(b_c\) 的真实算术下界。若将 \(\gamma_c\) 用启发式素数概率代入，或忽略拒绝步数，就不再是已证输入。本轮在此停止，不把模拟的平均接受率推成逐 N 的结论。

## 5. 实际原参数坏 core：四步必达和高熵均不改变质量

本节沿用、只读 R33 已独立复核的完整 \(N=10^6\) 原 X 纤维；没有重跑其 4131 点枚举。该 X 的小因子积恰为3，其它全部 \(q\le131\) 因子位为0。冻结证书严格给
\[
136<y<137,\quad\delta>1,\quad
|\mathcal P_3|=3058,\quad|\mathcal S_3|=1073,
\]
且整个纤维恰为两侧之并。剥离公共因子 \(f_\delta(3)\) 后，每点原权在
\[
a_*=12(136/137)^2=221952/18769,\qquad b_*=14
\tag{34.R20}
\]
之间。这些是原 \(\log(N-m)f_\delta(m)\) 的界，不是换成均匀权。

取本有限诊断的 \(A_0=1\)。原 \(\log y\in(4,5)\)、\(\log N<14\) 给 \(1<u<7/2<e^2\)，所以 \(0<\ell<2\)、\(\eta>1/2\)。于是
\[
\frac{B_3}{A_3}
\le\frac{1073\,b_*}{3058\,a_*}
=\frac{140973959}{339364608}<\frac12<\eta.
\tag{34.R21}
\]
这是一个真实坏 core。若原 D≥3，它在允许父 core 范围；**没有假设 \(A_3^\kappa>0\)**，所以不能据此反驳原加权 ABS。

另一方面，
\[
4\cdot1073\,a_*>3058\,b_*
\quad\Longrightarrow\quad 4B_3>A_3.
\]
定理34.1在 H=4 时可取所有 \(\xi_m=\omega_m\)，得到保持该完整原纤维和原权的平稳辅助链：从每个 P 点按平稳辅助条件律初始化，四步内必达真实 S。任意固定原标签的成功质量均为 \(A_3^\kappa\)。

这与坏 core 并不矛盾，因为此例 \(H\eta>2\)，不满足 (34.HIT) 的渐近时间门。它是“有一个短非可逆命中构造”仍不足以取消相对供应门的实际有限检验。转移的四步不包括预先列出真实 S 或抽取其原权条件律的计算工作。

### 5.1 在同一真实源上任意提高熵产生

取真实四点
\[
\begin{array}{c|c|c}
m&N-m&\text{粗因子}\\ \hline
296337&703663&98779\\
296301&703699&283\cdot349\\
296511&703489&98837\\
299697&700303&283\cdot353
\end{array}
\]
依次组成 P–S–P–S 四环，所有标出的因子和反射数都为真素数。每条边都是 c=3 的原三因子边。

令 \(\pi\) 为该**整个4131点纤维**的原条件概率，固定
\(j=\frac18\min_{\text{四环}}\pi_m>0\)。
对 \(0<\epsilon<1/2\)，先在每条 P–S 边放对称流
\(\epsilon^2\pi_m\pi_n\)，再沿四环正向加 j、逆向加 \(\epsilon j\)，剩余行质量作为自环。

每个四环顶点的额外入流等于额外出流；对称底流也平衡。行外流至多
\[
\epsilon^2\pi_m+j(1+\epsilon)<\pi_m,
\]
所以得到平稳、不可约且有自环的真实链，保持原 \(\pi\)。不需要修改任何 \(w,\chi,\kappa\)。

以 \(Q=K-I\) 作连续时间生成元时，出跳率≤1，其平稳熵产生为
\[
\operatorname{EP}_\epsilon
=\sum_{\{m,n\}}(f_{mn}-f_{nm})
\log(f_{mn}/f_{nm}).
\]
对称非四环边贡献0；四环的每一项为
\[
j(1-\epsilon)
\log\frac{j+\epsilon^2\pi_m\pi_n}
{\epsilon j+\epsilon^2\pi_m\pi_n}.
\]
故
\[
\operatorname{EP}_\epsilon\longrightarrow\infty
\quad(\epsilon\downarrow0),
\tag{34.R22}
\]
而 \(B_3/A_3\)、所有原条件期望、原 \(\vartheta\) 及全部静态目标完全不变。特别地，这个纤维中 \(\mu(m)\) 在 P 侧为+1、S 侧为−1，
\[
E_\pi\mu=\frac{A_3-B_3}{A_3+B_3}
\ge\frac{198390649}{480338567}>\frac25.
\tag{34.R23}
\]
这不是对原 \(w\kappa\mu\) 的数值声明；未读取的原权没有被替换。

[S3] 的热力学结果约束给定率比、活动量和熵产生，不能反向推出本源的 rank 质量或带符号均值。在上述链中率比随 \(\epsilon\to0\) 发散，故不违反其上界。任意大熵产生可由小反向流造成，并不自动提供可用的相邻供应。

## 6. 文献准入与本轮实际检索

本轮沿用研究检索技能，实读原文4项；只使用 system1。动态基础源刷新由根代理承担，本稿不另宣称新的全局仓库状态。

| 来源 | 实际核读 | 本轮准入与边界 |
|---|---|---|
| S1 Chen–Lovász–Pak，STOC 1999，pp.275–281 | §§2–3 的平稳流、collapsing 定义、Theorems3.1–3.2及构造 | 记忆 lifting 可加快给定链，但所需原流/多商品拥挤仍须独立证明。本稿只保边际的类更宽，不直接套其最优混合定理 |
| S2 Neyman–Pearson，Phil.Trans.R.Soc.A231 (1933), pp.289–337 | §III(a)，pp.298–301的最优检验区域 | 原有限标签排序机制；分数原子版本在§2自证，不能产生未知算术质量 |
| S3 Nishiyama–Hasegawa，arXiv2306.15251v2（2023-10-06），PRE108,044139 | §II 定义、式(8)及 Appendix A | 平稳熵产生上界依赖活动量和最大率比；不供应原源的 rank 比值、连通或符号均值 |
| S4 Hastings，Biometrika57(1970),97–109 | §§2.1–2.2的平稳性/接受率，原文对具体应用连通性的要求 | 用于§4明确真实核；接受率正确不等于已证明有限步成功或渐近混合 |

执行了针对 lifting、2306.15251 的 correction/erratum 查询，未检得改变本稿所用声明的权威修正；不把未检得视为不存在。S3 明确使用 v2，不混用首版。Neyman–Pearson 的首个镜像及 Royal Society 原入口读取失败，随后成功读取 ENS 所存原论文扫描件；不以搜索摘要替代该正文。

### 原始链接

[S1] https://www.math.ucla.edu/~pak/papers/stoc2.pdf  
DOI: https://doi.org/10.1145/301250.301315

[S2] https://www.phys.ens.psl.eu/~nadal/Cours/MVA/Doc/Papers/Decision/StatTests/Neyman_Pearson_MostEfficientTests_1933.pdf  
DOI: https://doi.org/10.1098/rsta.1933.0009

[S3] https://arxiv.org/pdf/2306.15251  
DOI: https://doi.org/10.1103/PhysRevE.108.044139

[S4] https://www.probability.ca/hastings/hastings.pdf  
DOI: https://doi.org/10.1093/biomet/57.1.97

## 7. 停止信号与最小重启输入

| 节点 | 已完成 | 停止/重启条件 |
|---|---|---|
| R34-HIT-CAP | 原非均匀标签、真实三因子边的平稳初始化最优式及 M 收费 | 不得隐去辅助初始化；优化已给定 B 的链不能冒充 B 的算术下界 |
| R34-HIT-TO-ABS | \(MH\eta\to0\) 与原失败质量门推出 ABS，无 G 下界 | 需要一个独立描述且可估计的真实机制，使 \(\mathcal F_N=o(Z/\ell^2)\)；本轮未证 |
| R34-BARE-PROPOSAL | 原可逆提议、原权详细平衡、准确几何失败式 | 停在同 c 反射素数存活率；裸候选总数不能代替它 |
| R34-ENTROPY | 实际原坏 core 上可保持静态量而任意提高熵产生 | 熵/活动下界本身不足；若用热力学定理，须保率比、真实目标流和初始化 |
| ABS 后的原符号门 | 未付 | 仍需原带符号纤维差/割或相应可验证输入，正供应不自动给出 |

最高价值的下一输入是 (34.HIT) 的**原失败质量**，可以使用明确的非单调机制，也可以直接证明足够强的真实加权 switching。它是条件性接口，不宣称比原问题更容易。若只能写出针对已知 \(A_c,B_c\) 的最优 clock、或重复静态运输对偶，本轮已给精确最优式，应停止该纯概率优化，转向实际 \(N-crs\) 的原权算术。

有限证书只验证分数标签切分、辅助逐状态平稳性、H 步命中、初始化密度、原四点边、冻结原权包络推论与熵流代数。一般证明和渐近归一化由正文承担。证书不宣称 ABS、原符号能量或强哥德巴赫已证。

