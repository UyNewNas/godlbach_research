# R32 Ratios：原 core 供应、精确因子扩展与反射素数存活率

日期：2026-12-08，Asia/Shanghai。R31 及更早轮次全部冻结。本轮不改远程或 Lean。

**状态：NEXT31-CORE-SUPPLY 未证明，原符号能量及强哥德巴赫仍未证明。** 本轮得到三个可独立证明的局部结果：原正质量的因子扩展恒等式；原 c 全范围内的统一裸候选供应；原标签总量 G 与坏标签质量的正确绝对归一化。实际核读 switching、Palm/插入容忍度等原文，并给出一个只需对数级相对熵控制的充分接口。该接口的原算术输入仍未支付。

## 1. 固定原源、同一 N 及候选量词

沿用 R31 §1，令
\[
\alpha=8/27,\quad\beta=19/27,\quad
\omega_m=\log(N-m)f_\delta(m),\qquad
f_\delta(m)=\prod_{\ell\mid m}(1-\ell^{-\delta}),
\]
\[
L=\log N,\quad t=16\log L,\quad\delta=t/L,\quad
v=4\log t,\quad y=e^{v/\delta}=N^{1/u},\quad u=t/v.
\tag{32.R1}
\]
原正支集及概率为
\[
\Omega_N=\{m:N-m\in[\alpha N,\beta N]\cap\mathbb P,\
\mu^2(m)=1,\ (m,N)=1\},\qquad P_N(m)=\omega_m/Z_N.
\]
以下先在固定完整小因子向量 X 的纤维内构造，再汇总。因新增素数均大于 y，core c 的小因子向量已经决定该纤维，全局求和不会重复同一 c。

使用 R31 默认的全部正源顶点；原 \(w,\chi\) 进入原标签幅度。若另将邻居限制到非零观测支持，本稿裸候选供应不能直接沿用，必须重做额外掩码。这不是从原标签中删除 \(\chi\)。

记
\[
\widetilde A_c=\sum_{\substack{q>y,\ q\in\mathbb P\\cq\in\Omega_N}}\omega_{cq},
\qquad
\widetilde B_c=\sum_{\substack{y<r<s,\ r,s\in\mathbb P\\crs\in\Omega_N}}\omega_{crs}.
\tag{32.R2}
\]
每个端点仍通过原平方自由、互素、反射素数、中央窗和完整 X 条件。只有标签侧限制 \(1<c\le D\le N^{2/3}\)：
\[
A_c^\kappa=
\sum_{\substack{q>y,\ q\in\mathbb P\\cq\in\Omega_N}}
\omega_{cq}w_N(N-cq)\frac{\log q}{\log(cq)}
\chi_N(N-cq,c,q)\,1_{\{1<c\le D\}}.
\tag{32.R3}
\]
全部原联合切口仍在 \(\chi_N\) 中。令
\[
k_c=\Omega(B_y(c)),\quad J_c=(k_c+2)(k_c+3)/2,\quad
G_N=\sum_c A_c^\kappa/J_c.
\]
给定固定 \(A_0>0\)，置 \(\ell=\log u\)、\(\eta_N=\ell^{-A_0}\)，
\[
\mathcal B_N=\{c:\widetilde B_c<\eta_N\widetilde A_c\},\qquad
G_N^{\rm bad}=\sum_{c\in\mathcal B_N}A_c^\kappa/J_c.
\tag{32.R4}
\]
NEXT31 是 \(G_N^{\rm bad}=o(G_N)\)，只沿 \(G_N>0\) 的 N 理解。若 \(G_N=0\)，原标签幅度在正支集上为零，各相关质量均为零。没有预设任何正下界。

## 2. 原权统一剥离，原 \(\chi,w\) 保留

设真实计数
\[
a_c=\#\{q>y:cq\in\Omega_N,\ q\in\mathbb P\},\quad
b_c=\#\{y<r<s:crs\in\Omega_N,\ r,s\in\mathbb P\}.
\]
令 \(e_N=t^{-4}=y^{-\delta}\)。平方自由性和中央窗给出显式统一界：
\[
\begin{aligned}
f_\delta(c)(L+\log\alpha)(1-e_N)a_c
&\le\widetilde A_c\le f_\delta(c)(L+\log\beta)a_c,\\
f_\delta(c)(L+\log\alpha)(1-e_N)^2b_c
&\le\widetilde B_c\le f_\delta(c)(L+\log\beta)b_c.
\end{aligned}
\tag{32.R5}
\]
因此在 \(a_c>0\) 上，
\[
\boxed{\frac{\widetilde B_c}{\widetilde A_c}
=\left(1+O(t^{-4}+L^{-1})\right)\frac{b_c}{a_c}.}
\tag{32.R6}
\]
\(b_c=0\) 时两边准确为零，相对记号以 (32.R5) 理解。

对标签侧令
\[
\psi_c=1-\frac{\log c}{L}\ge1/3,\qquad
H_c=\sum_{\substack{q>y,\ cq\in\Omega_N\\q\in\mathbb P}}
w_N(N-cq)\chi_N(N-cq,c,q).
\]
因 \(\log(cq)=L+O(1)\)，有 \(\log q/\log(cq)=\psi_c+O(L^{-1})\)。逐项非负性给
\[
\boxed{A_c^\kappa=f_\delta(c)L\psi_cH_c
\left(1+O(t^{-4}+L^{-1})\right),\quad1<c\le D.}
\tag{32.R7}
\]
当 \(H_c=0\) 时准确为零。原 \(H_c\) 未换成常数，没有增加其平滑性或 c 平均正则性。

## 3. 精确向上因子恒等式：子 core 不能截在 D

在固定 X 纤维内，对所有 c 定义 (32.R2)，暂不截断 c。设
\[
(T_yA)_c=\sum_{\substack{r>y,\ r\in\mathbb P\\r\nmid c}}A_{cr}.
\]
所有和有限，因为原端点不超过 \(\beta N\)。

**定理 32.R1。**
\[
\boxed{(T_y\widetilde A)_c=2\widetilde B_c.}
\tag{32.R8}
\]
证明：一个真实端点 \(m=crs\) 在左边准确出现两次，分别先取 r、剩下 s，或先取 s、剩下 r；都使用同一个 \(\omega_m\)。平方自由性排除重复或与 c 重叠的素数。完整 X 不变。反过来每个左侧项都产生这样的端点。没有使用两次反射素数事件的独立性。

若 \(\widetilde A_c^{(j)}\) 计余因子恰有 j 枚不同粗素数的原正质量，则同理
\[
T_y\widetilde A^{(j)}=(j+1)\widetilde A^{(j+1)},\qquad
T_y^h\widetilde A^{(1)}=(h+1)!\widetilde A^{(h+1)}.
\tag{32.R9}
\]
这是有限因子计数，不能称为 Poisson 或独立点过程定理。

原有效标签只限制父 core \(c\le D\)。子 core \(cr\) 可超过 D；截断 \(\sum_{cr\le D}\widetilde A_{cr}\) 只能得到部分供应。也不能将 \(\widetilde A_{cr}\) 换成 \(A_{cr}^\kappa\)，后者插入了另一个原选择标签、\(\chi\) 与对数权。

## 4. 实际可证的统一裸候选供应

本节只去掉 \(N-cn\) 为素数的条件，保留粗度、平方自由和与 cN 互素。令 \(x_c=N/c\)、\(h_c=\log x_c\)、\(u_c=h_c/\log y\)，定义
\[
\begin{aligned}
M_{1,c}&=\#\{q\in[\alpha x_c,\beta x_c]\cap\mathbb P:
q>y,\ (q,cN)=1\},\\
M_{2,c}&=\#\{(r,s):y<r<s,\ r,s\in\mathbb P,\
rs\in[\alpha x_c,\beta x_c],\ (rs,cN)=1\}.
\end{aligned}
\tag{32.R10}
\]
窗口随 c 变化，没有将各 c 的区间看成同一个固定区间。

### 定理 32.R2：原 c 全范围内的裸供应

当 N 充分大，统一于平方自由、\((c,N)=1\) 的 \(1<c\le D\le N^{2/3}\)，
\[
\boxed{
M_{1,c}=(1+o(1))\frac{(\beta-\alpha)x_c}{\log x_c},\quad
M_{2,c}=(1+o(1))\frac{(\beta-\alpha)x_c}{\log x_c}\log u_c.}
\tag{32.R11}
\]
从而
\[
\boxed{M_{2,c}/M_{1,c}=(1+o(1))\log u}
\tag{32.R12}
\]
一致成立。只使用普通 PNT 与第二 Mertens 定理 [S1–S2]，没有使用增长模数素数分布。

**证明。** \(N^{1/3}\le x_c\le N/2\)，故 \(h_c\asymp L\)、\(u/3\le u_c\le u\)。充分大时 \(u>8\)，prime 候选均大于 y。普通 PNT 在参数至少 \(\alpha N^{1/3}\) 的固定比例区间上一致给第一主项；其中整除 cN 的素数至多 \(\log(cN)/\log(\alpha x_c)=O(1)\)。

先不施加 \((rs,cN)=1\)。按较小 r 求和，在 \(y<r\le\sqrt{\alpha x_c}\) 上等于下面的和加 \(O(1)\)；闭窗下端 \(rs=\alpha x_c\) 至多贡献一个无序半素数点：
\[
\sum_{y<r\le\sqrt{\alpha x_c}}
[\pi(\beta x_c/r)-\pi(\alpha x_c/r)].
\]
所计 s 至少为 \(\sqrt{\alpha x_c}\gg N^{1/6}\)，故 PNT 误差一致。由 \(\pi(z)=z/\log z+O(z/\log^2z)\)，该和为
\[
(\beta-\alpha)x_c
\sum_{y<r\le\sqrt{\alpha x_c}}\frac1{r(h_c-\log r)}
+O\!\left(\frac{x_c(\log u+1)}{h_c^2}\right).
\tag{32.R13}
\]
余下 \(r\in[\sqrt{\alpha x_c},\sqrt{\beta x_c}]\) 贡献 \(O(x_c/h_c^2)\)；条件 \(r<s\) 保留。

第二 Mertens 定理和 Stieltjes 分部积分给
\[
\begin{aligned}
\sum_{y<r\le\sqrt{\alpha x_c}}\frac1{r(h_c-\log r)}
&=\int_{\log y}^{\log\sqrt{\alpha x_c}}\frac{dt}{t(h_c-t)}
+O\!\left(\frac1{h_c\log y}\right)\\
&=\frac1{h_c}
\left[\log(u_c-1)+O\!\left(h_c^{-1}+(\log y)^{-1}\right)\right].
\end{aligned}
\tag{32.R14}
\]
这里使用正确的 \(O(1/\log y)\) 一致余量，不能换成对随动 y 不成立的 \(O(1/\log x_c)\)。由 \(u_c\ge u/3\to\infty\)，主项可写成 \(\log u_c\)。

最后删除含 \(\ell\mid cN,\ell>y\) 的候选。另一素数至少为 y，Chebyshev 上界和
\(\#\{\ell\mid cN:\ell>y\}\ll u\) 给总删量
\[
\ll\frac{x_c}{\log y}
\sum_{\substack{\ell\mid cN\\\ell>y}}\frac1\ell
\ll\frac{x_cu^2}{yL}.
\tag{32.R15}
\]
相对主项为 \(O(u^2/(y\log u))=o(1)\)，对 c 一致。得到 (32.R11)；再用 \(\log u_c=\log u+O(1)\) 即得 (32.R12)。证毕。

本定理没有统计反射端素数，因而没有证明 \(\widetilde B_c>0\)。

### 4.1 几何阈值与局部根数

有限尺度若 \(\beta N/c\le y^2\)，则 \(M_{2,c}=\widetilde B_c=0\)。原充分大 \(u>8\) 下 \(N^{1/3}\gg y^2\)，这个简单空区间在全部 \(c\le N^{2/3}\) 上最终消失。把原 y 公式代入普通大小的 N 常仍有 \(u<8\)，不能拿这些点直接检验冻结的充分大范围。

给定 \((c,N)=1\)，对每个素数 \(\ell\)，q 在单位群均匀与 r、s 各在单位群均匀时，q 和 rs 有相同均匀像。因此准确有
\[
\Pr(N-cq\not\equiv0\pmod\ell)
=\Pr(N-crs\not\equiv0\pmod\ell)
=\begin{cases}
1,&\ell\mid cN,\\
1-1/(\ell-1),&\ell\nmid cN.
\end{cases}
\tag{32.R16}
\]
\(\ell=2\) 因 N 偶属于第一种。这只是局部根数恒等式，不是实际素数筛选独立性。

## 5. 剩余缺口成为准确的反射素数存活率

对 \(A_c^\kappa>0\)，有 \(a_c>0\)。充分大时两种裸候选数均正，故可定义
\[
\theta_{1,c}=a_c/M_{1,c}>0,\qquad
\theta_{2,c}=b_c/M_{2,c}\ge0.
\tag{32.R17}
\]
它们是两个实际有限候选集合中 \(N-cn\) 为素数的比例。由 (32.R6)、(32.R12)，一致有
\[
\boxed{R_c:=\widetilde B_c/\widetilde A_c
=(1+o(1))\,\ell\,\theta_{2,c}/\theta_{1,c}.}
\tag{32.R18}
\]
以 \(\varepsilon_N\to0\) 表示统一误差，则
\[
\left\{\frac{\theta_{2,c}}{\theta_{1,c}}<
\frac{\eta_N}{(1+\varepsilon_N)\ell}\right\}
\subseteq\mathcal B_N\subseteq
\left\{\frac{\theta_{2,c}}{\theta_{1,c}}<
\frac{\eta_N}{(1-\varepsilon_N)\ell}\right\}.
\tag{32.R19}
\]
这里只写夹逼，不假设阈值附近没有质量。NEXT31 要求在原标签质量下，反射素数存活率下降约 \(\ell^{A_0+1}\) 倍的 core 质量趋零。普通 PNT 供应 (32.R11)，没有供应这个例外质量。

## 6. 不暗设 G 正下界：原标签归一化

原充分大范围内，每个有效选择 q 都大于 y。令
\[
a(m)=w_N(N-m)\kappa_N(m),\quad
k(m)=\Omega(B_y(m)),\quad J(m)=(k(m)+1)(k(m)+2)/2.
\]
对任意原标签 \(m=cq\)，有 \(k_c=k(m)-1\)，故 \(J_c=J(m)\)。准确换序给
\[
\boxed{G_N/Z_N=E_{P_N}[a(m)/J(m)].}
\tag{32.R20}
\]
令 \(a_{\rm bad}(m)\) 为原 \(\kappa\) 求和中只保留坏 core 标签、再乘原 w 的幅度，则 \(0\le a_{\rm bad}\le a\le1\)，且
\[
\boxed{G_N^{\rm bad}/Z_N=E_{P_N}[a_{\rm bad}(m)/J(m)].}
\tag{32.R21}
\]
一个 m 的多个标签重数全部保留。

**定理 32.R3。** 冻结 R29 的 \(k/\ell\to1\) 及低层 Chernoff 界推出，统一于任意 \(0\le h_N(m)\le1\)，
\[
\boxed{
E_{P_N}\!\left[\frac{\ell^2}{(k+1)(k+2)}h_N\right]
=E_{P_N}h_N+o(1).}
\tag{32.R22}
\]
从而
\[
\frac{\ell^2G_N}{2Z_N}=Ea+o(1),\qquad
\frac{\ell^2G_N^{\rm bad}}{2Z_N}=Ea_{\rm bad}+o(1).
\tag{32.R23}
\]

证明：系数 \(q_N=\ell^2/((k+1)(k+2))\) 依概率趋于1。在 \(k<\ell/2\) 上，\(q_N\le\ell^2/2\)，而概率为 \(O(u^{-I(1/2)})\)，故该部分的一阶质量为 o(1)。在 \(k\ge\ell/2\) 上，\(q_N\le4\)，有界性给 \(E|q_N-1|=o(1)\)。与任意 \(0\le h_N\le1\) 相乘不增加误差。证毕。

这不证明 \(Ea\) 或 G 有正极限，反而给出两个合法分支：

- 若 \(G_N=o(Z_N/\ell^2)\)，则 \(Ea=o(1)\) 和 \(E|a\sigma|^2=o(1)\)。冻结 R28–R29 的有界回归连续性已经足以支付原能量 \(o(\lambda_N)\)。
- 一般情况下，足够合法删除坏标签的较弱正目标为
  \[
  \boxed{G_N^{\rm bad}=o(Z_N/\ell^2).}
  \tag{32.ABS}
  \]
  它等价于 \(Ea_{\rm bad}=o(1)\)。坏标签观测可删，余下符号能量仍须处理。

NEXT31 蕴含 (32.ABS)，因为 \(G_N=O(Z_N/\ell^2)\)。反向只在 \(Ea\ge\epsilon>0\) 的子序列上成立。不能把绝对小误差写成对任意微小原权都统一的相对误差。本轮没有证明 NEXT31 或 (32.ABS)。

## 7. 跨域尝试与准确停止处

### 7.1 正则化相对熵：不要求完整相对方差集中

当 \(G_N>0\)，置
\[
\pi_c=A_c^\kappa/(J_cG_N),\quad r_c=R_c/\ell,\quad
\bar r=\sum_c\pi_cr_c,\quad\tau_N=\eta_N/\ell=\ell^{-(A_0+1)}.
\]
定义分析用的概率倾斜
\[
\widehat\pi_c=\frac{\pi_c(r_c+\tau_N)}{\bar r+\tau_N},\quad
\mathcal K_N=D(\pi\Vert\widehat\pi)
=\log(\bar r+\tau_N)-\sum_c\pi_c\log(r_c+\tau_N).
\tag{32.R24}
\]
正则化不伪造真实邻居或转移。若 \(\bar r+\tau_N>2\tau_N\)，则
\[
\boxed{\pi(\mathcal B_N)\le
\frac{\mathcal K_N+\log2}
{\log((\bar r+\tau_N)/(2\tau_N))}.}
\tag{32.R25}
\]
证明：坏点上 \(r_c<\tau_N\)，因此
\(\widehat\pi(\mathcal B_N)\le2\tau_N/(\bar r+\tau_N)\)。
log-sum 将 KL 合并成事件及补集的二点 KL；二元熵不超过 \(\log2\)，其余交叉熵项非负，得到上式。

所以任意固定 \(b<A_0+1\) 下，以下原源输入足以证明 NEXT31：
\[
\boxed{\bar r\ge\ell^{-b},\qquad\mathcal K_N=o(\log\ell).}
\tag{32.ENT}
\]
这不是 G 的正下界。原 \(w,\chi\) 完整留在 \(\pi\)。它也不要求相对方差趋零：r 以各半概率取1、3时，相对方差保持常数而 \(\mathcal K_N=O(1)\)。反之 r 取0、2时，一半坏质量导致 \(\mathcal K_N\sim\frac12\log(1/\tau_N)\)，不能通过该门。

本轮未证明 (32.ENT)。不能把裸候选中的比值接近1偷换成经过反射素数筛选后的 \(r_c\)。

### 7.2 Palm、size bias 与插入容忍度

因子扩展 (32.R8) 是有限 Campbell 型计数，不表示插入后原概率绝对连续或密度比有界。Holroyd–Soo Theorems 1.1–1.5 先假设或刻画插入/删除容忍度；Palm 等价式还要求平移不变、有限强度等结构。Example 2.3 明确区分删除与插入容忍度。[S4]

原固定乘积窗和反射素数支持没有这些前提。任意加一枚粗因子通常离开乘积窗；一换二操作仍须通过真实邻居存在性。不能把 Poisson 的 Palm 恒等式搬成 \(B_c/A_c>0\)。冻结的小因子全过程 TV 只控制规定的小因子观察；固定 c 后 q 与 rs 均不改变完整 X，没有提供两种反射素数存活率比较。一般 Palm 定理不直接准入原算术供应。

### 7.3 Chen switching、BV 与二阶矩

Matomäki–Zuniga Alterman 正式论文分别要求原序列、switched 序列的分布水平及主项比较；Theorem 3.2 检出 \(p+P_{\le3}\) 型对，\(P_k\) 定义为至多 k 枚素因子。其粗数 Lemmas 2.2–2.3 假设固定 \(z\in[x^\epsilon,x^{1-\epsilon}]\)，不能直接取本题趋零的 \(1/u\)；故本稿 §4 独立证明所需统一裸计数。[S3]

对实际 core c，序列 \(n\in[\alpha N/c,\beta N/c]\)、\(N-cn\in\mathbb P\) 的 d 整除条件准确是
\[
p\in[\alpha N,\beta N],\qquad p\equiv N\pmod{cd}.
\tag{32.R26}
\]
普通 BV 的范围至多 \(cd\le N^{1/2}/L^B\)。若 \(c=N^\gamma\)，忽略对数，在 n 尺度上的对应水平仅为
\((1/2-\gamma)/(1-\gamma)\)。原 c 可达 \(N^{2/3}\)，不能统一获得正水平。即使 c 较小，总平均余项也不能免费变成逐 c 的相对余项；原 \(w,\chi\) 和坏 core 选择必须保留。

另一个独立门是计数口径：\(A+B\ge L_c\) 不给 B 下界。还需独立 \(A\le U_c<L_c\) 才能扣出正 B。本轮没有找到含原全部条件、对原 c 范围一致且有该严格余量的输入。不能把“至多两枚”直接改成所需“恰两枚粗素数”的相对供应。

加权二阶矩也逆向展开为
\[
E_\pi R_c^j=\frac1{G_N}\sum_c
\frac{A_c^\kappa\,\widetilde B_c^j}{J_c\,\widetilde A_c^j}.
\tag{32.R27}
\]
j=1 的一般项同时要求 \(q,N-cq,r,s,N-crs\) 五个真素数条件；j=2 的一般非对角项有八个素数槽，重合按原标签聚合，并保留实际分母和原标签权。Henriot 正上界没有给这种矩的匹配下界。仅有有界二阶矩也不够：r=0、2各半时均值1、二阶矩2，一半坏质量不消失。相对方差 \(o(1)\) 足够但未证；(32.ENT) 是较弱、仍需原算术证明的备选入口。

## 8. 有限实际诊断及其边界

证书枚举同 N 的中央反射素数、平方自由和互素支集。以下 y=3 是诊断粗度，**不是原公式 \(y_N\)**；质量取均匀诊断权，标签取全部 \(1<c\le\lfloor N^{2/3}\rfloor\)。不能冒充未知原 \(w,\chi\)。

| N | 原整数支集点数 | 有效 core 数 | \(B_c=0\) 的 core 数 | 诊断 \(G^{B=0}/G\) |
|---:|---:|---:|---:|---:|
| 10000 | 378 | 127 | 107 | 约0.35119 |
| 100000 | 2980 | 643 | 448 | 约0.21091 |
| 1000000 | 24525 | 3207 | 1390 | 约0.09558 |

这些数据既不证明极限，也不反驳原渐近候选，但显示不能在有限真实图上默认所有有效 core 有邻居。

具体例为
\[
N=10^6,\quad y_{\rm diag}=3,\quad c=8999,\quad q=73,\quad
cq=656927,\quad N-cq=343073\in\mathbb P.
\]
core 的余因子整数窗为 [33,78]。保留平方自由和与 cN 互素后，唯一粗真半素数候选为 \(7\cdot11=77\)，但
\[
N-8999\cdot77=307077=3\cdot102359.
\]
故真实 B 为零、真实 A 正。支集事实对任意正端点权成立；没有断言原 \(\chi\) 在该标签非零，也不称其位于原 y 公式的充分大范围。

证书另核因子扩展与三层阶乘重数、超过 D 的必要子 core、逐标签 J 与 G 换序、局部根数，以及用严格有理对数区间检查的熵门。渐近裸供应由 §4 证明承担，反射素数供应没有被枚举支付。

## 9. 来源审查与停止/重启条件

本轮实际读取研究检索技能及重点源表，遵照任务只使用 system1 搜索。OpenAI/math、RH/GRH 全局刷新由父代理承担。

| 来源 | 实际核读 | 准入范围 |
|---|---|---|
| S1 Tao，254A Notes 1，2014-11-23 | 第二 Mertens 定理与相关证明/修正讨论 | 普通 prime reciprocal 和；随动 y 误差在本稿重算 |
| S2 Tao，254A Notes 2，2014-12-09 | 普通 PNT 的计数形式与经典误差 | 参数至少 \(N^{1/6}\) 的普通素数区间，不含增长模数 |
| S3 Matomäki–Zuniga Alterman，Weighted sieves with switching，正式2025、arXiv:2405.19063v3 | §2 粗数范围、level 定义；§3 Assumption 3.1、Theorem 3.2 | 机制核查；原 c、原权及恰二因子目标不直接准入 |
| S4 Holroyd–Soo，Insertion and deletion tolerance of point processes，EJP18 (2013), paper74 | Theorems1.1–1.5、Example2.3及边界 | 绝对连续性/Palm前提，不供应原算术插入容忍度 |

已作 switching、insertion/deletion 的 correction/erratum 检索；未检得改变所用机制的单独勘误，不把未检得视为不存在。Tao Notes 1 有读者修正 Mertens 积分表达的记录；当前摘录仍可见将 \(1/\log y-1/\log x\) 写成 \(O(1/\log x)\) 的过强中间记号。本稿只用正确的 \(O(1/\log y)\) 定理余量，并直接证明 (32.R14)。

最高优先的下一项实际输入可准确取为
\[
\boxed{\frac{\ell^2}{Z_N}
\sum_{c:\widetilde B_c<\ell^{-A_0}\widetilde A_c}
\frac{A_c^\kappa}{J_c}\longrightarrow0.}
\tag{32.NEXT}
\]
它比对任意微小 G 都要求相对 NEXT31 更贴近原能量付款；同 N、完整 X、原权和原素数支持全部保留。可以尝试原 survival-rate 的 (32.ENT) 或真实加权 switching，均尚未完成。

| 节点 | 状态 | 继续所需证据 |
|---|---|---|
| R32-SHADOW | 原正质量恒等式已证 | 子 core 不截 D，另证真实质量比较 |
| R32-BARE | 原 c 范围统一裸供应已证 | 加回反射素数后的新估计 |
| R32-NORMALIZATION | G 和坏标签绝对归一化已证 | 不反推未知幅度正下界 |
| R32-ENTROPY | 正则化熵充分接口已证 | 原 \(\pi,R_c\) 的均值及 \(o(\log\ell)\) 熵输入 |
| NEXT31 / 32.NEXT | OPEN | 原坏 core 实际加权质量 |
| 原符号能量、全部割/Hall | OPEN | 一步正供应即使成立也不自动支付 |
| 强哥德巴赫 | OPEN | 全部原源及每个偶数的证明链仍未闭合 |

### 原始链接

[S1] https://terrytao.wordpress.com/2014/11/23/254a-notes-1-elementary-multiplicative-number-theory/

[S2] https://terrytao.wordpress.com/2014/12/09/254a-notes-2-complex-analytic-multiplicative-number-theory/

[S3] https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/weighted-sieves-with-switching/986429394BA969687D48224E177E2F1C

[S4] https://www.maths.tcd.ie/EMIS/journals/EJP-ECP/article/download/2621/2621-14469-1-PB.pdf

