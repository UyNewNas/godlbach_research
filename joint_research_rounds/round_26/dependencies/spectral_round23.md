# R23：有界真系数的总近邻计数与全平方尾母能量

日期：2026-12-08。冻结 R22 及更早稿件，仅新增本稿。

**强哥德巴赫猜想、最终四列原来源及其总谱预算仍未证明。** 本轮的新结论针对 R10/R18/R20 已明确定义的真实平方尾母共同序列：

\[
\boxed{\|S_{\square,\le\Delta}\|_{H^1([1,2];\ell^2)}^2
\ll_\varepsilon X^{15/8+\varepsilon}.}
\tag{23.1}
\]

这里所有行列式、内容、物理 gcd 层、真实 Möbius 系数和普通时间导数均保留。新办法利用实际单列系数的一致逐项上界，直接计所有逆元分数的近邻对；它不要求任意 \(\ell^2\) 系数的最坏局部框架小，也不要求 Möbius 相消。主层的直接近邻界尚不足以自动完成全部不平衡内容层，必须在 \(b=\sqrt\Delta\) 处分段，另一段使用 R20 的固定重复素数框架。

若另行完成与原 \(F,Q_p,w_p\) 的逐原子来源识别，并核准 R20 的素数采样接口，则 (23.1) 回传为

\[
\boxed{\mathcal V_\square
\ll_\varepsilon X^{127/80+\varepsilon},}
\qquad \frac{127}{80}<\frac85.
\tag{23.2}
\]

**(23.2) 是有明确来源条件的推论；本稿没有把缺失的来源等式视为成立。** 无条件新增结论是 (23.1) 及下列独立计数引理。对最终另有四列配对掩码的二次型，不能直接从未掩码全平方推断其正部上界。

## 1. 冻结对象、逐项界及所有边界条件

沿用

\[
T=X^{7/40},\quad B=X^{27/40},\quad Q=X^{13/20},\quad
K=X^{1/20},\quad L=\log X,\quad
\Delta=X^{3/20}L^6<T,\quad N=\tau X,\quad1\le\tau\le2.
\tag{23.3}
\]

以下是充分大 \(X\) 的渐近断言；常数允许依赖固定测试函数与 \(\varepsilon\)，不依赖中心 \(\tau\)、实际内容层或其整数参数。特别有

\[
B^2=XT^2,\qquad
\frac{B}{\Delta T^2}=X^{7/40}L^{-6}\longrightarrow\infty.
\tag{23.4}
\]

原列系数及真实平方尾为

\[
\alpha_D=\sum_{\substack{d\asymp T\ {\rm prime}\\d\mid D}}
(\log d)\chi(d,D/d)\mu(D/d)
=\alpha_D^{\rm sf}+\rho_D,
\]
\[
\rho_D=-(\log d)\chi(d,dm_0)\mu(m_0),\qquad
D=d^2m_0,\quad \mu(m_0)^2=1,\quad(d,m_0)=1.
\tag{23.5}
\]

窗口 \(\chi\) 一致有界；如把上界归一为 \(1\)，则

\[
|\alpha_D|\le\sum_{d\mid D,\ d\ {\rm prime}}\log d
\le\log D,\qquad
|\alpha_D^{\rm sf}|\le\log D,\qquad |\rho_D|\le\log D.
\tag{23.6}
\]

这比仅记录 \(\ell^2\) 大小提供了额外可用信息。非零 \(\rho_D\) 的标签 \(d\) 唯一：若 \(D\) 含两个不同平方素因子，或一个指数至少三的素因子，则每个 \(\mu(D/d)\) 都为零。两列尾仍先按原物理原子分为互斥三类

\[
\rho_1\alpha_2^{\rm sf},\qquad
\alpha_1^{\rm sf}\rho_2,\qquad
\rho_1\rho_2.
\tag{23.7}
\]

第一、三类以第一列为指定尾列，第二类以第二列为指定尾列。两列均有尾时不重复赋标签。交换列时保留 R18 的 reciprocity 实相位并将其并入核。

每个非空内容层 \(abq\le\Delta\) 记

\[
V=\frac B{aq},\quad U=\frac B{bq},\quad
A_0=\frac Xq,\quad H=\frac\Delta{abq},\quad
J\asymp A_0H=\frac{X\Delta}{abq^2}.
\tag{23.8}
\]

取足够大的固定倍数并向上取整的 \(J\)，覆盖所有中间乘积频率。这里 \(q\) 是内容/物理 gcd 变量，绝非最终采样素数 \(p\asymp Q\)。由于 \(aq\le\Delta<T\)，真素数标签 \(d\asymp T\) 不整除 \(aq\)，故对 \(d_n=\rho_{aqn}\ne0\) 有

\[
d^2\mid n,\qquad
n=d^2\frac{m_0}{aq},\qquad aq\mid m_0.
\tag{23.9}
\]

对不同 \(n\) 形成的支持集合 \(\mathcal S\subset[V,2V]\)，无需重复按标签列项。由标签唯一性和 (23.4)，

\[
R:=|\mathcal S|
\le\sum_{d\asymp T\ {\rm prime}}O(V/d^2+1)
\ll V/T.
\tag{23.10}
\]

此处 \(V/T^2\ge B/(\Delta T^2)\gg1\)，所以每个 \(+1\) 已被 \(V/d^2\) 支付；同时 \(V/T\gg1\)。这一步只在正的支持计数中把素数标签数上界为 \(O(T)\)，没有在原有符号和中替换标签或丢项。

## 2. 新的独立引理：总近邻对，而非最大局部簇

### 引理 23.1：两个全剩余类分数网的近邻数

设正整数 \(n,n'\)，\(g=(n,n')\)，\(M\ge3\)。则

\[
\#\left\{(v,v')\in\mathbb Z/n\times\mathbb Z/n':
\left\|\frac vn-\frac{v'}{n'}\right\|\le\frac1M\right\}
\le\frac{2nn'}M+g.
\tag{23.11}
\]

证明：群同态

\[
(v,v')\longmapsto vn'-v'n\pmod{nn'}
\]

的像恰为模 \(nn'\) 的 \(g\) 倍数，每个像点有 \(g\) 个原像。圆周距离不超过 \(1/M\) 的像点数为
\(1+2\lfloor nn'/(gM)\rfloor\)，因 \(M\ge3\) 两端没有重复。因此近邻数准确等于

\[
g\left(1+2\left\lfloor\frac{nn'}{gM}\right\rfloor\right),
\]

进而得到 (23.11)。非整数 \(M\) 仍用同一计数。这里可以包括非本原分数和跨分母重合点；其重数正由 \(g\) 项记录。

### 引理 23.2：任意分母子集的总 gcd 费用

若 \(\mathcal S\subset[V,2V]\) 是不同整数构成的集合，\(|\mathcal S|=R\)，则

\[
\sum_{n,n'\in\mathcal S}(n,n')
\le2V\sum_{n\in\mathcal S}\tau(n)
\ll_\varepsilon VRX^\varepsilon
\tag{23.12}
\]

（本应用 \(2V\ll X\)）。证明使用准确恒等式

\[
(n,k)=\sum_{d\mid n,\ d\mid k}\varphi(d).
\]

固定 \(n\)，把第二分母扩大到完整正整数区间后

\[
\sum_{n'\in\mathcal S}(n,n')
\le\sum_{k\le2V}(n,k)
=\sum_{d\mid n}\varphi(d)\lfloor2V/d\rfloor
\le2V\sum_{d\mid n}\frac{\varphi(d)}d
\le2V\tau(n).
\]

这里只对非负计数扩大区间。没有把小物理 gcd 当作分母 gcd，也没有声称不同平方标签保证分母互素。

### 引理 23.3：有界系数的逆元频率能量

设 \(X\ge2\)、\(1\le V\ll X\)，\(m\) 支撑固定长度 \(O(U)\) 的区间，\(n\in\mathcal S\subset[V,2V]\)，并且
\(|c_m|\le C_0\)、\(|d_n|\le D_0\)。令

\[
Z_\ell=\sum_{\substack{m\asymp U,\ n\in\mathcal S\\(m,n)=1}}
c_md_n e(-\ell\bar m/n).
\tag{23.13}
\]

则对任意 \(J\ge1\)，

\[
\boxed{
\sum_{|\ell|\le J}|Z_\ell|^2
\ll_\varepsilon C_0^2D_0^2(1+U/V)^2X^\varepsilon
\left(R^2V^2+JVR\right).}
\tag{23.14}
\]

证明分三步，特别保留原分子重数。

第一步，把同一分母和同一逆元类聚合：

\[
b_{n,v}=d_n\sum_{\substack{m\asymp U\\m\equiv\bar v\pmod n}}c_m,
\quad (v,n)=1,
\qquad |b_{n,v}|\ll C_0D_0(1+U/V).
\tag{23.15}
\]

不在 \(m\) 区间中出现的类赋系数零。这里没有用一次 Cauchy 将 \(1+U/V\) 减少为平方根；(23.14) 实际承担了重数的平方。

第二步，取 \(W(x)=(\sin\pi x/(\pi x))^2\)、\(M=4\lceil J\rceil\)。当 \(|\ell|\le J\) 时 \(W(\ell/M)\ge8/\pi^2\)，且 \(\widehat W(\xi)=(1-|\xi|)_+\)。Poisson 求和给

\[
\sum_{\ell\in\mathbb Z}W(\ell/M)e(\ell\theta)
=M\sum_{k\in\mathbb Z}(1-M|\theta-k|)_+.
\tag{23.16}
\]

先用非负 \(W\) 主控左侧所需能量，展开完整平方，再对右侧每个近邻项取绝对值，得到

\[
\sum_{|\ell|\le J}|Z_\ell|^2
\ll M\sum_{\substack{(n,v),(n',v')\\
\|v/n-v'/n'\|\le1/M}}|b_{n,v}b_{n',v'}|.
\tag{23.17}
\]

第三步，**至此才**把单位分子/原出现类扩大到全部剩余类，并用 (23.15)、引理 23.1–23.2。总近邻对不超过

\[
\ll R^2V^2/M+VRX^\varepsilon.
\]

乘回 \(M\asymp J\) 得 (23.14)。本原性放宽只发生在非负计数上；原有符号 Gram 项既未被单独删去，也未被假设正定。

特别地，对真实平方尾 (23.6)、(23.10) 给

\[
\boxed{
\sum_{|\ell|\le J}|Z_\ell|^2
\ll_\varepsilon X^\varepsilon(1+U/V)^2
\left(\frac{V^4}{T^2}+\frac{JV^2}{T}\right).}
\tag{23.18}
\]

这是对具有一致逐项界的实际系数的结论，不能改写成“任意 \(\ell^2\) 系数均有同样改进框架”。零频率虽不出现在原乘积频率中，在证明上界时加入它合法，并已被 \(V^4/T^2\) 项支付。此项也解释为何不能期望此论证自动成为一般算子范数改进。

## 3. 回到真实母核：分离、乘积频率及普通导数

实际单层为 R20 (20.12)：

\[
T_j^{(h)}=
\sum_{\substack{m\asymp U,n\asymp V\\(m,n)=1}}
c_md_n e(-jh\bar m/n)
\frac A{mn}\int f(u)g(j/A-u)e(Ahu/(mn))\,du,
\quad A=\tau A_0.
\tag{23.19}
\]

外面还有 \(1/(ab)\)，输出嵌入共同序列的原指标是 \(k=qj\)。窗口和只依赖 \((\delta,z_1,z_2)\) 的有界内容选择沿用 R18 §1；没有增加 \(p,r,\tau\) 或四列配对依赖。

R18 §3.1、§4.1 的核分离在四个规范变量
\((m/U,n/V,j/A_0,h/H)\) 上的 Fourier \(L^1\) 成本为
\(O(A_0/(UV))\)，一致性来自

\[
\frac{A_0H}{UV}=\frac{X\Delta}{B^2}=X^{-1/5}L^6=o(1).
\tag{23.20}
\]

单列硬窗归入系数；Fourier 调制的模长为一。所以新引理需要的逐项界 (23.6) 与真实分母支持都被保留，不能只引用旧 \(\ell^2\) 界而跳过这项核查。Fourier 系数总变差由上述 \(L^1\) 成本支付，不形成免费独立的系数族。

分离后仍有 R18/R20 的乘积频率不等式

\[
\sum_{0<j\ll A_0}\left|\sum_{0<|h|\le H}\beta_hZ_{jh}\right|^2
\ll_\varepsilon HX^\varepsilon
\sum_{0<|\ell|\ll A_0H}|Z_\ell|^2,
\qquad |\beta_h|\ll X^\varepsilon.
\tag{23.21}
\]

这是 Cauchy 加乘法表除子重数；原 \(j>0,h\ne0\)，不出现需要另估的零乘积。对所有反演内容选择，\(\beta_h\) 的除子重数并入任意固定 \(X^\varepsilon\)。\(\ell\) 只是中间估计指标，输出支撑仍为 \(0<k<4X\)，绝非 \(X\Delta\)。

普通时间导数先在原核使用已登记恒等式

\[
\tau\partial_\tau T(f,g)=-T(uf',g)-T(f,ug').
\tag{23.22}
\]

然后对三个固定函数对分别作逐 \(\tau\) 一致的零阶估计并在 \([1,2]\) 积分。这个操作没有求导于随 \(\tau\) 选取的 Fourier 分解，也没有用中心平均代替每个中心上的统一控制。

将 (23.18) 乘上真实核、频率和外幅度费用

\[
\frac1{a^2b^2}\left(\frac{A_0}{UV}\right)^2H
\]

后，每层得到

\[
\boxed{
E^{\rm agg}_{abq}\ll_\varepsilon X^\varepsilon
\left[
\frac{X^2\Delta}{T^2}
\frac{(1+a/b)^2}{a^5bq^3}
+\frac{X^3\Delta^2}{B^2T}
\frac{(1+a/b)^2}{a^4b^2q^3}
\right].}
\tag{23.23}
\]

在平衡主层，第一项指数为 \(9/5\)，第二项为 \(71/40\)。直接把这个主层数字当作全层结果会出错：第一项平方根在 \(b\) 上含 \(b^{-1/2}\)，全求和不能当成对数。

## 4. 不平衡内容层的精确分段结账

选固定 \(1\le Y\le\Delta\)，按指定尾列方向的非尾乘子 \(b\le Y\) 或 \(b>Y\) 分段。切分依赖 \(X\) 及原整数层，独立于 \(\tau,p,r\)，不改变源原子的分组。

### 4.1 \(b\le Y\)：使用新总近邻界

在原固定 Hilbert 空间 \(H^1_\tau\ell^2_k\) 内用 Minkowski；不假设不同 \(a,b,q\) 层正交。第一项平方根的权为

\[
a^{-5/2}b^{-1/2}q^{-3/2}
+a^{-3/2}b^{-3/2}q^{-3/2}.
\tag{23.24}
\]

对 \(abq\le\Delta,b\le Y\) 求和，可扩大正和的范围，得到 \(O(\sqrt Y+1)\)。第二项平方根的权为

\[
a^{-2}b^{-1}q^{-3/2}
+a^{-1}b^{-2}q^{-3/2},
\tag{23.25}
\]

其全层和只有对数损失。所有反演除子重数亦被 \(X^\varepsilon\) 支付。因此

\[
\|S^{b\le Y}_\square\|^2
\ll_\varepsilon X^\varepsilon
\left(\frac{X^2\Delta Y}{T^2}
+\frac{X^3\Delta^2}{B^2T}\right).
\tag{23.26}
\]

### 4.2 \(b>Y\)：使用固定重复素数框架

R20 引理 20.1 的固定真素数标签框架为

\[
\mathcal L_d\ll J+V^2/T^2.
\]

它在**所有非空内容层**都是 \(O(J)\)，因为

\[
\frac{J}{V^2/T^2}\asymp
\frac{X\Delta T^2a}{bB^2}
=\frac{\Delta a}{b}\ge a^2q\ge1.
\tag{23.27}
\]

固定 \(d\) 内既约点分离至少 \(d^2/(nn')\gg T^2/V^2\)。每个 \(n\) 的逆元碰撞仍付 \(1+U/V\)。对真标签数 \(O(T)\) 使用 Cauchy，完整尾的框架上界为 \(O(TJ)\)，且由于每个 \(n\) 唯一赋标签，分组的系数平方范数总和等于原范数，不另有标签重数。

直接将 \(TJ\) 乘回 R20 的原前因子

\[
P_{abq}=X^\varepsilon
\frac{X^2\Delta}{a^2b^2qB^2T}(1+a/b)
\]

得到准确单层旧界

\[
\boxed{
E^{\rm old}_{abq}\ll_\varepsilon X^\varepsilon
\frac{X^3\Delta^2}{B^2}
\frac{1+a/b}{a^3b^3q^3}.}
\tag{23.28}
\]

其平方根由两项

\[
a^{-3/2}b^{-3/2}q^{-3/2}
+a^{-1}b^{-2}q^{-3/2}
\tag{23.29}
\]

上界。对实际有限范围 \(abq\le\Delta,b>Y\) 求和，第一项为 \(O(Y^{-1/2})\)，第二项为 \(O(Y^{-1}\log\Delta)\)。故

\[
\|S^{b>Y}_\square\|^2
\ll_\varepsilon X^\varepsilon
\frac{X^3\Delta^2}{B^2Y}.
\tag{23.30}
\]

这里将 (23.29) 的 \(a^{-1}\) 无限求和会发散；证明保留 \(a\le\Delta\)，仅在这一步支付 \(\log\Delta\)。

### 4.3 平衡切点及全母能量

再次用三角不等式合并两段，选择

\[
Y=\sqrt\Delta,
\tag{23.31}
\]

该选择在允许范围内；由 \(B^2=XT^2\)，(23.26) 的第一项与 (23.30) 相等。三个物理类别最后只付固定常数。得到

\[
\boxed{
\|S_{\square,\le\Delta}\|_{H^1\ell^2}^2
\ll_\varepsilon X^\varepsilon
\left(\frac{X^2\Delta^{3/2}}{T^2}
+\frac{X^3\Delta^2}{B^2T}\right).}
\tag{23.32}
\]

指数逐项为

\[
2+\frac32\frac3{20}-2\frac7{40}=\frac{15}8,
\qquad
3+2\frac3{20}-2\frac{27}{40}-\frac7{40}=\frac{71}{40}.
\tag{23.33}
\]

\(\Delta^{3/2}\) 与 \(\Delta^2\) 的 \(L^9,L^{12}\) 以及所有除子/分层对数并入任意 \(X^\varepsilon\)，即得 (23.1)。若不分段而将新近邻界用到 \(b\le\Delta\)，第一项仅得 \(X^2\Delta^2/T^2=X^{39/20+o(1)}\)，不足以通过原同源目标门；这正是分段不可省略的理由。

## 5. 原权回传：可证明的条件推论与未完成来源

以下沿用 R20 §4 的接口条件：母式原子必须被逐式识别为原原子 \(b_\alpha\) 的子集，且

\[
\omega_\alpha=\|b_\alpha\|_{C^1[1,2]},\qquad
F_{pr}=\sum_{\alpha:p_\alpha=p,r_\alpha=r}\omega_\alpha,
\]

原 \(F,Q_p,w_p\) 均固定于 \(\tau\)。令 \(C_\square\) 为该同源尾和，则
\(|C_\square|,|C'_\square|\le F_\square\le F\)。在原行上保持

\[
\mathbf X_\square=(w_pQ_pD_{F,p}^{-1/2}C_{\square,p})_p.
\]

R20 的原权 Cauchy 与素数采样给

\[
\mathcal V_\square:=\|\mathbf X_\square\|^2
\le\sqrt{2M_wE_w},\quad
M_w\ll Q^2/L,
\]
\[
E_w\ll\frac{\log\log(3X)}L\|S_\square\|_{H^1\ell^2}^2,
\qquad
C_{\square,p,r}=p^{-1}\sum_{0<k<4X}S_{\square,k}e(kr/p).
\tag{23.34}
\]

因此同源接口内

\[
\mathcal V_\square
\ll_\varepsilon\frac QL\sqrt{\log\log(3X)}X^{15/16+\varepsilon}
=X^{127/80+\varepsilon},
\tag{23.35}
\]

且相对于目标 \(XQ/(KL)\) 的比值至多

\[
X^{-1/80+\varepsilon}\sqrt{\log\log(3X)}.
\tag{23.36}
\]

只要把总 \(\varepsilon\) 选得小于 \(1/80\)，该比值趋于零。式 (23.34) 使用的是冻结稿中特定的素数采样输入；这里不宣称对任意系数、任意素数分母采样都有免费 \(Q^2/\log X\) 常数。

与 R22 的已登记分解结合，在相同来源条件下，\(Z=X^{1/10}\) 时

\[
|\mathcal V_\square-\mathcal T_{<Z}|
\ll_\varepsilon X^{127/80+\varepsilon}
\]

所以 (23.35) 还给 \(|\mathcal T_{<Z}|\ll X^{127/80+\varepsilon}\)。本轮无需重新对小 gcd 的 \(\mu(uv)\) 求和；整体有界系数能量已经足以控制该母式的全部交叉。但这仍是该准确分解及同源接口内的推论。

### 原来源实际检查所得停止信号

本轮重新读了原 `route1_round_35.md` §§1、7 与 R10 §7。前者定义了 \(\omega_\alpha,F,Q_p\)，并明确保留 \(W_\alpha\) 的定义、支持、导数核验；后者准确的母共同序列已写出，但注明最终 \(W_\alpha\) 的全部残余四列掩码与外部中心相位未被识别。这是原材料中的具体未完成项。

需要补齐的等式必须同时说明：每个原 \(b_\alpha\) 对应 (23.19) 的哪一个物理原子、所有外部时间因子如何分配、\(F\) 的同一个 \(C^1\) 包络如何保留、原 \(p-1\) 中心化/频率 gcd 行置换如何回传，以及配对后四列选择器如何表达在同一 Hilbert 向量上。仅有 \(|C|,|C'|\le F\) 的聚合界不足以补这条等式。

尤其若原幅度把 \(e(-Nr/p)\) 吸入 \(C_{pr}\)，普通导数是

\[
\partial_\tau[e(-Nr/p)C_{pr}]
=e(-Nr/p)\left(C'_{pr}-2\pi iX(r/p)C_{pr}\right).
\tag{23.37}
\]

该项不会因相位在零阶模平方中消失而消失。现有母能量界不自动承担这个新增 \(X\) 级导数项。四列硬掩码亦不能在有符号 Gram 和里凭逐项 \(0\le M\le1\) 删除，因为删去负贡献可能增大总和。

**停止信号 S23-source：在上述逐原子恒等式与普通导数核准完成前，只登记 (23.1) 为无条件母式结论，禁止登记“最终原平方尾预算已付”或“Goldbach 已证明”。** 若这些来源条件核准，本轮估计已留下 \(1/80\) 幂次预算，无需再为同一尾的近邻计数重开 Pell 或 Möbius 随机化。

### 5.1 外部公共行相位：零阶最大值可绕开导数，但不自动控制原 \(H^1\) 目标

可以严格区分一个较窄且有利的接口。假定已逐个原原子证明
\(b_\alpha(\tau)=e(-\tau Xr_\alpha/p_\alpha)c_\alpha(\tau)\)，
且 \(c_\alpha\) 就是本稿对应母原子。因此原尾行幅度为
\(\widetilde C_p(\tau)=U_p(\tau)C_p(\tau)\)，其中
\(U_p(\tau)=\operatorname{diag}(e(-\tau Xr/p))\)，而 \(C\) 是本稿未调制母行。
保持原 \(F_{pr}=\sum\|b_\alpha\|_{C^1}\)、原 \(Q_p\)、原 \(w_p\)，并仅要求尾为原原子子集。这已保证
\(|C_{pr}|=|\widetilde C_{pr}|\le F_{pr}\)，但**不假设** \(|C'_{pr}|\le F_{pr}\)。

若所需量仅为零阶最大值

\[
\mathcal W_0=\sup_{\tau\in[1,2]}
\sum_p|w_p|^2\|Q_pD_{F,p}^{-1/2}U_p(\tau)C_p(\tau)\|_2^2,
\tag{23.38}
\]

则 \(Q_p\) 收缩、\(D_F\) 与 \(U_p\) 交换，逐 \(\tau\) 给

\[
\sum_p|w_p|^2\|Q_pD_F^{-1/2}U_pC_p\|_2^2
\le\sum_{p,r}|w_p|^2\frac{|C_{pr}|^2}{F_{pr}}
\le\sum_{p,r}|w_p|^2|C_{pr}|.
\tag{23.39}
\]

原活跃行上的 Cauchy，再对未调制直和向量 \((w_p C_{pr})\) 使用区间长一的 Hilbert 空间 Sobolev 不等式，得到

\[
\boxed{\mathcal W_0\le
\sqrt{2M_w\,E_w(C)},\qquad
E_w(C)=\sum_{p,r}|w_p|^2\int_1^2(|C_{pr}|^2+|C'_{pr}|^2)\,d\tau.}
\tag{23.40}
\]

这里准确地

\[
M_w:=\sum_p|w_p|^2\,\#\{r:F_{pr}>0\}\ll Q^2/L;
\tag{23.41}
\]

它是原活跃行的权总质量，**不含 \(F_{pr}\) 因子**，不能与 \(\sum|w_p|^2F_{pr}\) 混淆。没有重建 \(F\)，也没有对 \(U_p\) 求导。若未调制 \(C\) 的素数采样和源识别成立，(23.1) 因而将 (23.38) 控制在 \(X^{127/80+\varepsilon}\)。只需零阶原子包络，不需把原相位吸收入本稿普通导数。这消除了**零阶最大值接口**中的外部相位费用。

然而，恢复的原 R30 合成记录使用
\(\mathcal V=\sum_p|w_p|^2\int\sum_r(|a_{pr}|^2+|a'_{pr}|^2)/F_{pr}\)
来控制物理四阶范数；R35 的谱配对显式使用 \(H^1\) Gram，R36 (36.10) 也明确为含导数的充分目标。因此当前登记的证明链要求更强的 \(H^1\) 量，而 (23.40) 没有估计
\(\int\|\partial_\tau[Q_pD_F^{-1/2}U_pC_p]\|^2\)。不能把 \(Q_pU_p\) 换成 \(U_pQ_p\)，也不能由零阶最大值替换该合成定理的导数输入。

**停止信号 S23-phase：** 若未来把最终物理输出证明改写为只依赖 (23.38) 的充分接口，(23.40) 可直接接入且不付 \(X\) 级导数；在该改写未证明前，它只是一条严格的零阶备选引理。原子来源与四列配对掩码仍须各自核准。R30 的可用文件标明为会话重建记录，本稿没有把这份记录升级为已审定的全局合成定理。

## 6. 本轮跨方法检索、弃用条件与适用范围

本轮阅读了分数簇/局部密度和加性能量大筛的 primary sources，并将其统一到实际 \(U,V,J,a,b,q\) 尺度；最终证明的新增部分是第 2 节自证初等引理，不依赖新预印本中更强的大筛定理。

1. **分数簇与 Fourier 紧支撑。** Baier–Corrigan–Lynch–Zhao 的 Lemma 2.1 明确把一般大筛与最大局部簇相联系 [S1]。本轮改为直接处理有界真实系数的二次型：紧 Fourier 支撑只留下近邻对，然后使用总近邻数。无需先控制最坏中心簇，也没有从“平均簇小”推出一般 \(\ell^2\) 算子范数小。其一般多项式/平方模新定理不承担 (23.1)。

2. **加性能量接口的精确停止。** Baker–Munsch–Shparlinski Theorem 1.1 假设固定序列 \(m_j=j^{\alpha+o(1)}\)，且频率长 \(R^\alpha\le J\le R^{2\alpha}\)，框架包含
   \[
   J E^+(\mathcal S)^{1/4}
   +J^{3/4}R^{\alpha/2}E_*^+(\mathcal S)^{1/4}.
   \]
   当前平方尾支持随 \(X,T\) 变化，并未满足该固定序列假设。即使先免费授予该适用性，在主尺度 \(R\asymp V/T=X^{1/2+o(1)}\)、\(J=X^{23/20+o(1)}\) 的自然支持规模下，\(E^+(\mathcal S)\ge R^2\) 使第一项已至少 \(JR^{1/2}=X^{7/5+o(1)}\)。旧任意系数框架路线需要小于 \(X^{51/40}\) 的常数，该接口第一项已超出，故不能单凭提高普通加性能量界结账。该比较只排除这条直接替换，不是实际能量的下界，也不是对所有加性方法的否定。[S2]

3. **不重跑的旧入口。** R21 的纯平方模逐余因子提升、完整分子块 Cotlar，以及 R22 的固定系数 Pell 逐项求和均维持各自停止线；本稿没有把再次写出除数反演或 \(\mu(uv)\) 当成新相消。

## 7. 证书与结论级别

`spectral_round23_certificate.py` 仅以标准库精确整数/有理数检查：全剩余类近邻数与同态公式、gcd 求和恒等式与上界、真实平方尾标签唯一性和内容剥离后的保存、原逆元类的碰撞次数，以及 (23.23)、(23.28)、切点和所有幂指数的代数。脚本不证明无穷尺度 Fourier/Poisson 公式、渐近除子界、旧母核分离或最终来源等式。

| 层级 | 本轮结论 |
|---|---|
| 自证初等引理 | (23.11)–(23.18)，任意分母子集、实际一致有界系数、统一所有频率长度 |
| 无条件指定母式 | (23.32)，全行列式/全内容/真符号/普通 \(H^1\) 能量 \(X^{15/8+\varepsilon}\) |
| 原权条件回传 | 逐原子同源且冻结采样接口核准时，(23.35) 为 \(X^{127/80+\varepsilon}\) |
| 最终四列与全局主包 | 原来源、配对掩码、其他主包未由本稿证明 |
| 强哥德巴赫 | 未证明 |

## 来源

- [I1] R10 `spectral_round10.md`：准确母共同序列、普通导数及最终来源边界。
- [I2] R18 `spectral_round18.md` §§1、3.1、4.1–4.2：单列窗口、有界内容选择、四变量核分离、全乘积频率。
- [I3] R20 `spectral_round20.md` §§1–4：真实平方尾唯一分组、固定重复素数框架、完整层前因子与原权条件接口。
- [I4] R22 `spectral_round22.md`：大物理 gcd 支付与剩余小 gcd 的准确有符号分解。
- [I5] 原 `route1_round_35.md` §§1、7：原 \(\omega,F,Q\) 与未完成 \(W_\alpha\) 来源。
- [S1] S. Baier, C. C. Corrigan, S. B. Lynch, L. Zhao, *Clusters of Farey fractions with polynomial denominators and the large sieve*, arXiv:2611.38704v1, 2026-11-28，特别 Lemma 2.1。[原文](https://arxiv.org/pdf/2611.38704v1)。仅其局部密度观点用于选择机制；第 2 节另行自证。
- [S2] R. C. Baker, M. Munsch, I. E. Shparlinski, *Additive energy and a large sieve inequality for sparse sequences*, arXiv:2103.12659v2, 2021-10-14；Mathematika 68 (2022), 362–399，Theorem 1.1。[原文](https://arxiv.org/pdf/2103.12659)。用于核对直接加性能量接口的费用，未作为 (23.1) 的依赖。
