# 强哥德巴赫研究，第33轮

**日期：2026-12-08，Asia/Shanghai。结论：NOT_PROVED。**

本轮继续了五条既有路线，并在常规估计卡住时实际尝试了概率解耦、随机覆盖、负相关浓缩、图谱、Markov 链分解和小乘积集方法。得到了一项新的真实谱交叉扇区估计、一项原不平衡模数的低导子剥离，以及三条保留原支集和原权的结构定理。**这些局部成果尚未连成无条件强哥德巴赫证明。**

“已证”只指明确对象和量词下的正文推导；“证书通过”只指精确有限计算和文件绑定通过。有限实验、外部形式化声明、条件性接口或新命名的未知量均不登记为完整证明。

## 一、本轮真正改变了什么

| 路线 | 新增结果 | 仍然缺少的输入 |
|---|---|---|
| 谱线 | 尾在好行、主在坏高行的原四硬窗配对达到 \(V_\nu^2X^{317/200+\epsilon}\)；加上既有好—好块，尾在好行的全部声明高行配对受 \(763/480\) 控制 | 尾在坏行的两个方向；历史全源与 canonical matching 对象的接合；上游正质量 |
| 导子 | 原不平衡模数上的 CRT 四项分解；三个低导子扇区最高 .815，非单位分子分支最高 .93，另加原重组费 \(\omega\) | 完整导子、实际 h 依赖方向、原短频带及全来源误差 |
| Ratios | 原完整小因子纤维是反链；单调条件耦合强制单秩；原对数标签给相邻秩装载和 \(\eta/\ell\) 级近似误差门 | 原坏标签绝对质量趋零；真实逐 core 供应；原有符号纤维能量 |
| P5/P7 | 在全体起点已满足首参数唯一性的范围内，八类返回图是至多二点或三点完全组；原权返回量等于点对量减去明确三点重数 | 原加权点对量的正下界，或单点组拒绝质量的上界 |
| 四元数入口 | 两种真实星步可以改变冻结核；原权边链的精确谱及素性删除割流等式 | 原联合量下界；删掉首端合数边后仍保留的全部割流 |

这些是不同研究路径。最终完成不要求五条都成功，而要求至少一条充分的原源证明链闭合，并覆盖全部误差、逐偶数正性及相容的有限剩余范围。当前没有一条达到这个终点。

## 二、谱线：确实支付了一个以前未支付的方向

### 2.1 对象和范围

本轮延续 R32 明确构造的 canonical matching 基本块。“匹配”指两列满足同一模 p 剩余行；原系数仍为 \(\Lambda(d_i)\mu(n_i)\)。定义 F 的完整预匹配源不预加近 \(\delta\) 删除；被估计的硬配对子源则明确限于 R30 的真素数标签、\(0<|\delta|\le\Delta\)，并保留原慢幅度、模数权、内容选择和四个硬窗。

关键尺度为

\[
T=X^{7/40},\quad M=X^{1/2},\quad B=X^{27/40},
\quad p\asymp X^{13/20},
\]

\[
\Delta=X^{3/20}(\log X)^6,\qquad
S=X^{3/20}(\log X)^{-5}.
\]

令 \(n=p-1\)，逐行质量为 \(M_r\)，总质量 \(W=\sum_rM_r\)。不删行重定义归一化：

\[
F_r=\frac W{n^2}+\left(1-\frac2n\right)M_r,\qquad
Z=\sum_rF_r^{-1},
\]

\[
Q=I-\frac{gg^*}{Z},\quad g_r=F_r^{-1/2},\qquad
q_r=\frac{F_r^{-1}}Z.
\]

模数系数写作
\(\varpi_p=\nu(p)/(X\sqrt p)\)，\(V_\nu=\sup_p|\varpi_p|\)。
主侧原正包络至多 \(KF_r\)，该明确对象中 K 为固定常数、可取不超过 4；未把它强加给尚未识别的历史对象。

R32 在固定时间选出的好行 G 满足 \(q_r\ll1/p\)，坏高行 E 满足
\(|E|\ll pX^{-\zeta}\)，取 \(\zeta=1/400\)。
这里 \(I_Y=\{r:F_r>X^{1/5}\}\)，好行最终属于 \(I_Y\)，且 \(E=I_Y\setminus G\)；全文的 F、Z、Q 始终从完整匹配对象定义。

箭头 \(I\leftarrow J\) 始终表示“尾在 I，主在 J”。已证母能量在尾侧；取复共轭不会给主侧凭空增加同一种母能量。

### 2.2 新的矩形块节省

真实投影的矩形块准确为

\[
P_GF^{-1/2}QP_EF^{1/2}=-q_G\mathbf1_E^T.
\]

于是正确的无穷范数到二范数满足

\[
\left\|P_GF^{-1/2}QP_EF^{1/2}\right\|_{\infty\to2}
=|E|\,\|q_G\|_2
\ll \sqrt p\,X^{-\zeta}.
\]

代入冻结的单侧母能量证明，四软窗给

\[
V_\nu^2\left(
X^{127/80-\zeta+\epsilon}
+X^{123/80-\zeta+\epsilon}\theta^{-5/2-\epsilon}
\right).
\]

行选择器仍在固定 Fourier/Mellin 模式之后作用于非负行平方和，没有塞入依赖模数的共同母序列系数。

硬窗薄差还有真实改善：G 与 E 不交，原投影内同行对角项准确为零。保留原跨行秩一薄边图后，剩余价格为

\[
V_\nu^2\left(
X^{8/5+\epsilon}\theta+X^{19/20+\epsilon}
\right).
\]

取 \(\theta=X^{-1/50}\)，得到

\[
\boxed{
|\mathcal G_{G\leftarrow E,\mathrm{hard}}^{T,M}|
\ll_\epsilon V_\nu^2X^{317/200+\epsilon}
}
\]

且 \(317/200=1.585<1.6\)。结合 R32 好—好块，

\[
\boxed{
|\mathcal G_{G\leftarrow I_Y,\mathrm{hard}}^{T,M}|
\ll_\epsilon V_\nu^2X^{763/480+\epsilon},
\quad 763/480\approx1.589583.
}
\]

这些估计保留原模数权，是本轮最直接的局部门槛推进。

### 2.3 坏输出继续尝试后的停止点

继续利用“F 小时，实际尾幅度也小”的 cap。若 \(|t_r|,|m_r|\le KF_r\)，则

\[
\frac1Z
\left|\sum_I\frac{\overline t_r}{F_r}\right|
\left|\sum_J\frac{m_r}{F_r}\right|
\le
K^{4/3}|J|\left(\sum_I|t_r|^2\right)^{1/3}Z^{-1/3}.
\]

证明令 \(f_r=|t_r|/(KF_r)\le1\)，使用 \(f\le f^{2/3}\) 和 Hölder，不要求低模均匀。代入原空项母能量，价格为

\[
V_\nu^2X^{69/40+\epsilon},\qquad 69/40=1.725>8/5.
\]

正文还构造了满足同一 F 公式、cap、总质量、坏行数及已知能量尺度的抽象轮廓，达到同一指数。它表明仅凭这些信息反复插值不能保证目标。**该轮廓并未实现为真实 \(\Lambda/\mu\) 原子，因而不是原算术对象的反例。**

另一项实际尝试是小乘积集。Cilleruelo–Garaev 的 Theorem 1 要求 \(|UU|<10|U|\)。另记标签上限为 \(K_*\)，取 \(\mathcal P\subset\{\ell\text{ 为素数}:\ell\le K_*\}\)、\(a\in(\mathbb Z/p\mathbb Z)^\times\)。在 \(2K_*^2<p\) 时准确满足

\[
U=\{a\ell^2\bmod p:\ell\in\mathcal P\},\quad |\mathcal P|=m,
\qquad |UU|=\frac{m(m+1)}2.
\]

两个平方积同余只能给两个正整数积相等，再由唯一分解确定无序素数对。该定理因而只允许每个非空标签块最多 18 个标签，不能免费用少数块覆盖真实大标签集。若假设成立，其价格本来有利；本轮明确检查并拒绝了这个不成立的假设。[S1]

原文还允许将倍增条件放宽到 \(|UU|<|U|p^{o(1)}\)。完整真素数标签窗的倍增却是固定正幂，例如 \(d\asymp T\) 时 \(m=p^{7/26+o(1)}\)，所以仍不准入；这没有遗漏论文实际允许的放宽。

**停止信号：** 不再只用现有 cap／母能量重复插值；不把真平方标签假装成小倍增集合。尚未支付的方向准确为 \(E\leftarrow G\) 和 \(E\leftarrow E\)。

**重开门：** 在原固定模式、完整 Fourier/Mellin 正主控积分中，控制

\[
\sum_p\frac{|\varpi_p|^2p}{Z_p}
\left\|\sum_{r\in E_p}\frac{C_{T,pr}}{F_{pr}}\right\|_{H^1}
\]

到 \(V_\nu^2X^{639/400+\epsilon}\) 即足够处理这项局部坏输出入口。它仍是未证明的算术输入，不称其容易，也不称它已闭合其它来源。
上游 \(\sum_{p,r}F^2\gg X^{27/10}/\log X\) 的费用、历史 F/Q 的同源、其它 \(\delta\) 与完整素数幂硬来源仍单列开放。

完整证明及边界见 **route1/spectral_round33.md**。

## 三、导子：CRT 分解能剥掉什么，不能替代什么

### 3.1 回到原不平衡素因子

原模数 \(c=pr\) 的尺度为

\[
p\asymp x^\pi,\quad .18<\pi\le.20;\qquad
r\asymp x^\rho,\quad .33<\rho\le.35.
\]

两列为不交真素数窗，长度 \(x^u,x^v\)，其中
\(.28<u\le.285\)、\(.29<v\le.295\)。
记 \(\Gamma=\pi+\rho\)、\(b_*=u+v\)。

在声明的固定浅因子分支中，原核为

\[
K_{pr,h}(s,t)=e_{pr}(-Nh\,\bar s\bar t).
\]

实际方向 \(\alpha_{pr,h,s}\)、\(\beta_{pr,h,t}\) 逐项模不超过 1，允许依赖模数和 h。有限 Fourier 权满足 \(|\lambda_{pr,h}|\ll1/|h|\)、\(|h|\le x^{C_0}\)。未付的分离与重组费仍记 \(x^\omega\)，没有设 \(\omega=0\)。

### 3.2 四项恒等式及低导子价格

当 \((Nh,pr)=1\) 时，CRT 给 \(K_{pr}=K_p\otimes K_r\)。令

\[
P_\ell=\frac{J}{\ell-1},\qquad H_\ell=K_\ell+P_\ell.
\]

完整加法正交给
\(K_\ell\mathbf1=-\mathbf1\)、
\(H_\ell H_\ell^*=\ell(I-P_\ell)\)。
所以

\[
\boxed{
K_{pr}=H_p\otimes H_r
-H_p\otimes P_r-P_p\otimes H_r+P_p\otimes P_r.
}
\]

三个含 P 的项是较低导子扇区。原整数窗模 p 的重复度至多长度除 p 加一，模 r 无重复。限制回原窗、乘回原方向范数、模数对数和调和 h 权后，三个价格不超过

\[
x^{.68+\omega+o(1)},\qquad
x^{.815+\omega+o(1)},\qquad
x^{.58+\omega+o(1)}.
\]

若 p 或 r 整除 h，用
\(\sum_{p\mid h}1/|h|\ll(\log x)/p\)；
若 p 或 r 整除 N，每个固定正幂窗口中只有有界个这样的素因子。非单位分支总价不超过 \(x^{.93+\omega+o(1)}\)。

在声明的局部来源内，若另付 \(\omega<.07\)，这些余项有严格幂节省；这个条件没有被倒过来当作已证明的重组费。留下的仍是同一 N、同一 −Nh 分子及同一实际方向上的 \(H_p\otimes H_r\) 核心。

### 3.3 概率解耦与短频带的实际尝试

概率解耦定理从独立样本及其独立副本出发，CRT 表示本身不供应这种独立性。[S2] 本轮证明原零延拓输入的 \(1-o(1)\) 平方范数仍落在双非主子空间。因此剥去低阶条件均值不会自动消去剩余核心。

接着给予 h 独立方向这个更有利的模型一次完整尝试。不交真素数窗的积表示唯一，积残基最大重数满足

\[
D_c\ll1+\frac{x^{u+v}}c.
\]

完整 h 周期有精确 Parseval；任意 H 个连续频率的平方和至多完整周期平均能量乘 \(H+c\)。这是大筛的适用特例，也可由周期拆分自证。[S3]

原关键频带 \(H_0=x^{b_*+\Gamma-1}\) 给出的总幅值指数却仍为

\[
\frac{1+b_*+\Gamma}{2}>1,
\qquad \text{上角为 }1.065.
\]

完整周期的平均改善不能让这个短带免费变长。实际方向若依赖 h，还须另付分离费用；正文给了人为 h 依赖方向反模型，说明任意 h 依赖权不能直接套这个 Parseval。

一个足够的下一输入是对原实际方向证明

\[
\sum_{p,r}\frac1H\sum_{h\asymp H}
|\alpha_{pr,h}^*K^{\rm prim}_{pr,h}\beta_{pr,h}|^2
\ll x^{2-\Gamma-2\omega-\eta_0},
\quad\eta_0>0,
\]

保留正文的单位条件及 \(H\asymp H_0\)。上角相对现有有利模型要求超过 \(.13+2\omega\) 的**平方能量**节省；幅值差额才是 \(.065+\omega\)。

**停止信号：** 边际均匀不能换成 CRT 联合独立；完整周期平均不能替换原短频带；上界指数 1.065 只说明这个界不够，不说明实际和必然大。全导子核心、旧十阶矩、其它浅因子、截断误差和全来源仍开放。

完整证明见 **conductor_round33.md**。

## 四、Ratios：一个会把供应方向弄反的跨领域机制

### 4.1 原支集保持

原正律为

\[
P_N(m)=\frac{\log(N-m)f_\delta(m)}{Z_N},
\qquad f_\delta(m)=\prod_{q\mid m}(1-q^{-\delta}),
\]

保留中央反射素数、平方自由与 \((m,N)=1\)。完整 X 记录全部不超过原 y 的小素因子位；K 为粗素因子个数。原 w、χ、κ 和 core 截断不变。

目标仍是 \(G_{\rm bad}=o(Z_N/\ell^2)\)，\(\eta=\ell^{-A_0}\)。
R32 的统一归一化为
\(\ell^2G_{\rm bad}/(2Z_N)=Ea_{\rm bad}+o(1)\)，其中 \(a=w\kappa\)。未暗设 \(Ea\) 有正下界；其趋零分支仍合法。

### 4.2 新结构定理与短证明

固定完整 X 后，小因子乘积固定。若粗因子集合严格包含，对应整数比大于 y；原中央窗的最大整数比仅 \(19/8\)。充分大 N 时 \(y>19/8\)，真实纤维因此是布尔反链。

假设每个非退化粗因子位 i 的条件律可耦合为

\[
Y^{(0)}\ge Y^{(1)}
\quad\text{逐坐标},
\]

分别对应该位为 0 和 1。这是明确的单坐标条件单调耦合 MCC；文献 SCP 更强，而强 Rayleigh 蕴含 SCP。[S4]

恢复第 i 位后，反链禁止两端只差这个新增位，故
\(|Y^{(0)}|-|Y^{(1)}|\ge1\)。
于是 \(\operatorname{Cov}(K,Y_i)\le0\)，求和得

\[
\operatorname{Var}(K)
=\sum_i\operatorname{Cov}(K,Y_i)\le0.
\]

所以 **K 必须在每个正纤维内恒定**。

一素数端点 cq 和二素数端点 crs 的完整 X 相同，却相差一个粗秩。因此若每个真实纤维均满足 MCC，

\[
A_c^\kappa>0\Longrightarrow\widetilde B_c=0,
\qquad G_{\rm bad}=G.
\]

在原幅度不消失的支路，这会消灭所需供应。提高 SCP 浓缩常数或改用更强负相关不等式，不能修复支持冲突。[S5]

### 4.3 近似版本也有明确费用

保留原对数标签，定义
\(\rho_c=1-\log c/\log(\beta N)\)、
\(\varepsilon_N=\log(\beta/\alpha)/\log(\beta N)\)。
在一个真实 \(K=k\ge2\) 端点上，只对 \(r,s\in\mathcal R(m)\)、\(r<s\) 且 \(1<c=m/(rs)\le D\) 的原 core 求和，有

\[
\sum_{\substack{r<s,\ r,s\in\mathcal R(m)\\1<m/(rs)\le D}}
\frac{\rho_{m/(rs)}}{J_{m/(rs)}}
\le \frac{2(k-1)}{k(k+1)}
+\varepsilon_N\frac{k-1}{k+1}.
\]

当 \(k<2\) 时空和与相应装载主项均置零。此处准确使用 \(J_c=k(k+1)/2\)，对原 w、χ 只作合法上界，不给邻居补造 χ。

对任意只依赖完整 X 的整数函数 h，结合既有低尾和归一化，

\[
Ea\le Ea_{\rm bad}
+P(K\ne h(X))
+\frac{2\ell}{\eta}P(K=h(X)+1)+o(1).
\]

若以同一个真实纤维支集上的 MCC 律近似原律，平均 TV 误差为 \(e_N\)，则

\[
\boxed{
Ea\le Ea_{\rm bad}
+\left(1+\frac{2\ell}{\eta}\right)e_N+o(1).
}
\]

故 ABS 与 \(e_N=o(\eta/\ell)\) 同时成立迫使 \(Ea=o(1)\)。只有另行证明幅度不消失时，才能说此类模型必须留下至少 \(\eta/\ell\) 级误差。离开真实支集的辅助律、较弱定性误差及仅比较小坐标边际的模型均不在否定范围。

### 4.4 原参数有限证据

本轮在 \(N=10^6\) 使用原 t、δ、y 公式，以有理对数包络严格证明 \(136<y<137\)、δ>1。固定完整小因子乘积恰为 3 的纤维，得到 4131 个真实端点：K=1 有 3058 个，K=2 有 1073 个。

对粗因子位 283、349，四格点数为 1、23、18、4089。继续使用原非均匀权上下界，严格得到正协方差和到任何同支集 MCC 律的 TV 距离大于 \(1/5\)。独立审查用另一种生成方式重得同一纤维。

这些数据不否定充分大 N 上较弱的近似性质，也未断言指定标签的 χ、w 为正。

**停止信号：** 不再把完整负回归／随机覆盖当作跨秩供应来源；近似误差不能只写 \(o(1)\) 后丢掉。重开需非单调跨秩算术控制，最终仍须支付逐 core 的坏标签质量，而非仅有相邻秩边际。

完整证明见 **route2/ratios_round33.md**。

## 五、P5/P7：原权小完全组的占位问题

保留六个真奇素数角色、同一中心、原细窗、两端互素、原权及八种强制固定外标签类型。总体图定理的入口是固定 N、固定类型，对所有起点已保证至多一个非零首参数 t。未触发 R31 唯一性入口的中心不在这一结论内。

固定 B=b 分支，原关系为

\[
a+tdz=gu,\quad b-tcx=gv,\quad M=N/g,\qquad
cux+dvz=M.
\]

返回保持 \((b,c,d,g,u,v)\) 及 \(C=(b-gv)/c=tx\)。同组点由原窗内真素数 \(x\mid C\) 唯一确定。若 x、Y 对应两个不同合格点，则

\[
k=C/(xY)\in\mathbb Z\setminus\{0\}.
\]

互素条件使 \(Y-x=sdv,\ Z-z=-scu\) 具有整数 s，奇素数条件使 s 为偶数。再由 \(zY-xZ=sM\) 重构原三步。固定 A=a 分支对称。

所以返回图恰为完全组的不交并。不同边的 k 可不同。结合冻结的目标数上界，六种类型组大小至多 2，另外两种至多 3。

令 \(S_F=\sum_{\xi\in F}\omega_\xi\)，点数 \(n_F\) 包括零权但合格目标。原返回起点质量

\[
R_N=\sum_FS_F1_{\{n_F\ge2\}}.
\]

原加权无序点对量为

\[
\mathcal P_N
=\sum_F\sum_{\{\xi,\eta\}\subset F}(\omega_\xi+\omega_\eta)
=\sum_F(n_F-1)S_F.
\]

二点上限类型 \(R_N=\mathcal P_N\)；三点上限类型有准确扣除

\[
\boxed{
R_N=\mathcal P_N-\sum_{n_F=3}S_F,
\qquad \tfrac12\mathcal P_N\le R_N\le\mathcal P_N.
}
\]

未通过首参数及其它必要过滤的前置拒绝质量仍另计一次。这个式子防止多条路径被误计成多个起点。

组内已经完全连通，增加组内混合不能减少单点组质量。Jerrum–Son–Tetali–Vigoda 需要真实投影链流量，Madras–Randall 需要实际重叠质量；这些输入不能由组内混合代替。[S6–S7]

**停止信号：** 没有原点对正下界或单点拒绝上界时，不把完全组结构写成正供应。跨类型并图可能改变不变量，但跨组原边权与目标素性仍须支付。

有限证书检查正负两分支共 12 个有向闭合及三点原权重数。小诊断不在原充分大细窗，也不验证全局唯一 t 判据。

完整证明见 **route3/p7_round33.md**。

## 六、四元数：跨核后，素性删除的损失必须计入

固定原 P/S2 盒和 d、e：

\[
dk+epq=N,\qquad k,p,q\text{ 均真素数},\quad p<q.
\]

以 p、q 的角色副本为二部顶点；只有满足全部原条件的 \((p,q)\) 才是边。原盒共同非负权不变。共享 q 或共享 p 的实际边给两种星交换，两步可改变冻结核和物理端点；没有中间反射素数边就没有该路径。

对已有正总质量 A 的图，选择一个端点后按原权重新取边：

\[
K(\epsilon,\eta)=\frac12
\sum_{v\in\epsilon\cap\eta}\frac{w_\eta}{D_v}.
\]

令 \(S_{v,\epsilon}=1_{v\in\epsilon}\sqrt{w_\epsilon/(2D_v)}\)，准确有

\[
D_w^{1/2}KD_w^{-1/2}=S^*S,\qquad
SS^*=(I+\mathcal A)/2.
\]

两个 Gram 矩阵的非零谱相同。至少两边的连通分量满足
\(\operatorname{gap}(K)=(1-\lambda_2(\mathcal A))/2\)。
原图为空时链不定义，谱定义不能证明非空。

更关键的是删除公式。令 \(E^0\) 保留全部原条件，仅去掉 k 为素数这一条；k 的原数值窗与共同权仍在。对 \(F\subset E\)，顶点上 F、其实际补集、删除边的质量分别为 a、b、r。未归一化割流满足

\[
\mathcal C_E(F)=\frac12\sum_v\frac{a_vb_v}{a_v+b_v},
\]

\[
\boxed{
\mathcal C_E(F)
=\mathcal C_{E^0}(F)
-\frac12\sum_v
\frac{a_v^2r_v}{(a_v+b_v)(a_v+b_v+r_v)}.
}
\]

这是逐项相减的恒等式，总损失不超过删除总质量。两图归一化总质量不同，不能忽略。
若 \(a_v+b_v=0\)，则 \(a_v=0\)，涉及该顶点的分式按零解释。

有限真实整数线诊断分别给仅两条对角边、三边路径、四边环，边链谱依次为

\[
(1,1),\quad (1,3/4,1/4),\quad (1,1/2,1/2,0).
\]

第一例终端图 \(K_{2,2}\) 的一个割流为 \(1/2\)，素性删除损失也为 \(1/2\)，实际割流为零，虽然每个顶点仍有真实边。这只否定“终端扩张加每个顶点非空就够了”的推理。诊断不认证原渐近细窗、浅因子上限、粗度和全部掩码，不是原大中心的反例。

**停止信号：** 未支付删除项，不能从 \(E^0\) 的扩张跳到 E；未有原 A 的下界，不能从归一化谱跳到联合量绝对正性。重开需真实删除割预算和独立质量，或有原权控制的其它跨盒交换。

完整证明见 **route3/quaternion_round33.md**。

## 七、检索、最新声明和依赖边界

本轮核读跨领域定理的实际假设、适用对象和费用。假设不符时给出原对象上的原因，保留停止记录或候选，不把方法名字当成已完成的迁移。

2026-12-03 提交的 Wang–Zhu–Song 预印本 arXiv:2612.04863v1 给出新的 Chen 型数值声明。本轮核对 Theorem 1.1 和计数定义：仍允许 \(N=p+rq\) 中 r=1，没有本项目固定 core、完整小因子历史和原中央多角色细窗的供应。它不自动给严格二素因子下界，更不自动给两真素数表示。本轮只核查陈述与迁移接口，未认证全篇证明或其外部形式化附件。[S8]

动态入口另作刷新、去重：

- OpenAI/math 的本轮 HEAD 与 R32 相同；完整取得目录后做机制检索，没有把目录取得写成读完全部稿件，未从中新增算术依赖。
- Alpöge–Claude/Rubinstein 的说明与外部核验报告和本项目 A/B/C 保持分开；本轮未运行其 Lean 内核。
- Li–Liu/Fu 的 R 反驳与 S 开放准则保持分开，未将准则形式化当作所缺算术前提成立。
- Pascadi 与 Dong–Robles–Zeindler 的既有版本范围限制保留；撤回版本不回收为证明输入。
- arXiv:2611.09007v2 的原始页面标明作者撤回并发现漏洞，本轮不用其证明声明。

版本、已读范围、反向 correction/erratum 检索和候选未准入原因见 **source_cards_round33.md**、**openai_refresh_round33.json** 和路线来源文件。检索未发现修正不等于不存在修正，也不等于完整文献获得普遍认可。

## 八、停止信号和重开次序

| 节点 | 停止信号 | 具体重开输入 |
|---|---|---|
| 谱坏输出 | 现有 cap、坏行数和母能量允许 69/40 级抽象轮廓 | 真坏行逆权尾和、负矩或实际符号抵消 |
| 平方标签小倍增 | 真素数平方标签的乘积集为 m(m+1)/2 | 适配大倍增／平方结构的工具及原平均费用 |
| 完整导子 | 独立样本假设不来自 CRT；原短带现成费用 1.065 | 原 h 依赖方向的带内平方能量或有符号跨模数节省 |
| Ratios | 原反链上精确覆盖强制单秩，近似误差有 η/ell 门 | 非单调跨秩供应和坏标签质量控制 |
| P5/P7 | 固定类型所有交换保持小完全组 | 点对下界、单点拒绝上界或真实跨类型流 |
| 四元数 | 终端扩张可被素性删除完全吃掉 | 实际删除割预算与绝对联合质量下界 |
| 全局来源 | 局部对象与完整原源尚未贯通 | 原对象等式、全部误差及逐偶数正性 |

优先保留的下一数学目标是谱坏输出门：它已有真实相邻扇区的严格节省，未付部分明确落在尾为坏行的方向。导子短频带门也已有可核算的平方能量缺口。这是研究优先判断，不是成功率或剩余难度保证。

停止针对明确接法，不是宣布整条路线不可能。只给同一未知供应换名、只改进无关常数、改掉原权／窗口／量词，或重复现成超标上界，都不登记为新进展。

## 九、预算、审查和复现

预算单位保持

\[
Q_N=\mathfrak S(N)\frac{x}{2\log x},\qquad x=2N/3.
\]

R25 的 \(0.00000401Q_N\) 只记一次；被替代的 \(0.00002813Q_N\) 不计费。旧 \(0.000191335Q_N\) 仍是未证明目标。本轮新增完整导子数值价格为 **0**。局部幂节省不替代框外、高导子、全源或逐 N 正性。

证据分三层：

1. 主稿写出一般推导、原依赖和未付条件。
2. 谱线审导子、Ratios 审谱线、P5/P7 审 Ratios、根线审 P5/P7 与四元数；总报告另作交叉审查。审查绑定最终主稿哈希。
3. 精确有限证书检查圆分环／CRT、指数、原参数纤维、返回闭合、图谱和割流。统一脚本只在临时副本执行，比较生成 JSON，并检查冻结 R32 的 450 个文件仍逐字节相同。

没有运行 Lean，没有新增公理或占位证明，没有变动 A/B/C、G19、远程仓库或仪表盘。有限证书的 PASS 不等于强哥德巴赫已形式化或证明。

完整包包含本轮主稿、独审、证书源码和结果、来源卡、依赖账本、冻结历史、统一复现程序及 SHA256 清单。原有 191 个节点不改；新增节点按局部结论和开放输入分别登记。节点数不是证明完成百分比。

## 十、原始来源

各项自证局部结果以对应正文为依据。下面列出本报告实际核读的外部接口：

- **[S1]** J. Cilleruelo, M. Z. Garaev, arXiv:1404.5070v2，Theorem 1。https://arxiv.org/pdf/1404.5070 。
- **[S2]** V. H. de la Peña, S. J. Montgomery-Smith, *Decoupling Inequalities for the Tail Probabilities of Multivariate U-statistics*，Theorem 1。https://stephenmontgomerysmith.github.io/preprints/decouple_multivariate.pdf 。
- **[S3]** H. L. Montgomery, R. C. Vaughan, *The large sieve*，Theorem 1、§2。https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf 。
- **[S4]** R. Pemantle, Y. Peres, *Concentration of Lipschitz functionals of determinantal and other strong Rayleigh measures*，Definition 2.1、Proposition 2.2。https://arxiv.org/pdf/1108.0687 。
- **[S5]** R. Adamczak, B. Polaczyk, *Concentration inequalities for some negatively dependent binary random variables*，Definition 2.1、Theorem 2.3。https://alea.impa.br/articles/v20/20-48.pdf 。
- **[S6]** M. Jerrum, J.-B. Son, P. Tetali, E. Vigoda, *Elementary bounds on Poincaré and log-Sobolev constants for decomposable Markov chains*，§2、Theorem 1。https://arxiv.org/pdf/math/0503537 。
- **[S7]** N. Madras, D. Randall, *Markov chain decomposition for convergence rate analysis*，式 (5)、Theorem 1.1、§1.2。https://randall.math.gatech.edu/r-factor.pdf 。
- **[S8]** J. Wang, T. Zhu, X. Song, *The (1 + 1.745928) Bound in Goldbach's Problem via a Quadratic Refinement of Chen's Weight*，arXiv:2612.04863v1，Theorem 1.1、§2。https://arxiv.org/html/2612.04863v1 。

**最终状态：本轮局部进展已明确记录；无条件强哥德巴赫证明尚未完成。**

