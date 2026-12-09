# R26 追加审查：固定 h、平移 j 区间的大筛准入

实际读取同轮 route1/spectral_round26.md（含原 (26.7)、(26.10)、(26.24)），以及 dependencies/spectral_round23.md 全文所需 §§1–4。本文只核验这个替代机制，不重新认证完整谱源接口。

**结论：准入。** 可以消去原乘积频率截口带来的显式 \(R\) 因子；代价是总近邻界第一项增加一个 \(H\)。全部内容层结账后得到母能量主幂 \(39/20\)，四列软窗同源行能量为 \(13/8=130/80\)，优于原稿 \(131/80\)，但仍超过目标 \(128/80\) 达 \(1/40\)。原核分离的 \((1+R\lambda)^{16}\) 费用仍须保留。

## 1. 乘 h 后的碰撞：精确计数

固定正整数 \(n,n'\)，令
\[
 g=(n,n'),\qquad \ell_0=[n,n']=nn'/g.
\]
全剩余类上的差同态
\[
 (v,v')\longmapsto h(vn'-v'n)\pmod{nn'}
\]
令 \(c_h=g\gcd(h,\ell_0)\)。该同态的像恰是步长 \(c_h\) 的子群，核大小也恰为 \(c_h\)。因此 \(M\ge3\) 时，乘 h 后的圆周近邻数准确为
\[
 c_h\left(
 1+2\left\lfloor\frac{nn'}{M c_h}\right\rfloor
 \right)
 \le \frac{2nn'}M+g\gcd(h,\ell_0).                     \tag{FH1}
\]

这没有假设乘 h 后仍按原间距分离。对 \(h\) 求和时使用
\[
 \sum_{1\le h\le H}(h,\ell_0)
 =\sum_{d\mid\ell_0}\varphi(d)\lfloor H/d\rfloor
 \le H\tau(\ell_0).                                   \tag{FH2}
\]
负 h 只给固定倍数。由于 \(\ell_0\ll V^2\ll X^2\)，其除子数可统一并入 \(X^\varepsilon\)。

## 2. 实际有界系数及任意平移区间

在 R26 的平滑核 Fourier 分离后，原联合系数仍有逐项界 \(X^\varepsilon\)，且指定尾分母仍属于 R23 的同一支持
\[
 \mathcal S\subset[V,2V],\qquad |\mathcal S|\ll V/T.
\]
不要求联合系数分离成两个独立数列。对固定 \(n\) 的同一逆元类聚合，原 m 区间的重数仍至多 \(O(1+U/V)\)；故聚合系数的模长至多 \(X^\varepsilon(1+U/V)\)。

令 \(I\) 为任意位置、长度 \(O(A_0)\) 的整数区间。将 j 平移到 I 的中心，只会使上述系数再乘单位相位 \(e(-j_0hv/n)\)，不改变模长或支持。R23 的非负 sinc 核证明因此可以逐 h 使用；全部原逆元类仅在展开后作非负近邻计数时扩大到全剩余类。

结合 (FH1)、(FH2) 及 R23 的
\[
 \sum_{n,n'\in\mathcal S}(n,n')\ll
 V|\mathcal S|X^\varepsilon,
\]
得到
\[
 \sum_{0<|h|\le H}\sum_{j\in I}|Z_{jh}|^2
 \ll X^\varepsilon H(1+U/V)^2
       \left(\frac{V^4}{T^2}+\frac{A_0V^2}{T}\right).
 \tag{FH3}
\]
即使分离后的有界系数随 h 变化，只要逐项界及支持一致，该非负计数证明仍成立。外层 Cauchy 与 \(|\beta_h|\ll X^\varepsilon\) 给
\[
 \sum_{j\in I}\left|\sum_{0<|h|\le H}\beta_hZ_{jh}\right|^2
 \ll X^\varepsilon H^2(1+U/V)^2
       \left(\frac{V^4}{T^2}+\frac{A_0V^2}{T}\right).
 \tag{FH4}
\]
该式也容许 I 包含0。若仍单列零输出，其原界不变；不需要使用非零乘积 \(jh\) 的除子重数，因此不再产生 \(R^\varepsilon\) 或显式 \(R\) 截口费用。

## 3. 原层幅度与全层结账

乘回准确原费用
\[
 \frac1{a^2b^2}\left(\frac{A_0}{UV}\right)^2,
 \quad
 U=\frac B{bq},\quad V=\frac B{aq},\quad
 A_0=\frac Xq,\quad H=\frac\Delta{abq},
\]
得到单层
\[
 E_{abq}\ll X^\varepsilon(1+R\lambda)^{16}
 \left[
 \frac{X^2\Delta^2}{T^2}
       \frac{(1+a/b)^2}{a^6b^2q^4}
 +\frac{X^3\Delta^2}{B^2T}
       \frac{(1+a/b)^2}{a^4b^2q^3}
 \right].                                            \tag{FH5}
\]
第一项平方根的层权为
\[
 a^{-3}b^{-1}q^{-2}+a^{-2}b^{-2}q^{-2}.
\]
在实际有限范围 \(abq\le\Delta\) 内求和只有对数损失。第二项是 R23 原第二项，平方根的全层求和也只有对数损失。使用 Minkowski 而非假设内容层正交，遂有
\[
 \boxed{
 \|S_\xi^{\ne0}\|_{H^1\ell^2}^2
 \ll X^\varepsilon(1+R\lambda)^{16}
 \left(\frac{X^2\Delta^2}{T^2}
       +\frac{X^3\Delta^2}{B^2T}\right).}
 \tag{FH6}
\]
普通时间导数仍由原调制不依赖时间的恒等式处理，不需要对逐时选取的 Fourier 分离求导。两项指数分别为 \(39/20\)、\(71/40\)。

## 4. 指定平方尾的独立备用检查

固定重复真素数标签 \(d\asymp T\) 及 \(g_h=(h,n)\)。因 \(|h|\le H\le\Delta=o(T)\)，充分大 X 时 \(|h|<d\)，故 \(d\nmid g_h\)。乘 h 后的既约分母 \(n/g_h\) 仍含 \(d^2\)；不能把不同 \(g_h\) 的点免费视为互不重合，须分组并支付除子数。

在固定 \(d,g_h\) 内，实际支持数至多
\[
 O\!\left(\frac{V}{g_hT^2}\right),
\]
其中常数项可以一致吸收，因为
\[
 \frac{V}{HT^2}=\frac{Bb}{\Delta T^2}\longrightarrow\infty.
\]
该组逆元聚合碰撞至多 \(1+Ug_h/V\)。固定标签的既约点分离给框架
\[
 A_0+\frac{(V/g_h)^2}{T^2}\ll A_0,
 \qquad \frac{A_0}{V^2/T^2}=a^2q\ge1.
\]
标签 Cauchy、\(g_h\mid h\) 的除子费用和全部 h 的 Cauchy 合起来，得到 R23 的旧单层界
\[
 X^\varepsilon\frac{X^3\Delta^2}{B^2}
 \frac{1+a/b}{a^3b^3q^3},
\]
但不再乘 \(R\)。全部层求和同样是 \(X^{39/20+\varepsilon}\)。这为主近邻证明提供了直接利用真实平方尾支持的独立检查。

## 5. 软窗指数与停止门

保持 R26 的同一 \(F,Q,w\) 及既定接口，(FH6) 回传给
\[
 QX^\varepsilon(1+R\lambda)^8
 \left(\frac{X\Delta}{T}
       +\frac{X^{3/2}\Delta}{B\sqrt T}\right).
\]
对原软窗 \(S=X^{3/20}L^{-5}\)，Fourier 典型 \(R\asymp P/S\)，从而 \(R\lambda\asymp\Delta/S=L^{11}\)。固定阶 Schwartz 矩支付该对数费用；四个窗仍只付一次联合调制代价。因此主幂为
\[
 \frac{13}{20}+1+\frac3{20}-\frac7{40}
 =\frac{13}{8}=\frac{130}{80}.
\]
原零输出条带的较小费用仍单独保留。

**停止门没有消失：** \(130/80>128/80\)，仍差 \(1/40\) 幂；这是固定光滑四列窗的同源界，不是硬边界误差、尾—主项、全部历史来源或 Goldbach 最终预算已经支付。后续若继续推进，需要减少 (FH4) 的 H 损耗或获得更强实际相关信息，而不能重新假设乘 h 后分离不变。
