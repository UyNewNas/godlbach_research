# Round 33 · Ratios：原反链支集、相邻层装载与负相关机制的准确边界

日期：2026-12-08，Asia/Shanghai。Round 32 全部冻结。本稿只写新目录，不改远程、Lean 或仪表盘。

**状态：NEXT32-ABS 未证明，原符号纤维能量与强哥德巴赫仍未证明。** 本轮没有重证裸 PNT、向上因子恒等式或旧熵门。新增结果是：

1. 原中央支集在固定完整小因子历史上构成反链。若真实粗因子律具有单坐标条件单调耦合，则该纤维的粗因子个数必须恒定。因此随机覆盖性质、以及蕴含它的强 Rayleigh 性质，会使每个有效原 core 的一素数与二素数供应不能同时为正。
2. 保留原对数标签，证明从好 core 到真实相邻粗因子层的有限装载不等式。结合已付归一化，得到任何拟议同支集覆盖模型必须支付的量化误差：在原标签质量不消失的支路，ABS 成立要求误差至少为 η/ell 量级。
3. 在 N=10^6 的原 δ、原 y 和完整小因子历史下，给出真实有限纤维的严格正协方差及到任何同支集单调耦合律的 TV 距离下界。有限实例不否定充分大 N 的较弱近似条件。

## 1. 冻结目标及本轮新增记号

沿用 R32 的全部原定义：
\[
\alpha=8/27,\quad\beta=19/27,\quad
L=\log N,\quad t=16\log L,\quad\delta=t/L,
\quad v=4\log t,\quad y=e^{v/\delta},
\]
\[
u=L/\log y,\quad \ell=\log u,\quad
\eta=\ell^{-A_0},\qquad A_0>0\ \text{固定}.
\]

原正测度仍是
\[
P_N(m)=\frac{\omega_m}{Z_N},\qquad
\omega_m=\log(N-m)f_\delta(m),\quad
f_\delta(m)=\prod_{q\mid m}(1-q^{-\delta}),
\]
支集为
\[
\Omega_N=\{m:N-m\in[\alpha N,\beta N]\cap\mathbb P,\
\mu^2(m)=1,\ (m,N)=1\}.
\]
因为 α+β=1，m 本身也处于同一中央窗。完整小因子向量 X 记录全部 q≤y 的因子位。记
\[
\mathcal R(m)=\{q>y:q\mid m\},\qquad K(m)=|\mathcal R(m)|.
\]
平方自由性使这里无需区别按重数计数。

原 core 质量 \(\widetilde A_c,\widetilde B_c,A_c^\kappa,J_c\) 均保持 R32 (32.R2)–(32.R4)，其中
\[
A_c^\kappa=
\sum_{\substack{q>y,\ q\ {\rm prime}\\cq\in\Omega_N}}
\omega_{cq}w_N(N-cq)
\frac{\log q}{\log(cq)}
\chi_N(N-cq,c,q)1_{\{1<c\le D\}},
\quad D\le N^{2/3}.
\]
w、χ、κ 没有改成新的测试函数。邻居仍取原全部正源顶点；不额外假定 χ 在邻居上非零。

坏 core 集及目标为
\[
\mathcal B_N=\{c:\widetilde B_c<\eta\widetilde A_c\},\qquad
G_{\rm bad}=\sum_{c\in\mathcal B_N}\frac{A_c^\kappa}{J_c},
\qquad
\boxed{G_{\rm bad}=o(Z_N/\ell^2).}
\tag{33.ABS}
\]

写 \(a=w\kappa\)、\(a_{\rm bad}\) 为只保留坏 core 标签的原幅度。只引用冻结的 R32 归一化：
\[
\frac{\ell^2G_{\rm bad}}{2Z_N}=E a_{\rm bad}+o(1),\qquad
\frac{\ell^2G}{2Z_N}=Ea+o(1).
\tag{33.R1}
\]
误差对有界标签删项一致；没有要求 Ea 或 G/Z 有正下界。G=0 时原幅度为零，ABS 自动成立。

## 2. 原支集上的结构定理：负回归会固定粗因子个数

### 2.1 中央乘积窗是反链

固定一个 \(P_N(X=x)>0\) 的完整 X 纤维。小因子乘积 \(A_y(m)\) 已固定。若两个不同端点的粗因子集合严格包含，
\(\mathcal R(m_0)\subsetneq\mathcal R(m_1)\)，则
\[
m_1/m_0=\prod_{q\in\mathcal R(m_1)\setminus\mathcal R(m_0)}q>y.
\]
原充分大范围有 \(y>\beta/\alpha=19/8\)，但中央窗要求 \(m_1/m_0\le19/8\)，矛盾。因此该真实粗因子支集是布尔格中的反链。

这是原整数支集的确定性事实；反射素数、平方自由和互素条件没有放宽。全部粗素因子坐标虽然很多，但都不超过 βN，故每个 N 的坐标集仍有限。

### 2.2 单坐标条件单调耦合的定义

对有限布尔向量 Y，定义如下性质 MCC：对每个非退化坐标 i，存在其余坐标两种条件律
\[
Y^{(0)}\sim\mathcal L(Y_{-i}\mid Y_i=0),\qquad
Y^{(1)}\sim\mathcal L(Y_{-i}\mid Y_i=1)
\]
的耦合，使
\[
Y^{(0)}\ge Y^{(1)}\quad\text{逐坐标几乎处处}.
\tag{33.R2}
\]
这只是明确的单调条件耦合，不要求两向量至多差一位。

文献中的 stochastic covering property（SCP）还限制上述差至多为一位，所以 SCP 蕴含 MCC。强 Rayleigh 蕴含 SCP 是 Pemantle–Peres 的 Proposition 2.2。[S1] 若以条件随机支配表述负回归，有限空间的单调耦合等价给同一个 MCC 条件。这里不把这些性质假定为原算术源已有性质。

### 定理33.1：反链上的 MCC 强制单一秩

设概率律 π 支持在有限布尔反链 \(\mathcal F\) 上。若 π 满足 MCC，则
\[
K=\sum_iY_i\quad\text{在 π 下几乎处处为常数}.
\tag{33.R3}
\]

**证明。** 在坐标 i 的一个单调条件耦合中，将 i 位恢复，得到原支集中的两个端点
\[
S_0=Y^{(0)},\qquad S_1=Y^{(1)}\cup\{i\}.
\]
如果 \(Y^{(0)}=Y^{(1)}\)，则 \(S_0\subsetneq S_1\)，违反反链。所以
\[
|Y^{(0)}|-|Y^{(1)}|\ge1,\qquad |S_0|\ge|S_1|.
\]
于是对每个非退化坐标
\[
E[K\mid Y_i=1]\le E[K\mid Y_i=0],\qquad
\operatorname{Cov}(K,Y_i)\le0.
\]
退化坐标协方差为零。另一方面，有限坐标的准确恒等式是
\[
\operatorname{Var}(K)=
\operatorname{Cov}\!\left(K,\sum_iY_i\right)
=\sum_i\operatorname{Cov}(K,Y_i)\le0.
\]
故方差为零。证毕。

若只使用 SCP，覆盖耦合中余坐标差恰好为一位，两个端点的 K 直接相等；上述证明说明甚至不需要这个更强限制。

### 推论33.2：精确覆盖模型会使所有有效 core 失去二素数邻居

若每个原正质量 X 纤维的真实粗因子律满足 MCC，则
\[
\boxed{A_c^\kappa>0\ \Longrightarrow\ \widetilde B_c=0,\qquad
G_{\rm bad}=G.}
\tag{33.R4}
\]

**证明。** \(A_c^\kappa>0\) 蕴含 \(\widetilde A_c>0\)。设 c 的粗因子数为 \(k_c\)。一个一素数端点 cq 的粗因子数为 \(k_c+1\)，故定理33.1确定该 X 纤维的固定秩恰为这个数。任意候选 crs 的小因子历史仍是同一个 X，粗因子数却为 \(k_c+2\)。它不能在该正源纤维中出现，故 \(\widetilde B_c=0\)。η>0 给全部有效标签为坏。证毕。

由 (33.R1)，精确 MCC 下 ABS 只能沿 \(Ea=o(1)\) 的原小幅度支路成立。没有假定这个小幅度支路为假，也没有假设原 χ 对任何指定标签必为正。

**准入结论。** 用强 Rayleigh、SCP 或完整条件负回归来制造本目标所需的非平凡跨秩供应，方向不合适。这个结论超出旧的有限 Rayleigh 反例：即使这些性质恰好成立，它们也会在原反链支集上消灭所需供应。它不否定某些小坐标投影具有近似独立性，也不否定允许离开该支集的辅助概率模型。

## 3. 保留原对数标签的相邻层装载界

本节不假定 MCC 或任何概率独立性。

设
\[
L_\alpha=\log(\alpha N),\quad L_\beta=\log(\beta N),\quad
\rho_c=1-\frac{\log c}{L_\beta},\quad
\varepsilon_N=\frac{\log(\beta/\alpha)}{L_\beta}.
\]
只对有效正标签 core 使用 ρc；它为正。由 \(0\le w,\chi\le1\) 及
\(\log q/\log(cq)=1-\log c/\log(cq)\) 的单调性，
\[
A_c^\kappa\le\rho_c\widetilde A_c.
\tag{33.R5}
\]
这是对原标签的上界，不是把原 w、χ 删去后重定义目标。

若另一个真实端点 \(m=crs\) 使用同一 core，则
\[
0\le \rho_c-\frac{\log(rs)}{\log m}
=\log c\left(\frac1{\log m}-\frac1{L_\beta}\right)
\le\varepsilon_N.
\tag{33.R6}
\]

对一个真实端点 m、K=k≥2，令
\[
\mathcal W_N(m)=
\sum_{\substack{r<s,\ r,s\in\mathcal R(m)\\1<c=m/(rs)\le D}}
\frac{\rho_c}{J_c}.
\]
现在 \(k_c=k-2\)，所以 \(J_c=k(k+1)/2\)，并且
\[
\sum_{r<s}\frac{\log(rs)}{\log m}
=(k-1)\frac{\log B_y(m)}{\log m}\le k-1.
\]
因此得到有限、逐端点的原标签装载上界
\[
\boxed{
\mathcal W_N(m)\le
H_k+\varepsilon_N\frac{k-1}{k+1},
\qquad
H_k=\frac{2(k-1)}{k(k+1)}\le\frac2k.
}
\tag{33.R7}
\]
K<2 时左边及 H 置零。限制 c≤D 或其它原标签子集只减少左侧。这里没有把子 core 的 χ 换成父 core 的 χ；所有标签比较都发生在 (33.R5)。

### 定理33.3：任意完整 X 秩图的单向供应上界

令 h=h_N(X) 为任意整数值函数。它可以依赖 N，但只能读完整 X。令 \(G_h^+\) 为满足
\[
\widetilde B_c\ge\eta\widetilde A_c,\qquad
k_c+1=h(X(c))
\]
的有效原 core 的 \(A_c^\kappa/J_c\) 总和。则准确有
\[
\boxed{
\frac{G_h^+}{Z_N}\le
\frac1\eta E_{P_N}\!\left[
\left(H_K+\varepsilon_N\frac{(K-1)_+}{K+1}\right)
1_{\{K=h(X)+1\}}\right].
}
\tag{33.R8}
\]

**证明。** 每个所计好 core 上
\[
A_c^\kappa/J_c\le \rho_c\widetilde B_c/(\eta J_c).
\]
对其真实二素数端点求和后，每个 m 被合法的无序对 r<s 装载。完整 X 相同，而秩从父的一素数端点 \(h(X)\) 增加到 \(h(X)+1\)。应用 (33.R7) 即得。没有要求 A、B 或 G 有任何正下界；空和为零。证毕。

这个界不是 ABS 的等价改名。它是原对数标签和二素数重数共同给出的正上界，说明某一秩上的好标签必须由真实的下一秩承担质量；仅有别的秩或一般正边际不够。

## 4. ABS 对近似覆盖模型提出的必要精度

继续只消费冻结 R29 的粗秩低尾及 R32 的统一 L¹ 归一化。令
\[
d_h=P_N\{K\ne h(X)\},\qquad
b_h=P_N\{K=h(X)+1\}.
\]
对所有 h 一致，
\[
\boxed{
Ea\le Ea_{\rm bad}+d_h+\frac{2\ell}{\eta}b_h+o(1).
}
\tag{33.R9}
\]
特别有
\[
Ea\le Ea_{\rm bad}
+\left(1+\frac{2\ell}{\eta}\right)d_h+o(1).
\tag{33.R10}
\]

**证明。** 将原幅度分成坏标签、位于 \(K\ne h(X)\) 的标签，以及 \(K=h(X)\) 上的好标签。第二项至多 d_h。第三项由 R32 统一归一化等于
\(\ell^2G_h^+/(2Z_N)+o(1)\)，其中误差仍是加性 o(1)，没有再乘 η⁻¹。

在 (33.R8) 中，\(K\ge\ell/2\) 时 \(H_K\le4/\ell\)，给主项 \(2\ell b_h/\eta\)。低层概率满足
\[
P_N(K<\ell/2)\ll u^{-I(1/2)},\quad
I(a)=1-a+a\log a>0,
\]
而 H≤1，故低层费用至多
\(\ell^{A_0+2}u^{-I(1/2)}=o(1)\)。
最后
\[
\ell^2\varepsilon_N/\eta
=O(\ell^{A_0+2}/L)=o(1).
\]
证明完成。整个估计对 h 一致；没有把常数依赖于未知回归 F。

### 4.1 正确的条件结论与零幅度分支

上面的证明还先给出更精细的基线层估计
\[
E[a\,1_{\{K=h(X)\}}]\le Ea_{\rm bad}
+\frac{2\ell}{\eta}b_h+o(1).
\tag{33.R9a}
\]
下述必要结论从此式推出，不是从 (33.R9) 中直接丢去 d_h。

若 ABS 成立，且某个 h 序列满足
\[
\liminf E[a\,1_{\{K=h(X)\}}]\ge a_0>0,
\]
则
\[
\boxed{\liminf\frac{\ell}{\eta}\,
P_N\{K=h(X)+1\}\ge a_0/2.}
\tag{33.R11}
\]
这是条件性必要结论；本稿没有供应其假设中的正下界，也没有把这个秩层必要条件当成充分条件。

若在每个正 X 纤维内，拟以支持在同一个真实纤维上的 MCC 律 νx 近似 πx，令
\[
e_N=\sum_xP_N(X=x)\,d_{\rm TV}(\pi_x,\nu_x).
\]
定理33.1使 νx 支持在某个固定秩 h(x)，所以 d_h≤e_N，(33.R10) 给
\[
\boxed{Ea\le Ea_{\rm bad}
+\left(1+\frac{2\ell}{\eta}\right)e_N+o(1).}
\tag{33.R12}
\]
因此 \(e_N=o(\eta/\ell)\) 与 ABS 同时成立会强制 \(Ea=o(1)\)。在明确另有 \(\liminf Ea>0\) 的支路，任何这样的同支集覆盖近似都必须留出至少 η/ell 量级的误差。

这不否定只有定性 o(1) 误差的较弱近似，不否定只比较小因子边际的 R23–R26 产品模型，也不把本结论扩展到会给实际支集之外分配质量的参考律。原 \(w,\chi\) 全程固定；没有声称任意有界 w 的原符号结论。

## 5. 真正原参数下的有限纤维证据

取 N=10^6，并使用本稿原公式计算 t、δ、v、y。配套脚本用有理对数包络严格证明
\[
136<y<137,\qquad\delta>1.
\tag{33.R13}
\]
因此完整 X 中的小素数恰为所有不超过131的素数。选择小因子乘积恰为3的完整纤维，不是仅条件于 \(3\mid m\)：其余全部 q≤y 坐标均固定为0。

枚举该纤维内原中央反射真素数、平方自由及互素支集，得到4131个端点：
\[
\#\{K=1\}=3058,\qquad \#\{K=2\}=1073.
\]
其中同一有效 core c=3 有
\[
296337=3\cdot98779,\quad N-296337=703663\in\mathbb P,
\]
\[
296301=3\cdot283\cdot349,\quad N-296301=703699\in\mathbb P.
\tag{33.R14}
\]
全部新增素数都大于原 y。只要标签上限 D≥3，c=3 在允许几何范围内；没有断言原 χ 或 w 在这些标签上为正。

对坐标 \(Y_{283},Y_{349}\)，完整纤维四格计数为

| 因子位 | 11 | 10 | 01 | 00 |
|---|---:|---:|---:|---:|
| 原支持点数 | 1 | 23 | 18 | 4089 |

这还不足以直接代入原非均匀权，因此继续作严格的权界。每个端点有共同因子 fδ(3)，除去它后的权
\(\varphi_m=\log(N-m)\prod_{q\in\mathcal R(m)}(1-q^{-\delta})\) 满足
\[
A_*:=12(136/137)^2\le\varphi_m\le14=:B_*.
\tag{33.R15}
\]
这里 K 只有1或2，原 δ>1、每个粗素数至少137；中央素数的对数严格介于12和14。于是四格真实质量满足
\[
M_{11}M_{00}-M_{10}M_{01}
\ge f_\delta(3)^2\left(4089A_*^2-414B_*^2\right)>0.
\tag{33.R16}
\]
所以原非均匀正律的这两个坐标严格正相关，不是把原权换成均匀权后的现象。

同样，两种秩各自的概率都至少为相应点数乘 \(A_*/(4131B_*)\)。任何支持在这个真实纤维上的 MCC 律必须只取一种秩，故
\[
\boxed{
d_{\rm TV}(\pi_x,\nu_x)\ge
\frac{1073A_*}{4131B_*}>\frac15.
}
\tag{33.R17}
\]
δ、y 和正权均是原公式，未另选诊断参数。该有限 N 不是充分大渐近范围的替代品；(33.R17) 不声称在所有大 N 上有统一1/5下界，也不否定更弱的近似条件。

## 6. 跨域文献和最新直接文献的准入结果

### [S1] 随机覆盖与强 Rayleigh

Pemantle–Peres，arXiv:1108.0687v3（2013-07-28），后发表于 *Combinatorics, Probability and Computing* 23 (2014), 140–160，DOI 10.1017/S0963548313000345。

实际核读 Definition 2.1、Proposition 2.2、相邻的随机支配和覆盖定义。只消费“强 Rayleigh 蕴含 SCP”和准确的耦合方向；没有把该假设施加到原源后再调用浓缩结论。定理33.1–推论33.2说明这种移植在非平凡 core 供应上反而触顶。

### [S2] 新的负相关浓缩与功能不等式

Adamczak–Polaczyk，*Concentration inequalities for some negatively dependent binary random variables*，ALEA 20 (2023), 1283–1314，DOI 10.30757/ALEA.v20-48。

实际核读 Definition 2.1、Theorem 2.3、§4 的 flip-swap 稳定性及 modified log-Sobolev 条件。它们先要求 SCP 或有明确正 log-Sobolev 常数的实际生成元。提高浓缩常数或改用熵张量化不能供应缺失的跨秩原支持。保秩更新在混合秩纤维上不可约性已经失败；这是与冻结 R30 一致的后果，不另认领为新的链定理。

### [S3] 最新 Chen 型改进的实际表述

Wang–Zhu–Song，*The (1+1.745928) Bound in Goldbach's Problem via a Quadratic Refinement of Chen's Weight*，arXiv:2612.04863v1，2026-12-03 提交，稿日期2026-12-02。

实际读 Theorem 1.1、§2 定义和计数归约。它声称的 Db 下界仍允许 \(N=p+rq\) 中 r=1，且范围是 p<N；不能读成 proper-S2 下界，也没有原中央窗、增长 c、完整 X 或原 χ 量词。本轮只核对陈述和准入，没有审定整篇证明或其 Lean 声明，更没有把该数值写入旧预算。

检索同时执行 exact-title/identifier 加 correction、erratum、flaw，以及 SCP/conditioning/counterexample 的反向查询。没有找到可归属于所用定理的权威勘误；作者总论文页出现的其它 erratum 不被误归给 [S1]，第三方机器评论不作为数学证据。检索未发现记录不证明不存在修订。

原文：

- https://arxiv.org/pdf/1108.0687
- https://alea.impa.br/articles/v20/20-48.pdf
- https://arxiv.org/pdf/2612.04863

## 7. 本轮停止与准确重启条件

| 机制 | 本轮结果 | 重启需要什么 |
|---|---|---|
| 同一原支集上的强 Rayleigh / SCP / 条件单调耦合 | 对非平凡供应不准入：强制纤维单秩并给 Gbad=G | 必须允许真实、非单调、跨秩的算术变化；不能只改善覆盖浓缩常数 |
| 同支集覆盖近似 | 原对数标签给 (33.R12)，误差尺度 η/ell 已明确 | 若要用于 ABS，必须单独支付该尺度以上的非覆盖部分，而非把它称为 o(1) 后丢掉 |
| 粗秩相邻层供应 | 得到原源必要上界 (33.R8)–(33.R11) | 相邻秩总质量仍不是逐 core 供应；需控制真实反射素数的局部匹配 |
| 新 Chen 型数值 | 允许 r=1，且原量词不匹配 | 需给 proper-S2、增长 c、中央窗和原标签的独立转移 |
| NEXT32-ABS | OPEN | 真正证明原坏标签绝对质量趋零；本轮没有找到能自动供应它的新正输入 |

最高价值的结果是排除了一个会把目标方向弄反的跨域机制，并用原对数标签量化了其近似版本必须留下的误差。当前没有充分理由把相邻秩必要条件登记为更容易的充分条件，也没有用计算诊断代替逐 N 渐近证明。

配套证书只核原参数的严格区间、真实有限纤维、正权协方差界以及装载恒等式中的标签重数；一般反链定理和渐近 (33.R9) 由正文证明承担。

