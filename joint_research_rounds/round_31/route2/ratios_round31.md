# Round 31 · Ratios：真实三因子交换核、受限图最小见证费用与算术割门

日期：2026-12-08，Asia/Shanghai。R30 全部冻结。本稿不修改 GitHub 或 Lean。

**结论。** 原目标 \(\mathcal D_\pi(F)=o(\lambda_N)\) 仍未证明，强哥德巴赫仍未证明。本轮从 R30 的保奇偶停止门真正进入了**原同 N 支集上的三因子奇偶改变**，不再重证旧投影或符号共轭。

新增进展有四项。

1. 每条合法三位边唯一具有 \(m=cq,m'=crs\) 形式。固定公共因子 c 的真实端点组成完全二部块。利用这个原图结构，构造出不读取未知 F 的显式、可逆、保持原正测度的交换核；归一化只需每点的因子块数。
2. 对该实际核，最小二阶 witness 费用是准确的电网络量 \(2d^TL^+d\)，而且必须逐连通分量满足零和。最小有界 witness 幅度则由全部真实割的供需比精确决定。
3. 若还优化实际图上的交换概率，R30 的 \(4j^2/\epsilon\) 必须改成至少 \(4W_{1,G}(d_+,d_-)^2/\epsilon\)。给出达到此下界的明确逐点容量条件，以及恢复 R30 原常数的加权 Hall 条件。没有默认实际图完整。
4. 把有界 witness 的最小残差写成一个精确的图总变差对偶问题。这是从图像处理/网络流真正移植来的有限变分接口；原符号割供需仍须由算术证明。

有限检查既发现受限图的额外费用，也记录了通过的情况：在 N=7014、诊断 y=7 的完整真实纤维上，规范核的最小电流费用严格高于 R30 同通量完全耦合；但归一化奇偶 Hall 检查通过，因而该有限例**没有**额外的总 W1 运输距离损失。不能挑选只支持障碍的有限结果。

## 1. 原源、原权、端点范围

全部渐近参数及正概率沿用冻结 R29/R30：
\[
P_N(m)=Z_N^{-1}\log(N-m)f_\delta(m)
1_{\{N-m\in[8N/27,19N/27]\cap\mathbb P,\ \mu^2(m)=1,\ (m,N)=1\}},
\tag{31.R1}
\]
其中 \(Z_N=h_N\delta N\mathfrak S(N)\)，
\(f_\delta(m)=\prod_{q\mid m}(1-q^{-\delta})\)，N 为偶数。
\[
L=\log N,\quad t=16\log L,\quad\delta=t/L,\quad
v=4\log t,\quad y=e^{v/\delta},\quad u=t/v.
\]
完整小因子向量 X、活跃坐标、\(\lambda_N\) 均不变。记
\[
a(m)=w_N(N-m)\kappa_N(m),\quad U(m)=a(m)\sigma(m),\quad
\sigma(m)=\mu(B_y(m)),\quad F(x)=E[U\mid X=x],
\tag{31.R2}
\]
\[
\kappa_N(m)=\sum_{\substack{q\mid m,\ q\in\mathbb P\\1<m/q\le D}}
\frac{\log q}{\log m}\chi_N(N-m,m/q,q),\quad0\le a\le1.
\tag{31.R3}
\]
原 w、κ、χ 固定，未增加任何平滑、对称或平均正则性。

固定一个正质量 x 纤维，令 \(\Omega_x\) 为 (31.R1) 中 X=x 的全部 m，\(\rho_m=P_N(m\mid X=x)>0\)。下面所有图都在这个有限实际支集上构造。端点必须满足同 N、真反射素数、平方自由、互素、完整 X 相同，不能替换成粗糙随机整数。

**原权支持的处理。** 主图允许 \(a(m)=0\) 的原正源点作为中间点；它们的观测值仍严格为0，绝不改成正幅度，也不改变条件概率。如果某个方案要求只经过原非零权支持，可预先取固定顶点集合 \(V_x\subseteq\Omega_x\)，例如 \(\{a>0\}\)，并只在 V 内建边，其余原点保持自环。下面构造对这种限制仍成立，但所有质量、连通分量和费用必须重新计算。**不能从全图连通推得原非零权子图连通，也不能把概率条件化到 V 后仍沿用原 F。**

目标仍是原 A/Z 纤维公式
\[
\mathcal D_\pi(F)=\sum_{\ell,r} C_r
\frac{\beta_\ell(A_1Z_0-A_0Z_1)^2}{Z_0Z_1(Z_0+\beta_\ell Z_1)}=o(\lambda_N).
\tag{31.R4}
\]
本轮不把任何有限图计算称为这一渐近估计。

## 2. 实际三位图的完全二部块分解

设 \(y>19/8\)，这在原充分大 N 范围成立。令 \(G_3\) 的边为：两个实际点的**粗素因子集合对称差恰有3个元素**。所有边均改变 σ。此处特意研究三位奇偶改变核；若加入两位偶交换或更大块，图和费用都须重算，以下 G3 的下界不自动约束扩大的图。

对正整数 c 定义实际端点集合
\[
\mathcal P_c=\{m\in V_x:m=cq,\ q>y\text{ 为素数}\},
\]
\[
\mathcal S_c=\{m\in V_x:m=crs,\ y<r<s\text{ 均为素数}\}.
\tag{31.R5}
\]
这些集合定义已经包含 (31.R1) 的全部支集条件；特别是 q、r、s 与 c 的互素性由平方自由性保证。

### 引理 31.R1：原图是边不重叠的真实完全二部块之并

每个非空 \(\mathcal P_c\times\mathcal S_c\) 都完全包含于 G3；每条 G3 边只出现一次，其 c 为两端的 gcd。

**证明。** 若三位差全部为加入或全部为删除，m 的比例至少为三个奇素数之积，超过中央支集允许的19/8，故只能是一枚与两枚互换，写成 \(cq,crs\)，其中 c 是共同因子部分。

反过来，若 \(cq,crs\) 都是实际中央点，q 不可能等于 r 或 s：否则两点比例等于另一枚大于 y 的素数，仍超过19/8。因此 q、r、s 互异，且没有与 c 重复的因子，于是对称差恰为3、gcd 恰为 c。这个证明没有给反射素数的存在性，它只说明**已经实际存在的**端点之间无需再加一个伪独立的配对条件。证毕。

记 \(k(m)=\Omega(B_y(m))\)。每个 m 作为 \(\mathcal P_c\) 点出现 k(m) 次，作为 \(\mathcal S_c\) 点出现 \(\binom{k(m)}2\) 次。因此所属候选块数不超过
\[
\iota(k)=k(k+1)/2.
\tag{31.R6}
\]
这是真实因子表示计数。原主要层 \(k\asymp\log u\) 中是 \(O((\log u)^2)\)，不是按 N 的支集维数付费。

## 3. 不读取未知 F 的原正源交换核

对每个两侧均非空的 c，记
\[
A_c=\sum_{m\in\mathcal P_c}\rho_m,\quad
B_c=\sum_{m\in\mathcal S_c}\rho_m,\quad M_c=A_c+B_c.
\]
\(\mathcal S_c\) 内的粗因子数为同一个 \(k_c+2\)，其中 \(k_c=\Omega(B_y(c))\)。取
\[
J_c=\iota(k_c+2)=\frac{(k_c+2)(k_c+3)}2.
\]
对唯一 c 标记的三位边设无向联合质量
\[
\boxed{b_{mn}=\frac{\rho_m\rho_n}{J_cM_c}
\quad(m\in\mathcal P_c,n\in\mathcal S_c).}
\tag{31.R7}
\]
用 b 表示边导通量，以免与公共因子 c 混淆。定义
\[
K(m,n)=b_{mn}/\rho_m\quad(m\ne n),\qquad
K(m,m)=1-\sum_{n\ne m}K(m,n).
\tag{31.R8}
\]

### 定理 31.R2：该核真实、平稳、可逆，且逐行归一化已付

若 \(k=k(m)\ge1\)，则
\[
\boxed{\sum_{n\ne m}K(m,n)
\le\frac{k}{\iota(k+1)}+\frac{\binom k2}{\iota(k)}
=1-\frac4{(k+1)(k+2)}<1.}
\tag{31.R9}
\]
k=0 时没有边，取自环。故 K 是 Markov 核，\(\rho_mK(m,n)=\rho_nK(n,m)\)，并保持原 x 纤维。若使用顶点限制 V，外部点仍以原 \(\rho\) 质量自环。

**证明。** 一个 m 在 prime 侧的块中，另一侧因子数为 k+1，故每块的出去概率至多 \(1/\iota(k+1)\)，至多有 k 块。在 semiprime 侧的块中，出去概率至多 \(1/\iota(k)\)，至多有 \(\binom k2\) 块。求和得到 (31.R9)。所有边先由实际合法点构成，未接受不满足原素数支持的提议。对称性给详细平衡。证毕。

这个核没有未知均值 F。设未归一化原正权为
\(\omega_m=\log(N-m)f_\delta(m)\)。转移准确写为
\[
K(m,n)=\frac{\omega_n}{J_c\sum_{z\in\mathcal P_c\cup\mathcal S_c}\omega_z},
\tag{31.R10}
\]
条件纤维总质量、\(h_N\) 均消去。它是一个完整规定的真实交换核；其有限存在性不等于已证明一个有效渐近混合界。

### 3.1 能量与割容量化成真正的 core 质量

对任意实函数 φ，令 \(\bar\phi_P,\bar\phi_S\) 和 \(\operatorname{Var}_P\phi,\operatorname{Var}_S\phi\) 为各块两侧的原归一化均值和方差。则
\[
\boxed{\sum_{\{m,n\}\in E(G_3)}b_{mn}(\phi_m-\phi_n)^2
=\sum_c\frac{A_cB_c}{J_cM_c}
\big[(\bar\phi_P-\bar\phi_S)^2+
\operatorname{Var}_P\phi+\operatorname{Var}_S\phi\big].}
\tag{31.R11}
\]
对任意实际割 \(T\subseteq\Omega_x\)，写
\(A_c(T)=\rho(T\cap\mathcal P_c)\)、\(B_c(T)=\rho(T\cap\mathcal S_c)\)，准确割容量为
\[
\boxed{b(\partial T)=
\sum_c\frac{A_c(T)[B_c-B_c(T)]+[A_c-A_c(T)]B_c(T)}{J_cM_c}.}
\tag{31.R12}
\]
两式直接展开每个完全二部块后求和。原图的真实奇偶改变概率也准确为
\[
\epsilon_x=2\sum_c\frac{A_cB_c}{J_cM_c}.
\tag{31.R13}
\]
这些式子提供了可供原正源输入检验的明确对象，既没有把 A、B 当已知正渐近，也没有把所有割同时非退化当成自动成立。

**保留稀少连接点。** R29 允许在观测 U 中删除正质量趋零的层，但这不授权在图中删除这些顶点后继承连通或电阻界：稀少层可能是连接其它层的必要桥。本规范核在全原图上定义，其 J 随实际因子层变化；若只研究主要层，可在 U 中使用已付截断，不能不经估计同时删除图的连接点。

## 4. 实际图上的精确最小二阶 witness 费用

以下先固定原图和一组满足逐行 \(\sum_nb_{mn}\le\rho_m\) 的正边权，特别可取 (31.R7)。每条无向边任取一个方向，用关联矩阵 B 表示流的散度，令
\(L_b=B\operatorname{diag}(b_e)B^T\)。这里 B 是矩阵，不与块质量 \(B_c\) 混用。

对目标漂移 f(m)，置 \(d_m=\rho_m f(m)\)。反对称 witness \(\mathcal H(m,n)\) 对应有向流
\(j_e=b_e\mathcal H_e\)，满足
\[
E[\mathcal H(M,M')\mid M=m]=f(m)
\quad\Longleftrightarrow\quad Bj=d,
\]
\[
E\mathcal H^2=2\sum_ej_e^2/b_e.
\tag{31.R14}
\]
自环上的反对称 witness 必须为零。

### 定理 31.R3：有限原图的 Thomson–Poisson 公式

存在精确 witness 当且仅当对每个实际连通分量 C 都有
\[
\boxed{\sum_{m\in C}d_m=0.}
\tag{31.R15}
\]
满足时，
\[
\boxed{\inf E\mathcal H^2=2d^TL_b^+d,}
\tag{31.R16}
\]
最优 witness 为 \(\mathcal H_{mn}=\phi_m-\phi_n\)，其中 \(L_b\phi=d\)。\(L_b^+\) 是有限维 Moore–Penrose 逆；每个分量可独立加常数。

**证明。** 每个分量的流散度总和为0，给必要性。反之，有限连通图中的零和需求可沿一棵生成树逐叶发送，故 (31.R15) 足以构造某个流；这不要求原图有统一连通常数。

取 \(\phi=L_b^+d\)、\(j^*_e=b_e(B^T\phi)_e\)。任何其它可行流 j 都有 \(B(j-j^*)=0\)，因此
\[
2\sum_e\frac{j_e^2}{b_e}
=2d^TL_b^+d+2\sum_e\frac{(j_e-j_e^*)^2}{b_e}.
\tag{31.R17}
\]
交叉项是 \(4\phi^TB(j-j^*)=0\)。这完整证明最优性，不以抽象电网络定理替代原图核验。其物理背景是 Thomson 原理 [S1]。

对应的精确对偶为
\[
\inf E\mathcal H^2
=\sup_\phi\left[4d^T\phi-2\sum_eb_e(\nabla_e\phi)^2\right].
\tag{31.R18}
\]
不满足 (31.R15) 时，两边均为 \(+\infty\)。对任意割 T，特别得到
\[
\boxed{\inf E\mathcal H^2\ge
\frac{2d(T)^2}{b(\partial T)}.}
\tag{31.R19}
\]
零容量而需求非零时按无穷大理解。单点对需求 \(d=t(e_m-e_n)\) 的费用恰为 \(2t^2R_{\rm eff}(m,n)\)，所以真实阻断可以表现为高电阻，而不只是没有边。

### 4.1 对原 U 的量词不能省去

若 f=U−g(x)，(31.R15) 要求每个分量的原带符号均值都等于 g(x)。即使原图连通，取整个纤维这个分量仍要求 \(g(x)=F(x)\)。故“解一次 Poisson 方程”不能把未知 F 免费换成一个已知低能量 g。

若不要求精确漂移，则不限制 witness 幅度时的最佳 L2 残差准确为
\[
\inf_{\mathcal H}\|U-g-D_{\mathcal H}\|_{L^2(\rho)}^2
=\sum_C\rho(C)\big(E[U\mid C]-g(x)\big)^2.
\tag{31.R20}
\]
这是实际图分量造成的余项；与 R30 的人为奇偶分块不同，C 现在来自真实三位导通图。没有证明右边趋零，也没有假设它有正下界。

## 5. 总奇偶通量可选时：图距离运输给出精确额外费用

设 d 逐分量零和，记 \(d_+,d_-\) 为同质量的正负测度，定义
\[
W_G(d)=\min_{Bj=d}\sum_e|j_e|.
\tag{31.R21}
\]
它等于以 G3 的单位边最短路距离为费用的 \(W_1(d_+,d_-)\)：把流去环后分解为正源到负汇的路径给一方向，把运输质量沿最短路径发送给反方向。若跨越不相连分量的净需求未消失，费用为无穷大。

允许在同一实际 G3 上重新选择交换联合质量 b，仍要求
\(\sum_{e\ni m}b_e\le\rho_m\)，并给总奇偶改变预算
\(2\sum_eb_e\le\epsilon\)，以下先取 \(\epsilon>0\)。若 \(\epsilon=0\)，只有 \(d=0\) 可行且最小费用为0；非零 d 不可行。对正预算下的任何精确 witness，
\[
\boxed{E\mathcal H^2\ge\frac{4W_G(d)^2}{\epsilon}.}
\tag{31.R22}
\]
因为
\((\sum|j_e|)^2\le(\sum j_e^2/b_e)(\sum b_e)\)。这不是 R30 的完全跨块耦合公式，图的合法路径已经进入 W。

该界在如下明确条件下可达：取一个 (31.R21) 的最优流 \(j^*\)，若
\[
\boxed{\frac{\epsilon}{2W_G(d)}\sum_{e\ni m}|j_e^*|\le\rho_m
\quad\text{对每个实际点 m},}
\tag{31.R23}
\]
就令
\[
b_e=\frac{\epsilon|j_e^*|}{2W_G(d)},\quad
\mathcal H_e=\frac{2W_G(d)}\epsilon\operatorname{sgn}(j_e^*),
\tag{31.R24}
\]
其余概率放自环。这给合法交换对、原边际、准确漂移，且达到 (31.R22)。对于固定有限图、非零可行 d，总存在足够小的正 ε 满足 (31.R23)；**没有声称该阈值对原 N 一致**。d=0 的最小费用为0，无需除以 W。

### 5.1 恢复 R30 常数的准确 Hall 门

现在仅为比较 R30 的 H 分量，写 \(p=\rho(\sigma=+)\)、\(s=a_++a_-\)，并取
\[
f=\frac{s}{2}(\sigma-(2p-1)),\qquad j=p(1-p)s.
\]
当 \(0<p<1,s>0\) 时，\(d_+\) 和 \(d_-\) 的质量均为 j，故 \(W_G(d)\ge j\)。等号成立当且仅当存在**只沿真实边的一步运输**，即所有 \(T\subseteq\{\sigma=+\}\) 均满足
\[
\boxed{\frac{\rho(T)}p\le
\frac{\rho(\Gamma_G(T))}{1-p}.}
\tag{31.R25}
\]
这是有限二部图带质量的 Hall/最大流割条件 [S2]；可把正负边际接到源和汇，用最大流最小割直接证明。

若 (31.R25) 成立，最优流可取全为正到负，逐点绝对流量就是 \(|d_m|\)。于是 (31.R23) 对**所有** \(0<\epsilon\le2\min(p,1-p)\) 都成立，R30 的 \(4j^2/\epsilon\) 在这张实际受限图上确实可达。若 Hall 失败但需求仍逐分量零和，则 \(W_G(d)>j\)，需要更长路径和更大费用；不连通净需求则费用无穷大。

因此本轮没有把“图不完整”误推成“必有额外费用”。缺边是否伤及实际原需求，要由 (31.R25)、(31.R21) 或 (31.R16) 判定。

## 6. 有界 witness：精确割定理及图总变差残差

### 定理 31.R4：最小 witness 幅度

固定实际 b。对逐分量零和的 d，
\[
\boxed{\inf_{Bj=d}\max_e|j_e|/b_e
=\sup_{T:b(\partial T)>0}\frac{|d(T)|}{b(\partial T)}.}
\tag{31.R26}
\]
若有零容量割需求非零，则取值为无穷大；d=0 时为0。

必要性来自每个割上的流守恒。充分性把无向边换成两条容量 \(L_Hb_e\) 的有向边，再把正需求接到源、负需求接到汇。所有源汇割容量不小于总正需求，正好等价于 \(|d(T)|\le L_Hb(\partial T)\)。最大流最小割给可行流；两向同时流可抵消，不增加容量。有限实容量下最大值由紧致性取得，**未声称朴素 Ford–Fulkerson 迭代对原含对数实容量必在有限步终止**。[S2]

### 6.1 跨域移植的精确残差对偶

为原固定 U 和明确 g(x)，令 \(d_m=\rho_m(U(m)-g(x))\)，不先假设它零和。给定幅度预算 \(L_H\)，定义
\[
\mathcal R_{L_H}(g)^2
=\min_{|j_e|\le L_Hb_e}
\sum_m\frac{(d_m-(Bj)_m)^2}{\rho_m}.
\tag{31.R27}
\]
则有精确对偶
\[
\boxed{\mathcal R_{L_H}(g)^2
=\sup_\phi\left[
2\sum_md_m\phi_m-\sum_m\rho_m\phi_m^2
-2L_H\sum_eb_e|\nabla_e\phi|\right].}
\tag{31.R28}
\]
这就是带原顶点权的二次保真项与图总变差对偶；离散 TV、割及参数最大流的联系在 Chambolle–Darbon 原论文中有具体处理 [S3]。本题所需式子自证如下。

先用 \(\sum r_m^2/\rho_m=\sup_\phi(2r\cdot\phi-\sum\rho_m\phi_m^2)\)。最小化有限盒内的 j，线性项逐边给 \(-2L_Hb_e|\nabla_e\phi|\)。强对偶也可直接验证：若 \(j^*\) 是最小点，取 \(\phi_m^*=(d_m-(Bj^*)_m)/\rho_m\)，一阶最优条件说明每条 \(\nabla\phi^*\ne0\) 的边都在相应方向饱和，故上下界在 \((j^*,\phi^*)\) 同时取等。

对 \(\rho(T)>0\) 的集合，由测试 \(\phi=t1_T\) 得到可核的原割余量下界；空集的该项按0处理：
\[
\boxed{\mathcal R_{L_H}(g)^2\ge
\frac{(|d(T)|-L_Hb(\partial T))_+^2}{\rho(T)}.}
\tag{31.R29}
\]
取整个纤维时，右边是 \((F(x)-g(x))^2\)。因此仅有正图连通或小电阻，并不能让原中心化条件消失。

**可继续推进的充分接口。** 若对原源给出明确统一有界 g_N、已付 \(\mathcal D_\pi(g_N)=o(\lambda_N)\)，并对真实 b 证明
\[
E_X\mathcal R_{L_{H,N}}(g_N)^2=o(1),
\tag{31.R30}
\]
则相应有限盒最小流给实际交换 witness，R30 的条件期望入口与 R29 连续性推出原 \(\mathcal D_\pi(F)=o(\lambda_N)\)。预算 \(L_{H,N}\) 可明确增长，但必须实际证明 (31.R30)。常数测试已包含未知原均值，所以不能用仅控制非恒定 φ 的谱隙替代完整对偶估计。

## 7. 将导通条件退回原算术：现在真正缺少什么

块正质量不是抽象自由参数。例如 prime 侧的未归一化质量精确为
\[
\widetilde A_c=
\sum_{\substack{q>y\ {m prime}\\cq\in V_x}}
\log(N-cq)f_\delta(cq)\,
1_{N-cq\in\mathbb P},
\tag{31.R31}
\]
求和还保留中央窗、平方自由、\((cq,N)=1\) 和完整 X 条件。semiprime 侧把 q 换成不重复粗素数 r,s，得到相应 \(\widetilde B_c\)。条件概率质量是这两个原和除以同一纤维总正质量。对任意割，(31.R12) 还需要它们在 T 内外的四个分量。

### 7.1 三位收缩确实读取两真素数的算术信息

对已存在的点 \(m=crs\)，收缩邻居正好要求某个真素数 q 满足
\[
\frac{8N}{27c}\le q\le\frac{19N}{27c},\qquad
N-cq\in\mathbb P,
\quad q>y,\quad(q,cN)=1,
\tag{31.R32}
\]
并经过原端点限制。不能只用“素数在模 c 的某个剩余类有平均分布”去掉商 q 自身也为素数的条件。

当 c=1 时，若要求每个存在的两粗因子顶点均具有收缩邻居，就对每个含有该顶点的 N 要求中央 Goldbach 真素数对。这只是一个精确条件蕴含；本稿不以它宣称所有图方法等价于完整 Goldbach，也不假设这类顶点对所有 N 必存在。

更一般的 c 会随原因子变动。κ 有效标签仅保证其 cofactor \(c\le D\le N^{2/3}\)，不把所有这些模数、额外素数条件或全部割带回已付 BV 范围。冻结 R29 的 Henriot 输入是正上界与计数层控制，不能据此证明 \(\widetilde A_c,\widetilde B_c\) 的统一下界、割外导通或加权 Hall。平均正质量再大也不自动给每个实际条件纤维及每个割的条件。

### 7.2 κ 展开与 core 图的准确相遇处

原 κ 标签 q 在 m=cq 时，正好对应 (31.R5) 的 prime 侧，且 \(1<c\le D\)。因此 a>0 的每个实际点确实至少处于一个原有效标签指定的 prime 侧；这个非空性是已经给定的，不必重新猜测。

但把 q 拆成 rs 后，\(m'=crs\) 不再以 c 为“去掉一枚素数”的 cofactor。原 κ 中**没有**标签 \(q'=rs\)。所以不能把
\(\log q\,\chi(p,c,q)/\log m\)
直接搬成 \(\log(rs)\,\chi(p',c,rs)/\log m'\)：后式添加了一个原 κ 不允许的合数标签。另一端必须重新按 (31.R3) 评价全部有效素数标签，它可能为0，且 w、χ 也都须重新评价。

若改为保留某个原 q、只在 cofactor 中作三位交换，则必须把此标签及其全部联合切口作为额外约束。原图的完全二部核可以删掉不允许的边，但其正块乘积公式、导通和费用不能无条件继承。这定位了从“真实图有奇偶边”到“原 κ 带符号回归可交换”的额外接口。

## 8. 实际有限图检验：成功与损失同时记录

证书先逐点检查真反射素数、平方自由、互素及完整 X，再用两种独立方式核对 G3：粗因子集合三位差，与唯一 gcd/core 完全二部块展开。有限 y=7 是明确诊断阈值，不冒充原渐近 y_N。

| N | 真实点数 | 完整 X 纤维数 | 三位边数 | 两侧非空 core 数 |
|---:|---:|---:|---:|---:|
| 300 | 22 | 2 | 32 | 1 |
| 1000 | 53 | 4 | 236 | 2 |
| 7014 | 321 | 2 | 16924 | 7 |
| 10000 | 378 | 4 | 13217 | 9 |

所有概率数值诊断明确使用均匀正权；它们不代替原 \(\log p f_\delta\) 权。解析构造及变分公式对原权成立，证书只检验图和常数。

N=7014、X 对应小因子积1的整个真实纤维有256点。按实际 active-core 入射类型可精确缩并到12类。证书在12类上解 Poisson 方程，随后回到**全部256个原顶点**检查散度等式，而不是只比较缩并矩阵。对 \(f=\sigma-E\sigma\)，规范核的最小费用与 R30 相同总通量下的完全耦合费用之比为
\[
\frac{25915739111696268529030322633039143074469}
{25048642885573551352583402056461576163920}
\approx1.0346164952>1.
\tag{31.R33}
\]
这是固定规范核的真实缺边/导通分配费用诊断，未宣称原渐近权有相同损失。

同时，该完整有限图的归一化奇偶 Hall 检查**通过**。证书给出总整数流16335的实际一步运输，逐点核对边际。故该例 \(W_G(d)=j\)，重新优化边权时可恢复 R30 费用。固定核有费用损失，与允许重选核后的最优 W1 无额外损失并不矛盾。

图距离仍可在具体方向上产生损失。例如同一纤维的4927=13·379与4807=11·19·23是异奇偶点，直接相差5个位，没有三位边，但有合法三步路径
\[
4807\longleftrightarrow4883\longleftrightarrow4933\longleftrightarrow4927.
\tag{31.R34}
\]
三位图二部性加非邻接给距离至少3，所以距离准确为3。对这一对的单位源汇需求，W1 的距离费用是直接完整图的3倍；在 (31.R23) 可达范围内，最小二阶费用相应为9倍。该需求仅是原图上的方向诊断，不冒充原 U 的实际需求。

原图还已经含有 \(K_{130,121}\) 的真实 c=1 块，特别含明确的 \(K_{3,3}\)，所以不能把这个有限诊断图默认看作平面图。目录里关于平面/有界树宽的 L1 嵌入稿因此没有直接准入。没有从此有限例声称原渐近图的树宽具有某个增长定律。

## 9. 跨域来源、版本及反向检索

| 来源 | 实际读取范围 | 准入与限制 |
|---|---|---|
| [S1] Peter G. Doyle、J. Laurie Snell，*Random Walks and Electric Networks*，作者版2006-07-05 | §1.3 的有限网络能量、Thomson 原理及证明，原书1984 | 电网络最小能量机制准入；多源原图公式在§4自证，未从随机游走理论供应算术导通 |
| [S2] L. R. Ford Jr.、D. R. Fulkerson，*Maximal Flow Through a Network*，1956 | 出版社记录、原文可检索摘录的§1定义与最小割定理；两种 Yale PDF URL 直接打开失败 | 只登记实际读到的范围；有限实容量割判据在§6给出完整归约，不声称读完原6页或取得原实权的算法复杂度 |
| [S3] Antonin Chambolle、Jérôme Darbon，*On Total Variation Minimization and Surface Evolution Using Parametric Maximum Flows*，IJCV 84 (2009), 288–307 | 原始20页PDF的§3离散TV/子模性，§4图割/最大流及附录相关证明 | 图TV的有限变分机制准入；本题带ρ二次残差对偶在§6.1自证，原符号供需仍未付 |
| [S4] Uri Zwick，*The smallest networks on which the Ford–Fulkerson maximum flow procedure may fail to terminate*，TCS 148 (1995), 165–170 | 作者高校的正式论文记录及摘要，作者论文目录交叉核对；未声称读完6页证明 | 仅核对一般无理容量时朴素增广过程不保证终止这一算法边界，不影响有限最优值存在 |

已作 Thomson/network、Ford–Fulkerson、Chambolle–Darbon 的 correction/erratum 反向检索。返回的 Lyons–Peres 勘误属于另一部著作，未误记成 Doyle–Snell 勘误。所见结果没有给出推翻本文所用有限恒等式的修正；这不是断言“没有任何勘误”。Ford–Fulkerson 对一般实容量的朴素增广迭代不保证有限终止 [S4]，因此本稿只用有限最优值的存在及割论证；证书采用整数/有理精确检查，另行明确范围。

来源 URL、web refs、失败读取及冻结上游 SHA 见 `ratios_round31_sources.json`。动态 OpenAI/RH 总目录由根代理刷新；本路线没有重复登记目录条目为已证算术输入。

## 10. 停止信号与下一项可检验输入

| 节点 | 本轮状态 | 继续需要的实际输入 |
|---|---|---|
| `R31-TRUE-KERNEL` | 原三位图、唯一core分解、原正权可逆核及逐点归一化已证 | 可以直接作为以后原源比较的对象；不必再用独立模型代替边 |
| `R31-COMPONENT` | 逐实际连通分量零和是精确必要充分条件 | 对原固定需求证明分量均值的控制；仅声明图“通常连通”不准入 |
| `R31-ENERGY` | 最小费用 \(2d^TL_b^+d\)、所有真实割下界已证 | 对原算术 core 质量/原需求给电阻或流的可付估计 |
| `R31-HALL` | 恢复旧 \(4j^2/\epsilon\) 的真实加权 Hall 条件已证 | 原权、原纤维、全部相关割的质量比较；有限通过不替代渐近 |
| `R31-KAPPA` | 原标签拆成合数后不能继续沿用已定位 | 在另一端重评原 κ、w、χ，或证明保标签子图的独立准入 |
| `R31-TV-RESIDUAL` | 有界 witness 最小残差的图TV对偶已证 | 明确低能量 g 及原全对偶的 \(o(1)\) 界；常数模式不得删去 |

\(\mathcal O_N\)、\(B_N\) 的任何正下界均未被暗设。新增节点不支付导子预算，不改变其它路线的冻结结论。原符号能量、Ratios 带符号余项、完整强哥德巴赫全部保持 **OPEN**。

### 来源链接

[S1] https://math.dartmouth.edu/~doyle/docs/walks/walks.pdf

[S2] https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/maximal-flow-through-a-network/5D6E55D3B06C4F7B1043BC1D82D40764

[S3] https://escholarship.org/content/qt5sd211v1/qt5sd211v1_noSplash_f6744c5facc9c3810fcc6734e284e4f6.pdf

[S4] https://cris.tau.ac.il/en/publications/the-smallest-networks-on-which-the-ford-fulkerson-maximum-flow-pr/
