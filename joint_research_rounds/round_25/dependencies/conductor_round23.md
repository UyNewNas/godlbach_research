# R23 导子：最大截点分布桥支付一个真正依赖标签的几何子源

日期：2026-12-08，Asia/Shanghai。R22 及以前文件冻结只读。本稿是新的局部解析证明及其费用核算；未作 Lean 形式化。本文没有证明强哥德巴赫猜想。

## 0. 本轮结论与实际新增

R22 留下的一个具体接口是：原余源的几何切口依赖大素数标签时，不能仅凭固定源的 BV 结论，就把三项低矩仍写成同一个固定质量。本文选择原 \(F_{21}\) 中一个真实子源，完整证明这一接口：

\[
\begin{split}
E_{23}(p,r;t)=1_{\{t=\ell_1\ell_2m\in(x/2,x]:\;&
\ell_1,\ell_2,m\in\mathbb P,\\
&x^{.168}<\ell_1\le x^{.172},\
x^{.232}<\ell_2\le x^{.236},\\
&\boxed{p(\ell_1\ell_2)^2\ge x}\}}.
\end{split}
\tag{23.1}
\]

最后一个条件恰是原适应删除的几何边界，不是额外人为赋予的标签。原真素数条件、反射粗性、中心 \(N\)、权和与四项符号都保留。源定义在原完整 \(B_0\) 上，但在部分较小的 \(p\) 标签处自动为空。

本轮的新解析步骤是最大截点版受限卷积分布定理：

\[
\sum_{q\in\mathscr Q_x}\max_{(c,q)=1}\sup_y
\left|\sum_{t\equiv c\ (q)}F_y(t)-\frac{M_y}{\varphi(q)}\right|
\ll_A x(\log x)^{-A}.
\tag{23.2}
\]

§3 证明时同时支付：每个模数各自选择截点、降本原后的最大字符和、以及随短因子 \(n\) 变化的原长素数区间。这里借用的跨领域机制是 dyadic / Rademacher–Menshov 型最大不等式；所需最大大筛只损失对数，本文给出完整的较弱前缀版证明，随后接回原卷积。

由此得到三个真实的、含 \(p\) 依赖质量 \(M_p\) 的低矩。再使用 R22 的逐行尾区间展开和端点平方根费用，有无条件的局部结论

\[
\boxed{\limsup_{2\mid N\to\infty}
\frac{|\mathcal C_N[E_{23};B_0]|}{Q_N}<.0000403.}
\tag{23.3}
\]

这不是对 E21 的又一次报价。逐点有 \(E_{23}\le F_{21}\)，故可定义新的真实余源 \(F_{23}=F_{21}-E_{23}\ge0\)。若采用 R22 已列的同一继承局部充分账本，未付合计目标由 .000235645 改为 .000195345；后一个上界仍未证明。完整全局来源、盒外及高阶导子义务没有因此消失。

## 1. 恢复原对象和全部已删源

### 1.1 原中心、标签、系数和核

始终固定原偶整数 \(N\)，置

\[
x=2N/3,\quad L=\log x,\quad I=(x/2,x],\quad
Q_N=\mathfrak S(N)x/(2L),
\]

\[
\mathfrak S(N)=2C_2\prod_{\nu\mid N,\ \nu>2}\frac{\nu-1}{\nu-2},
\quad
B_0=(.18,.20]\times(.33,.35],
\quad w=e^{L^{1/10}},\quad U=e^{L^{1/5}}.
\tag{23.4}
\]

\(\mathcal P_N\) 为 \(x^{.18}<p\le x^{.20}\)、\(p\nmid N\) 的真素数集，
\(\mathcal R_N\) 为 \(x^{.33}<r\le x^{.35}\)、\(r\nmid N\) 的真素数集。
\(q=spr\le x\) 平方自由，\((q,N)=1\)，且 \(P^+(s)\le w\)。仍取

\[
b_q=\mu(q)\sum_{\substack{j\le x/q\\(j,qN)=1}}
\frac{\mu(j)}{\varphi(j)}\log\frac{x}{qj},
\]

\[
T_q[F]=\sum_{\substack{t\in I\\(t,q)=1}}F(t)
\prod_{\nu\mid q}\left(1_{\nu\mid N-t}-\frac1{\nu-1}\right),
\qquad
\mathcal C_N[F;B_0]=\sum_{p,r,s}b_{spr}T_{spr}[F(p,r;\cdot)].
\tag{23.5}
\]

源允许依赖 \(p,r\)，但不依赖 \(s\)。本稿没有中心平均，也没有任意选择模数符号。

### 1.2 \(F_{21}\) 的确切来源

R16–21 原稿已逐篇恢复并读取。原起点为

\[
A(t)=1_I(t)1_{\mu^2(t)=1}1_{P^-(t)\ge x^{1/7}}
1_{\Omega(t)\in\{2,3\}}1_{P^-(t)\le x^{.498}}.
\tag{23.6}
\]

\(G_{\rm ad}(p,r;t)\) 保留 R9 原定义：在开窗

\[
J(p,r)=(r,\sqrt{x/p})
\tag{23.7}
\]

中标记真素因子，或三素数项的最小两因子积，原两个情形互斥。本文只使用：没有任何源素因子、且最小两因子积也不在该开窗时，\(G_{\rm ad}=0\)。

令 \(\chi_W(t)\) 表示至少一枚真素因子 \(\ell\mid t\) 满足
\(\log_x\ell\in W\)。继承的是 R16 的窄窗方案 \(W_*=(.4935,.498]\)，没有同时扣宽窗方案。全部已删源如下；表中所有因子都是真素数，乘积严格在 \(I\) 中。

| 轮次和源 | 原支持及边界 | 对本轮源不触发的理由 |
|---|---|---|
| R16：\(A_{16}^*=(A-G_{\rm ad})\chi_{W_*}\) | 至少一个素因子在 \(W_*=(.4935,.498]\) | 本轮两小因子指数不超过 .236，大因子 \(>x^{.592}/2>x^{.498}\) |
| R17：\(E_{17}\) | \(t=\ell m\)，\(\log_x\ell\in(.411,.4935]\) | 本轮 \(\Omega(t)=3\) |
| R18：\(E_2\) | \(t=\ell m\)，\(x^{1/7}\le\ell\le x^{.17}\) | 本轮 \(\Omega(t)=3\)，即使最小因子窗局部重合也不交 |
| R18：\(E_3\) | \(t=\ell_1\ell_2m\)，\(\ell_1<\ell_2\)，两小因子均在 \([x^{1/7},x^{.16}]\) | 本轮最小因子 \(>x^{.168}\) |
| R19：\(1_{B_-}E_{19}\) | 两小因子指数窗 \((.24,.245]\)、\((.25,.255]\)，仅 \(B_-=(.18,.185]\times(.33,.335]\) | 本轮最小因子指数不超过 .172 |
| R20：\(E_{20}\) | 两小因子指数窗 \((.232,.234]\)、\((.240,.242]\) | 本轮最小因子在 \((.168,.172]\)；第二因子与旧第一窗重合不造成同一整数源重合 |
| R21：\(E_{21}\) | 两小因子指数窗 \((.248,.249]\)、\((.251,.252]\) | 本轮最小因子指数不超过 .172 |

准确递推为

\[
\begin{aligned}
F_{16}^*&=(A-G_{\rm ad})(1-\chi_{W_*}),\\
F_{17}&=F_{16}^*-E_{17},\\
F_{18}&=F_{17}-E_2-E_3,\\
F_{19}&=F_{18}-1_{B_-}E_{19},\\
F_{20}&=F_{19}-E_{20},\\
F_{21}&=F_{20}-E_{21}.
\end{aligned}
\tag{23.8}
\]

R22 只改进同一个 E21 的价格，没有再删 E21，余源仍为此 \(F_{21}\)。

## 2. 本轮源逐点包含、单位条件和真实标签依赖

写 \(n=\ell_1\ell_2\)。由 (23.1)，

\[
x^{.400}<n\le x^{.408},\qquad
x^{.592}/2<m<x^{.600}.
\tag{23.9}
\]

三个素数窗对充分大 \(x\) 两两分离，且
\(\ell_1<\ell_2<m\)。因此 \(n\) 与 \(t\) 的指定分解均唯一，
\(E_{23}\) 是 \(0\)-\(1\) 真指标，\(t\) 平方自由。最小因子
\(>x^{.168}>x^{1/7}\)、且 \(\le x^{.172}<x^{.498}\)，所以 \(A(t)=1\)。

对所有原 \(p,r\) 标签：

- 两枚小素因子均小于 \(r>x^{.33}\)；
- \(m>x^{.592}/2>x^{.41}>\sqrt{x/p}\)；
- \(n>x^{.400}>r\)，而原最后条件 \(pn^2\ge x\) 恰给
  \(n\ge\sqrt{x/p}\)。

因此所有素因子都在 \(J(p,r)\) 之外，最小两因子积也在原开窗之外。
等号 \(n=\sqrt{x/p}\) 被保留；没有把开窗改为闭窗。§1 表格逐一排除了全部旧删源。于是逐个原标签和原整数有

\[
\boxed{0\le E_{23}(p,r;t)\le F_{21}(p,r;t).}
\tag{23.10}
\]

所有源素因子都与 \(p,r\) 和浅素数的窗分离，故 \((t,spr)=1\) 自动成立。这里没有增加 \((n,N)=1\)：\(\ell_1,\ell_2\) 仍可能整除 \(N\)。

此源在 \(n\) 轴的实际切口为 \(n\ge y_p\)，
\(y_p=\sqrt{x/p}\)。它随 \(p\) 改变，不能提出 \(p\) 和之外。
例如其指数边界是 \(\log_xp=1-2\log_xn\)，在本源中从 .20 移至 .184；
对 \(p<x^{.184}\) 源为空。下面始终记

\[
M_p=\sum_tE_{23}(p,r;t),
\tag{23.11}
\]

它与 \(r\) 无关，但不假定与 \(p\) 无关。

## 3. 最大截点版受限卷积分布：完整证明

### 3.1 定理的量词和受限模数

令

\[
\alpha(n)=1_{\{n=\ell_1\ell_2:\ \ell_i\in\mathbb P,\
x^{.168}<\ell_1\le x^{.172},\
x^{.232}<\ell_2\le x^{.236}\}}.
\]

由唯一分解 \(0\le\alpha(n)\le1\)。对任意实数 \(y\)，置

\[
F_y(t)=\sum_{nm=t}\alpha(n)1_{n\le y}1_{\{m\in\mathbb P\}}1_I(t),
\qquad M_y=\sum_tF_y(t).
\tag{23.12}
\]

定义 \(\mathscr Q_x\) 为所有 \(q\le x^{.42}\)，其素因子不在本轮两个小素数窗中。每个实际源原子 \(t\) 都与此族的 \(q\) 互素：两小素因子由定义排除，大素数 \(m>x^{.592}/2>x^{.42}\)。

**命题 23.1。** 对每个固定 \(A>0\)，(23.2) 成立，常数与中心 \(N\)、单位残基及各模数所选择的截点无关。对严格前缀 \(n<y\) 亦成立；对尾区间 \(n\ge y\) 由“完整源减严格前缀”得到同式至多两倍的上界。

这是本轮实际需要的新接口，不声称对所有 \(q\le x^{.42}\) 去掉素因子窗限制仍成立。

### 3.2 最大乘法大筛的前缀版

普通乘法大筛为：系数支持于一段长度 \(Y\) 的整数区间时，

\[
\sum_{d\le D}\frac d{\varphi(d)}
\sum_{\chi\bmod d}^{*}\left|\sum_na_n\chi(n)\right|^2
\ll(D^2+Y)\sum_n|a_n|^2.
\tag{23.13}
\]

星号为本原字符。由它可直接推出

\[
\boxed{
\sum_{d\le D}\frac d{\varphi(d)}
\sum_{\chi\bmod d}^{*}
\sup_y\left|\sum_{n\le y}a_n\chi(n)\right|^2
\ll \log^2(2Y)(D^2+Y)\sum_n|a_n|^2.}
\tag{23.14}
\]

证明如下。补零至长度为 \(2^k\) 的区间，\(2^k<2\max(1,Y)\)。
每个前缀唯一拆成至多 \(k+1\) 个不交 dyadic 区间，每层至多一个。
对每个固定字符，Cauchy–Schwarz 给

\[
\sup_y\left|\sum_{n\le y}a_n\chi(n)\right|^2
\le(k+1)\sum_{J\in\mathcal D}\left|\sum_{n\in J}a_n\chi(n)\right|^2,
\]

其中 \(\mathcal D\) 是这段区间所有层的 dyadic 区间族。右边与所选前缀无关。
对每个 \(J\) 应用 (23.13)。同一层的各 \(J\) 不交且覆盖原区间，
所以该层贡献不超过
\(C(D^2+2^k)\sum|a_n|^2\)。再求和 \(k+1\) 层，得到 (23.14)。

这一步允许每个本原字符分别取最大截点，强于每个模数只取一个截点；
支付的是 \(\log^2(2Y)\)，没有额外字符数或截点数。它是已知最大大筛的一个较弱特例，不作为新的普遍大筛定理认领。[LL, Theorem 11、Lemmas 23–24]

### 3.3 原 \(m\) 区间的变端点：最大化后仍须支付

原区间严格为

\[
x/(2n)<m\le x/n.
\tag{23.15}
\]

将 \(n\) 轴划为相对宽度 \(\delta=L^{-B}\) 的区间
\(J_j=(Y_j,(1+\delta)Y_j]\)，截断首尾以符合真实源。区间数
\(O(L^{B+1})\)。对每个格子使用固定矩形
\(n\in J_j,\ m\in(x/(2Y_j),x/Y_j]\)，仍保留 \(\alpha(n)1_{n\le y}\)。

真实区间与此矩形的对称差在两个长度 \(O(\delta x/n)\) 的端部条带中。
对实际 \(q\in\mathscr Q_x\) 和每个 \(n\)，\(n\) 可逆，故单位类
\(nm\equiv c\pmod q\) 在条带内的整数数至多

\[
O\!\left(\frac{\delta x}{nq}+1\right).
\]

此上界不依赖 \(y\)：插入 \(1_{n\le y}\) 只会减少条带计数。求和全部真实 \(n\)、
再求和全部 \(q\le x^{.42}\)，得到
\(O(\delta xL^2+x^{.408+.42})\)。
主项质量差另乘 \(\sum_{q\le x^{.42}}\varphi(q)^{-1}\ll L\)，得到
\(O(\delta xL^2+x^{.408}L)\)。因此在先取
\(\max_c\sup_y\) 后，全部曲边代价仍是

\[
\boxed{O(xL^{2-B}+x^{.828}+x^{.408}L).}
\tag{23.16}
\]

这里每个 \(n\) 只属于一个格子；(23.16) 没有再乘格子数。用整数上界覆盖条带仅用于估计误差，矩形主和中的 \(m\) 仍为真素数。

### 3.4 降本原、逐模数截点与 \(L^1/L^2\) 费用

固定一个矩形，写

\[
A_\chi(y)=\sum_{n\in J_j,\ n\le y}\alpha(n)\chi(n),\qquad
B_\chi=\sum_{\substack{m\in(x/(2Y_j),x/Y_j]\\m\in\mathbb P}}\chi(m).
\]

其尺度 \(Y=Y_j,\ Z\asymp x/Y_j\)，满足

\[
x^{.400}\ll Y\le x^{.408},\quad
x^{.592}\ll Z\ll x^{.600},\quad YZ\asymp x.
\tag{23.17}
\]

矩形全部原子同样是 \(q\) 的单位。字符正交后去掉主字符，有

\[
\max_{(c,q)=1}\sup_y|\Delta_j(q;c,y)|
\le\frac1{\varphi(q)}
\sum_{\substack{\chi\bmod q\\\chi\ne\chi_0}}
\sup_y|A_\chi(y)|\,|B_\chi|.
\tag{23.18}
\]

因实际单位条件，若 \(\chi\) 由本原 \(\chi^*\bmod d\)、\(d\mid q\) 诱导，
两列字符逐项相等，包括每个截点后的列。降本原提升的权满足

\[
\sum_{\substack{q\le x^{.42}\\d\mid q}}\frac1{\varphi(q)}
\ll\frac{L}{\varphi(d)}.
\]

例如 \(\varphi(dk)\ge\varphi(d)\varphi(k)\) 可直接给此式。
扩大非负上界至所有本原导子后，(23.18) 的全模数和至多

\[
CL\sum_{2\le d\le x^{.42}}\frac1{\varphi(d)}
\sum_{\chi\bmod d}^{*}A_\chi^*|B_\chi|,
\quad A_\chi^*=\sup_y|A_\chi(y)|.
\tag{23.19}
\]

至此不同 \(q\) 的不同截点已被 \(A_\chi^*\) 明确支付，没有在降本原时把它们强行设成同一个截点。

对小导子 \(d\le L^C\)，在真素数长列 \(m\) 上应用经典
Siegel–Walfisz 并部分求和得到非主字符素数和的任意对数节省。
短列仅用 \(A_\chi^*\le CY\)，不要求乘积指标 \(\alpha(n)\) 本身满足 SW。

对大本原导子段 \(D<d\le2D\)、\(D\ge L^C\)，由 Cauchy–Schwarz、
(23.14) 和长列的普通大筛，

\[
\begin{aligned}
&\sum_{D<d\le2D}\frac1{\varphi(d)}
\sum_{\chi\bmod d}^{*}A_\chi^*|B_\chi|\\
&\quad\ll
\frac{L}{D}
\sqrt{(D^2+Y)Y(D^2+Z)Z}\\
&\quad\ll
L\left(\frac{x}{D}+\sqrt{xY}+\sqrt{xZ}+\sqrt{x}\,D\right)\\
&\quad\ll L\{xL^{-C}+x^{.704}+x^{.800}+x^{.920}\}.
\end{aligned}
\tag{23.20}
\]

第一行到第二行完整支付了最大截点的 \(L^2\) 费用；第三行是所需的 \(L^1\) 字符和界。三项固定幂都严格小于 1。

最后合计 \(O(L)\) 个导子段、(23.19) 的提升因子及
\(O(L^{B+1})\) 个矩形。先取 \(B>A+4\)，再取
\(C>A+B+20\)，并提高小导子 SW 的对数精度；(23.16) 和全部余项均
\(\ll_A xL^{-A}\)。这证明命题 23.1。SW 常数无效，所以不声称显式最终生效阈值。

## 4. 原四项与三项低矩：保持真实 \(M_p\)

设

\[
V=V_N(w)=\prod_{\substack{\nu\le w\\\nu\nmid N}}\frac{\nu-2}{\nu-1},
\quad
h_p=\sum_{p\in\mathcal P_N}\frac1{p-1},\quad
h_r=\sum_{r\in\mathcal R_N}\frac1{r-1},
\]

\[
\mu_p(t)=E_{23}(p,r;t)1_{P^-(N-t)>w},\qquad
\mathcal B_x=h_r\sum_{p\in\mathcal P_N}\frac{M_p}{p-1}.
\tag{23.21}
\]

\(V\gg L^{-1/10}\)，\(h_p,h_r=O(1)\)。以下所有和均在原 \(p,r,t\) 上：

\[
\begin{aligned}
P_{11}&=\sum_{p,r,t}\mu_p(t)1_{p\mid N-t}1_{r\mid N-t},\\
P_{10}&=\sum_{p,r,t}\mu_p(t)\frac{1_{p\mid N-t}}{r-1},\\
P_{01}&=\sum_{p,r,t}\mu_p(t)\frac{1_{r\mid N-t}}{p-1},\\
P_{00}&=\sum_{p,r,t}\frac{\mu_p(t)}{(p-1)(r-1)}.
\end{aligned}
\tag{23.22}
\]

R6 的局部系数渐近、完整小 \(s\) 符号重求和和 Rankin 尾适用于这里的有界、与 \(s\) 无关的源。原小素数单位条件仍满足，且
\(spr\le Ux^{.55}\)、\(x/(spr)\ge x^{.45-o(1)}\)。同一绝对核包络也适用于插入 \(0\le E_{23}(p,r;t)\le1\)。
因此按原四项符号，

\[
\mathcal C_N[E_{23};B_0]
=\frac{\mathfrak S(N)}V(P_{11}-P_{10}-P_{01}+P_{00})+o(Q_N).
\tag{23.23}
\]

这使用 R6 已在稿内证明的局部定理和 R9 的对象定义，不新增 spectral 或未识别的同源假设；全局误差的来源与充分性仍另列于 §8。

### 4.1 浅筛的共同主项

对 \(d=1,p,r\)，记

\[
S_{p,d}=\sum_tE_{23}(p,r;t)1_{d\mid N-t}1_{P^-(N-t)>w}.
\]

浅素数 \(\nu\nmid N\) 的局部密度为 \(1/(\nu-1)\)；
若 \(\nu\mid N\)，源是 \(\nu\) 的单位，故反射坏事件不发生。
基本引理给上下组合权
\(\lambda_e^\pm\)，\(e\mid P_N(w)\)、\(e\le U\)、\(|\lambda_e^\pm|\le1\)，
且

\[
\sum_e\frac{\lambda_e^\pm}{\varphi(e)}
=V(1+O(\varepsilon_x)),\qquad
\varepsilon_x\ll e^{-cL^{1/10}}.
\]

实际 \(ed\le Ux^{.35}<x^{.42}\)，全部属于命题 23.1 的受限模数族，
且 \((N,ed)=1\)。源 \(E_{23}\) 是该命题的尾区间。
若

\[
\Delta_p(q)=
\sum_{t\equiv N\ (q)}E_{23}(p,r;t)-\frac{M_p}{\varphi(q)},
\]

则上下夹逼给

\[
\left|S_{p,d}-\frac{VM_p}{\varphi(d)}\right|
\ll \varepsilon_x\frac{VM_p}{\varphi(d)}
+\sum_e|\Delta_p(ed)|.
\tag{23.24}
\]

令 \(\mathcal E_A(q)\) 为命题 23.1 的完整源加最大前缀误差包络。
则对所有实际 \(p\)，

\[
|\Delta_p(q)|\le\mathcal E_A(q),
\qquad
\sum_{q\in\mathscr Q_x}\mathcal E_A(q)\ll_A xL^{-A}.
\tag{23.25}
\]

### 4.2 标签依赖不能产生未支付的标签个数

三项误差分别处理如下。

| 原项 | 用到的 \(d\) | 原误差求和 | 命题 23.1 的实际支付方式 |
|---|---|---|---|
| \(P_{10}\) | \(d=p\) | \(h_r\sum_{p,e}|\Delta_p(ep)|\) | \((e,p)\mapsto ep\) 单射，至多 \(h_r\sum_q\mathcal E_A(q)\) |
| \(P_{01}\) | \(d=r\) | \(\sum_p(p-1)^{-1}\sum_{r,e}|\Delta_p(er)|\) | 每个 \(p\) 的截点由同一最大包络控制；\((e,r)\mapsto er\) 单射，合计至多 \(h_p\sum_q\mathcal E_A(q)\) |
| \(P_{00}\) | \(d=1\) | \(h_r\sum_p(p-1)^{-1}\sum_e|\Delta_p(e)|\) | 至多 \(h_ph_r\sum_q\mathcal E_A(q)\) |

单射来自浅 \(e\) 的全部素因子 \(\le w\)，而 \(p,r>w\)。
没有一处乘 \(\#\mathcal P_N\) 或 \(\#\mathcal R_N\)。
基本引理的主项相对误差也可支付，因为 \(M_p\le x\) 且两个调和标签和有界。
选择充分大的固定 \(A\)，得到

\[
\boxed{
P_{10}=V\mathcal B_x+o(Vx/L),\quad
P_{01}=V\mathcal B_x+o(Vx/L),\quad
P_{00}=V\mathcal B_x+o(Vx/L).}
\tag{23.26}
\]

代回原四项，

\[
\boxed{
\mathcal C_N[E_{23};B_0]
=\frac{\mathfrak S(N)}V\{P_{11}-V\mathcal B_x\}+o(Q_N).}
\tag{23.27}
\]

这就是本轮填补的低矩桥。负基线为真实
\(h_r\sum_pM_p/(p-1)\)，没有冒充某个固定 \(M_Eh_ph_r\)。

## 5. 联合项：真实几何掩码、筛权和两个端点

取

\[
\rho=1/40,\quad R=x^\rho,\quad \eta=1/4000.
\tag{23.28}
\]

这里选一个有固定幂余量的简单参数，不做最优半径搜索。

### 5.1 保留原浅／深筛和 CRT

复用 R18 的深 Selberg 平方权，权仅依赖 \(R,w\)：

\[
\xi_1=1,\quad d\le R,\quad \mu^2(d)=1,\quad P^-(d)>w,\quad
|\xi_d|\ll\log(2R),
\]

\[
\sum_{d_1,d_2}\frac{\xi_{d_1}\xi_{d_2}}{[d_1,d_2]}
=G_w(R)^{-1},\qquad
G_w(R)=B_1(w)\rho L(1+o(1)),
\quad B_1(w)=\prod_{\nu\le w}(1-1/\nu).
\tag{23.29}
\]

真素数 \(m>x^{.592}/2>R\) 上深平方权恰为 1。
浅上权非负，主控 \(m\) 与 \(N-nm\) 同时 \(w\)-粗；
局部坏根数仍为 \(2-1_{\nu\mid N}\)，浅主密度
\(B_1(w)V\)。没有删掉整除 \(N\) 的浅素数。

设 \(D=[d_1,d_2]\)。原不交浅根分割仍为

\[
1_{E_e}(m)=
\sum_{\substack{e_1e_2=e,\ (e_1,e_2)=1\\(e,N)\mid e_1}}
1_{e_1\mid m}1_{e_2\mid N-nm}.
\tag{23.30}
\]

\(R=x^{.025}\) 小于本轮所有源因子和宏观标签，所以深素因子与它们分离。
令 \(m=De_1z\)，原 CRT 对每个根组合给

\[
\frac{x}{2nDe_1}<z\le\frac{x}{nDe_1},\qquad
z\equiv N\overline{nDe_1}\pmod{pr e_2}.
\tag{23.31}
\]

其中 \((nDe_1,pr e_2)=(N,pr e_2)=1\)，并不要求 \((nDe_1,N)=1\)。
长度主项为 \(x/(2nprDe)\)，两个端点均保留。
掩码 \(pn^2\ge x\) 不依赖 \(m,z\)，所以可留在真实两素数列上。

### 5.2 原掩码逐行恰是一个尾区间

把真 \(\ell_2\) 列按大小列为 \(v_1<\cdots<v_M\)。对固定原标签 \(p\) 和每一行 \(\ell_1\)，定义

\[
f_p(\ell_1)=\#\{j:p(\ell_1v_j)^2<x\}.
\]

原掩码精确为

\[
1_{\{p(\ell_1v_j)^2\ge x\}}=1_{\{j>f_p(\ell_1)\}}.
\tag{23.32}
\]

它含边界等号，行内至多一次跳变。若按 R22 约定在 \(M+1\) 零延拓，
则总行变差不超过 2。因此 R22 的有限 Fourier 展开给可分离总质量
\(O(\log(2M))\)，统一于 \(p,r,D,e,h\)。
固定二进列的端点截断只是单列限制，不增加行区间数。

这里证明的是该真实几何掩码的低变差；真素数指标仍在两列，反射粗性仍由原浅筛处理，没有把二者误称为低变差任意权。

### 5.3 全频、浅缩模和模数平均

对固定真实二进列 \(\ell_i\in(Y_i,2Y_i]\)，令

\[
H_0=Y_1Y_2prDe/x,\qquad
K=\left\lceil x^\eta\max(1,H_0)\right\rceil.
\]

两端点的光滑权为
\(e(hT/(prDe\,\ell_1\ell_2))\)，\(T=x/2,x\)。
R22 的可分离质量是 \(O(1+\sqrt{|h|/H_0})\)；
与 (23.32) 的质量相乘只额外支付对数。
Vaaler 锯齿系数与 Fejér 非零模求和完整给

\[
O(\log(2K)+\sqrt{K/H_0})
\tag{23.33}
\]

及相应对数掩码费用，不把每个频率另乘原原子数。

写

\[
Y_1=x^u,\quad Y_2=x^v,\quad b=u+v,\quad
pr\asymp x^\Gamma,\quad D=x^d.
\]

有

\[
u\in[.168,.172],\quad v\in[.232,.236],\quad
\Gamma\in[.51,.55],\quad 0\le d\le .05.
\tag{23.34}
\]

平衡余量为
\(\Gamma-2\max(u,v)\ge .51-.472=.038>0\)。
R21 的真实素数倒数能量平均和外层 Hölder 因而给
\(9\Gamma/8+3b/4\) 的原标签总和指数。
R22 行展开不会改变这些固定全列能量。

\(K\) 的最大指数为

\[
\eta+\max(0,.408+.55+.05-1)
=.00825=33/4000<.18.
\tag{23.35}
\]

因此 \(K<p\)，非零 \(h\) 与 \(pr\) 互素。与浅模数共享的因子仍按
\(g=(h,pr e_2)\) 精确约去，模数为 \(prf,\ f\mid e_2\)；没有假定 \(g=1\)。

全深平方权绝对和支付
\((\sum_{d\le R}|\xi_d|)^2\ll R^2\log^2(2R)\)。
于是包含两端点、全频、所有标签、浅根和完整深权的非零频率指数为

\[
\boxed{
\Phi_{23}=
\frac98\Gamma+\frac34b+2\rho+\frac\eta2
+\frac12(1-b-\Gamma-d)_+.}
\tag{23.36}
\]

本源有 \(H_0<1\) 和 \(H_0\ge1\) 两个分支，正部不能略去。
\(\Phi_{23}\) 对 \(u,v,\Gamma\) 单调增加、对 \(d\) 单调不增，
所以

\[
\max\Phi_{23}
=\frac98(.55)+\frac34(.408)+.05+.000125
+\frac12(.042)
=\boxed{\frac{7967}{8000}=.995875<1.}
\tag{23.37}
\]

对比同一参数的原逐原子取整费用：
\(.408+.55+.05=1.008>1\)。因此这里确实需要已支付的 R22 端点与能量工具；
不是在一个旧 floor-error 已够用的参数中重复包装它。

Fejér 常数模另计。由于

\[
Y_1Y_2/K\ll x^{1-\eta}/(prDe),
\quad
\sum_{d_1,d_2}\frac{|\xi_{d_1}\xi_{d_2}|}{[d_1,d_2]}
\ll\log^5(2R),
\]

以及浅根调和和与 \(\sum_{p,r}1/(pr)=O(1)\)，常数模总费用为

\[
x^{1-\eta+o(1)}=x^{3999/4000+o(1)}.
\tag{23.38}
\]

掩码不超过 1，可在这个非负误差中直接舍去；保留最小公倍数分母，
不再重复收取 \(R^2\)。固定足够小的除子界参数 \(C\epsilon\)，上述全部取整／频率余项为 \(O(x^{.9999})\)。SW/PNT 的误差仍另记为 \(o(Q_N)\)，没有被提升为这个幂节省。

### 5.4 联合项的真实主权

浅深主项相乘、用 (23.29) 抵消 \(B_1(w)\)，得到

\[
P_{11}\le
\frac{x}{2}\frac{B_1(w)V}{G_w(R)}(1+o(1))
\sum_{\substack{\ell_1,\ell_2,p,r\\p(\ell_1\ell_2)^2\ge x}}
\frac1{\ell_1\ell_2pr}
+O(x^{.9999}).
\tag{23.39}
\]

此式保持原 \(p\) 依赖掩码；没有把它的主质量换成独立的 \(H_p\) 因子。

## 6. 真源主质量、积分和严格报价

令

\[
u_0=.168,\ u_1=.172,\quad v_0=.232,\ v_1=.236,\qquad
H_r=\log(35/33).
\]

对本源 \(b=u+v\in[.400,.408]\)，有效 \(p\) 指数区间是

\[
1-2u-2v\le\log_xp\le .20.
\]

其下端在 \([.184,.20]\)，所以原 .18 下端没有另外截断这一积分。定义

\[
\mathcal H_{23}
=\int_{u_0}^{u_1}\int_{v_0}^{v_1}
\frac{\log\!\left(\frac{.20}{1-2u-2v}\right)}{uv}\,dv\,du,
\]

\[
\mathcal I_{23}
=\int_{u_0}^{u_1}\int_{v_0}^{v_1}
\frac{\log\!\left(\frac{.20}{1-2u-2v}\right)}
{uv(1-u-v)}\,dv\,du.
\tag{23.40}
\]

### 6.1 PNT 极限仍在真实移动支持上

对每个实际 \(n\)，长素数轴满足一致 PNT：

\[
\pi(x/n)-\pi(x/(2n))
=\frac{x}{2nL(1-\log_xn)}(1+o(1)),
\]

因为 \(x/n\in[x^{.592},x^{.600})\)。其相对误差对全部 \(n\) 一致。
正项求和后也对每个 \(p\) 的截点一致。

素数调和测度
\(\sum_{\ell} \ell^{-1}\delta_{\log_x\ell}\)
在固定正指数窗上趋向 \(du/u\)。
对三个真实素数轴作固定细网格的上下 Riemann 夹逼；
平面边界 \(\alpha+2u+2v=1\) 的极限测度为零。
先让 \(x\to\infty\)，再细化网格，得到

\[
\sum_{\substack{\ell_1,\ell_2,p\\p(\ell_1\ell_2)^2\ge x}}
\frac1{\ell_1\ell_2p}\longrightarrow\mathcal H_{23},
\]

\[
\frac{2L}{x}\sum_{p\in\mathcal P_N}\frac{M_p}{p-1}
\longrightarrow\mathcal I_{23},\qquad h_r\longrightarrow H_r.
\tag{23.41}
\]

删除整除 \(N\) 的宏观素数标签仅有 \(O(1)\) 个，调和质量为固定幂小量。
从 \(1/p\) 改为 \(1/(p-1)\) 同样是固定幂小量。
整个过程不删去整除 \(N\) 的源素因子。

因此由 (23.39)，

\[
\limsup\frac{P_{11}}{Vx/(2L)}
\le40\mathcal H_{23}H_r,\qquad
\frac{2L}{x}\mathcal B_x\longrightarrow\mathcal I_{23}H_r.
\tag{23.42}
\]

结合 \(P_{11}\ge0\) 与原四项桥，

\[
-\mathcal I_{23}H_r
\le\liminf\frac{\mathcal C_N[E_{23};B_0]}{Q_N}
\le\limsup\frac{\mathcal C_N[E_{23};B_0]}{Q_N}
\le(40\mathcal H_{23}-\mathcal I_{23})H_r.
\tag{23.43}
\]

### 6.2 不依赖浮点积分的报价

由 \(1-u-v\in[.592,.600]\)，

\[
\frac53\mathcal H_{23}\le\mathcal I_{23}
\le\frac{125}{74}\mathcal H_{23}.
\tag{23.44}
\]

令 \(a=u-u_0,\ b'=v-v_0\)，两者在 \([0,h]\)，\(h=1/250\)。
\(s=a+b'\le.008\)，且

\[
\log\frac{.20}{1-2u-2v}
=-\log(1-10s)\le\frac{10s}{1-10s}\le\frac{250}{23}s.
\]

因为 \(uv\ge u_0v_0\)、\(\int_0^h\int_0^h(a+b')\,da\,db'=h^3\)，有完全有理的上界

\[
\boxed{
\mathcal H_{23}\le
\frac{250}{23}\frac{h^3}{u_0v_0}
=\frac1{56028}.}
\tag{23.45}
\]

(23.43) 的负端绝对值也小于同一个正端粗包络，故

\[
\limsup\frac{|\mathcal C_N[E_{23};B_0]|}{Q_N}
\le\frac{115}{3}\mathcal H_{23}H_r
\le\frac{115}{168084}\log\frac{35}{33}
<.0000403.
\tag{23.46}
\]

最后的严格比较由有理 atanh 级数证书完成。
粗包络数值约为 .0000402575944328；数值积分仅供读者了解实际主质量：
\(\mathcal H_{23}\approx.00001642172635\)、
\(\mathcal I_{23}\approx.00002758427258\)、
负基线 \(\mathcal I_{23}H_r\approx.00000162307239\)。
这些浮点诊断不参与证明或账本扣费。

## 7. 原余源替换与净账本效果

由 (23.10)，在完整原标签盒中定义

\[
F_{23}(p,r;t)=F_{21}(p,r;t)-E_{23}(p,r;t)\ge0.
\tag{23.47}
\]

同一中心、同一原权的线性关系是

\[
\mathcal C_N[F_{21};B_0]
=\mathcal C_N[E_{23};B_0]+\mathcal C_N[F_{23};B_0].
\tag{23.48}
\]

仅在冻结稿明列的同一继承局部充分账本中：

| 项目 | 数值及状态 |
|---|---|
| R21 时其余项尚待证明的合计充分目标 | .0002242 |
| R22 将 E21 原价 .0000494 替换为 .000037955 所释放的额度 | +.000011445 |
| R22 后留给原 \(F_{21}\)、盒外和未付高阶合计的充分目标 | .000235645，仍未证明 |
| 本轮真正新增子源 E23 的保守局部价 | .0000403，本文证明 |
| 替换成 \(F_{23}\) 后留给其他未付项的合计充分目标 | \(\boxed{.000195345}\)，仍未证明 |

最后一行是 .000235645−.0000403，不能解释成原 \(F_{21}\) 已有的上界；
也不能再减一次 E21。新支付的是一个严格指明的源分量，未付项的可用预算相应减少。
本轮收益在于关闭了一个之前缺失的“真实标签依赖几何切口 + 三项低矩”接口，
不是把费用从一个未识别的全局误差中直接消掉。

## 8. 停止信号和下一道可检验原门

1. **C23-MAX-CUTOFF：已付。** 原源短卷积轴的任意前缀／尾截点可在受限模数总和内同时取最大。证据是 §3，不是由固定源等分布自动升级。
2. **C23-THREE-MOMENTS：已付于 E23。** 三项均校准到真实的 \(V\mathcal B_x\)。若换成依赖 \(r\) 或 \(p,r\) 的多参数源，须重新核对模数重数和外层权，不能直接继承 §4 的误差表。
3. **C23-ROW-VARIATION：已付于原几何切口。** 原 \(pn^2\ge x\) 在真 \(\ell_2\) 行内为一个尾区间，零延拓变差至多 2。任意素数／反射算术掩码仍不自动满足这个条件。
4. **C23-POWER：已付于列窗 (.168,.172]、(.232,.236] 及所列参数。** 包含 \(H_0<1\) 正部后的最大指数 .995875；Fejér 常数模另付 .99975。扩大列窗或标签窗必须重新付整个 (23.36)，不能只检查 R22 的零半径主幂。
5. **C23-FULL-RESIDUAL：未付。** 这里只删 \(E_{23}\)，没有对完整 \(F_{23}\)、盒外二标签、高阶导子给足够小的合计上界。
6. **C23-GLOBAL-SOURCE：未付。** 把局部结论送回强哥德巴赫仍需要完整全导子来源、\(H=A-B+R_{\rm sq}\)、已删源覆盖、数值充分账本及有限范围。R6 的局部证明与本稿没有补齐这些全局义务。
7. **C23-INEFFECTIVE-THRESHOLD：保留。** 使用经典 SW，得到充分大中心的无条件渐近估计，没有显式可供有限验证拼接的最终门槛。

下一道具体目标可用本轮已证机制扩展为：在原 \(F_{23}\) 中寻找由同一短因子轴的有限个标签依赖区间组成、且仍保留同一真素数长轴的源。
若每个标签最多 \(J=O(1)\) 个区间，最大分布误差至多再付 \(2J\)；
但各低矩外层必须仍能按实际模数单射或有界调和权支付。联合项另要求真实两列掩码的小行变差与完整指数门。只有这些条件同时成立，才可作为新子源；单有低复杂度几何描述不够。

## 9. 本轮实际读取来源与准入范围

### 9.1 本轮使用的跨领域原文

**[LL]** Allison Lewko、Mark Lewko，
*A Variational Barban–Davenport–Halberstam Theorem*，
arXiv:1111.6190v2，2012-02-06；
Journal of Number Theory 132 (2012), 2020–2045。
原文：<https://arxiv.org/pdf/1111.6190>。

实际核读 Theorem 11 的乘法大筛、Theorem 12 的 Siegel–Walfisz，
以及 §5、Lemmas 23–24（PDF 第 19–21 页）的 dyadic 最大／变差证明。
本轮准入的是可对每个字符选择截点的最大不等式机制；没有直接把
Barban–Davenport–Halberstam 的均方平均结论当作本文所需的卷积 BV。
§3.2 重证所需前缀版，§3.3–3.4 再证明原曲边卷积及 \(L^1\) 模数总和。

**[LL-Fourier]** Allison Lewko、Mark Lewko，
*Estimates for the Square Variation of Partial Sums of Fourier Series and their Rearrangements*，
arXiv:1106.0871v2。
原文：<https://arxiv.org/pdf/1106.0871>。
实际核读 Rademacher–Menshov 型 dyadic 分解入口及 Lemma 13。
用于选择最大／变差控制方向；最终局部命题的外部分析输入已经由 [LL] 和稿内前缀证明覆盖，不另外导入 Carleson 型结论。

检索过一般参数集合、向量值分布及更强卷积分布候选。本稿没有因题名相似就准入半代数集合的统一算术等分布，也没有采用未全文核对的新预印本。这里实际需要的单参数前缀已由上述可复查机制覆盖。

### 9.2 已恢复的项目原稿

| 原稿 | 实际读取定位 |
|---|---|
| R16 | <https://chatgpt.com/library?file_id=libfile_fde3_f-a8d4eb3eaddc8191bdab18069a846a57_b16923d1bd6881918dcbdee2321d458c&account_id=personal> |
| R17 | <https://chatgpt.com/library?file_id=libfile_fde3_f-a93d1b2d74f081918037b70105f7c392_b16923d1bd6881918dcbdee2321d458c&account_id=personal> |
| R18 | <https://chatgpt.com/library?file_id=libfile_fde3_f-8f08562dc2f08191a5934470f3b32432_b16923d1bd6881918dcbdee2321d458c&account_id=personal> |
| R19 | <https://chatgpt.com/library?file_id=libfile_fde3_f-4140da82b8ac8191bd4c40d4a3e9c0d1_b16923d1bd6881918dcbdee2321d458c&account_id=personal> |
| R20 | <https://chatgpt.com/library?file_id=libfile_fde3_f-c281e3f3c2088191ab7e014053d35738_b16923d1bd6881918dcbdee2321d458c&account_id=personal> |
| R21 | <https://chatgpt.com/library?file_id=libfile_fde3_f-cf4871730ac081918276c511bc857e16_b16923d1bd6881918dcbdee2321d458c&account_id=personal> |

R6、R9、R22 使用本地冻结稿。原普通大筛、SW、浅基本引理、深 Selberg 权、
Vaaler 和 R21–22 能量／端点引理的继承位置已逐项写在正文。没有使用
Alpöge 的未证声明、GRH、素数独立性或中心平均。

伴随证书仅核对有理参数门、严格对数价、dyadic 前缀分解、有限尾区间边界、
低矩外层支付的有限代数实例和净账本算术。它不把有限例子当作最大大筛、
PNT、SW、筛法渐近或强哥德巴赫的证明。最终交审状态由根代理另行记录。

