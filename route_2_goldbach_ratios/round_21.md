# 第二十一轮：真实素数行的一阶亏损、对数导数 Ratios 与线性筛奇偶剖面

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮把第一侧直接固定为真素数。新增两项可核查的归约：无条件地用素数—复合数卷积的 1/t 缺额读出 Goldbach 质量；在 GRH_N 下，以一个对数导数和一个有限比值构造同一质量的复窗口表示。与此同时，第二十轮的正因子模型经粗数截断后，精确成为标准线性筛上下函数的凸组合，g=0 对应下界函数。最后一项是模型恒等式和经典筛界的相容性结论，不是实际整数相关的实现。

## 21.1 固定权重与两种素数行

沿用 §20 的 f=f_{k_N}、L=log N、S=𝔖(N)，N 为充分大的偶数。令 w_N(n)=f(n/N)f(1−n/N)、κ_N=∫f(x)f(1−x)dx。已有 0≤w≤1、TV(w)≤4、支撑在 [8/27,19/27]，且 5/27≤κ_N≤1/3。以下全部素数对仍按有序对计数。

```math
\begin{aligned}
G_N^{\rm prime}
&=\sum_{p+q=N}w_N(p)\log p\log q,\qquad
g_N^{\rm prime}=\frac{G_N^{\rm prime}}{NS},\\
A_\delta(m)
&=\frac1\delta\prod_{\ell\mid m}(1-\ell^{-\delta})
\quad(m\ge2,\ \delta>0),\\
\mathcal H_{N,\delta}
&=\sum_{\substack{p+m=N\\p\ {\rm prime}\\(p,N)=1}}
w_N(p)\log p\,A_\delta(m),\\
\mathsf H_N(z)
&=\frac1{NS}
\sum_{\substack{p+m=N\\p\ {\rm prime}\\(p,N)=1}}
w_N(p)\log p\,B_{z/L}(m).
\end{aligned}
```

这里的 g_N^prime 与旧记号 g_N=U_N(0) 分开：后者还包含素数幂。记 H 的 comp 上标为第二侧 m 为复合数的子和，包括 qᵃ、a≥2；本轮不把“复合数”偷换成“至少两个不同素因子”。完成权 B_η=m^{η/2}A_η 按 §18 的可去延拓在 η=0 取 Λ。

## 21.2 真素数权下的 Möbius 长尾

令 0<θ<1/2 固定，D=N^θ，0<δ≤1。使用 §19.6 的尾平方估计，但本轮只在另一侧放一个真素数权。下式也给出独立的简短核对。

```math
\begin{aligned}
R_{\delta,D}(m)
&=\sum_{\substack{d\mid m\\d>D}}\mu(d)d^{-\delta},\\
\sum_{m\le N}|R_{\delta,D}(m)|^2
&\le N\sum_{d,e>D}\frac{(d,e)}{d^{1+\delta}e^{1+\delta}}\\
&\ll N\delta^{-3}(1+\delta\log D)D^{-2\delta}.
\end{aligned}
```

写 d=ga、e=gb 并舍去 (a,b)=1：g≤D 的部分由 δ⁻²D⁻²δΣ_{g≤D}1/g 控制，g>D 的部分由 δ⁻²Σ_{g>D}g⁻¹⁻²δ 控制。这证明上式对 δ、D 一致。再由 Σ_{p≤N}(log p)²≪NL 和 Cauchy 不等式得：

```math
\left|
\frac1\delta
\sum_{\substack{p+m=N\\(p,N)=1}}
w_N(p)\log p\,R_{\delta,D}(m)
\right|
\ll
NL^{1/2}\delta^{-5/2}
\sqrt{1+\delta\log D}\,D^{-\delta}.
```

这里的 δ 指数是 −5/2：尾平方开根号给 −3/2，定义 A_δ 外面的 δ⁻¹ 必须另计。此估计不使用 GRH，也不假设剩余因子为素数。

## 21.3 BV 给出的实际素数行主项

短除子部分可逐个 d 使用 Bombieri–Vinogradov 的最大部分和形式。[Vaughan 的作者讲义，第 3 页](https://personal.science.psu.edu/rcv4/Bombieri.pdf) 给出以下版本；有界变差权通过分部求和迁移，不增加 log N。

```math
\sum_{d\le D}\max_{(a,d)=1}\sup_{y\le N}
\left|\psi(y;d,a)-\frac{y}{\varphi(d)}\right|
\ll_A NL^{-A}+N^{1/2}DL^6.
```

只需 (d,N)=1 的剩余类 a=N mod d。由 ψ 换成真素数 θ 的素数幂误差可并入第二项；中央支撑内 p|N 只能出现 N=2p，而在短除子和中只影响 d=1，删除代价 O(L/δ)。定义绝对收敛的精确 Euler 系数：

```math
\begin{aligned}
h_N(\delta)
&=\frac1\delta
\sum_{\substack{d\ge1\\(d,N)=1}}
\frac{\mu(d)}{d^\delta\varphi(d)}
=\frac1\delta\prod_{\ell\nmid N}
\left(1-\frac{\ell^{-\delta}}{\ell-1}\right),\\
\sum_{d>D}\frac1{d^\delta\varphi(d)}
&\ll\delta^{-1}D^{-\delta}.
\end{aligned}
```

后一界由 Σ_{n≤x}n/φ(n)≪x 分部求和得到；其初等证明是 n/φ(n)=Σ_{a|n}μ²(a)/φ(a)，且 Σ_a μ²(a)/(aφ(a)) 收敛。因此延长短 Euler 和另付 O(Nδ⁻²D⁻δ)。组合各项，得到无条件的一致公式：

```math
\boxed{
\begin{aligned}
\mathcal H_{N,\delta}
={}&N\kappa_N h_N(\delta)\\
&+O_{A,\theta}\!\left(
NL^{1/2}\delta^{-5/2}
\sqrt{1+\delta\log D}\,D^{-\delta}
+N\delta^{-2}D^{-\delta}\right.\\
&\hspace{35mm}\left.
+\delta^{-1}\bigl[NL^{-A}+N^{1/2}DL^6+L\bigr]
\right).
\end{aligned}}
```

```math
D=N^{1/4},\qquad t_N=16\log L,\qquad
\delta_N=\frac{t_N}{L}
\quad\Longrightarrow\quad
\boxed{\mathcal H_{N,\delta_N}
=N\kappa_N h_N(\delta_N)
+O\!\left(\frac{N}{L(\log L)^2}\right).}
```

这一步用的是无条件 BV，模数 d 一般与 N 互素；不能把它归给仅覆盖原始导子 q|N 的 GRH_N。固定 A≥4 即足以支持上述代入。

```math
\begin{aligned}
h_N(\eta)
={}&[\eta\zeta(1+\eta)]^{-1}
\prod_{\ell\mid N}(1-\ell^{-1-\eta})^{-1}\\
&\times\prod_{\ell\nmid N}
\left(1-\frac{\ell^{-\eta}}
{(\ell-1)(\ell-\ell^{-\eta})}\right),\\
B_N&=\sum_{\ell\mid N}\frac{\log\ell}{\ell-1}\ll\log L,\\
h_N(0)&=S,\qquad
\frac{h_N(\eta)}S
=1+O\bigl(|\eta|(1+B_N)\bigr).
\end{aligned}
```

最后一行在 Re η≥0、|η| 足够小且 |η|(1+B_N)≪1 时成立；第一式先在 Re η>0 成立并给零点附近的全纯延拓。N 外的对数导数由 Σ_{ℓ≥3}(log ℓ)/((ℓ−2)(ℓ−1)) 控制，N 内由 B_N 控制。故 h_N(δ_N)/S=1+O((log L)²/L)。

## 21.4 一阶亏损精确读出真素数对

若 m=q 为真素数，令 v_q=log q/L。中央支撑给 v_q=1+O(1/L)。以下导数界对所有 t≥0 一致，不把 t 的增长误并入近似常数。

```math
\begin{aligned}
tA_{t/L}(q)&=\log q\,F_t(v_q),\qquad
F_t(v)=\frac{1-e^{-tv}}v,\\
F_t'(v)&=\frac{(1+tv)e^{-tv}-1}{v^2},
\qquad |F_t'(v)|\le v^{-2},\\
\frac{t\mathcal H_{N,t/L}^{\rm prime}}{NS}
&=g_N^{\rm prime}(1-e^{-t})+O(L^{-1}+L^2/N).
\end{aligned}
```

使用已证的 g_N^prime≪1，取 t=t_N 并代入上一节，得到比双变量二阶亏损更直接的一阶身份：

```math
\boxed{
g_N^{\rm prime}
=t_N\left[
\kappa_N\frac{h_N(\delta_N)}S
-\frac{\mathcal H_{N,\delta_N}^{\rm comp}}{NS}
\right]+O(L^{-1}).
}
```

```math
\boxed{
g_N^{\rm prime}
=t_N\left[
\kappa_N-\frac{\mathcal H_{N,\delta_N}^{\rm comp}}{NS}
\right]
+O\!\left(\frac{(\log L)^3}{L}\right).
}
```

两式均无条件。第一式保留精确局部系数，第二式便于与极限因子模型比较。例如，若能另证 H_comp/(NS)≤κ_N−1/(12t_N)，便有 g_N^prime≥1/12−o(1)。这个复合数上界尚未证明；已得的总和主项并未控制复合数占去主项的最后 1/t_N 缺额。

## 21.5 素数行的全复增长降为一次前因子

```math
\boxed{\quad
|\mathsf H_N(z)|\ll(1+|z|)e^{|\Re z|/2}
\qquad(z\in\mathbb C).
\quad}
```

此界无条件，隐含常数对 N、z 一致。证明使用 [Henriot 2014 勘误的 New Theorem 5](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nairtenenbaum-uniform-with-respect-to-the-discriminanterratum.pdf)，以及[原文第一页的多变量函数类定义](https://arxiv.org/pdf/1102.1643)，仍只调用上界。

```math
\begin{aligned}
r&=|z|\ge1,\qquad
a_\ell=\min(r\log\ell/L,2),\qquad
F_r(m)=\prod_{\ell\mid m}a_\ell,\\
|B_{z/L}(m)|
&\le\frac Lr e^{|\Re z|/2}F_r(m).
\end{aligned}
```

Re z<0 时先从各因子提出 ℓ⁻ᶻ/ᴸ，再用 rad(m)≤m；因此上式不是仅限右半平面的估计。把第一变量的素数条件主控为 P⁻(n)>N^(1/10)，并取 F(n,m)=1_{P⁻(n)>N^(1/10)}1_{(nm,N)=1}F_r(m)。该函数属于固定的 M₂(2,B_ε,ε)：乘法性在定理要求的互素条件下成立，且 F≤2^{ω(m)}≤B_ε(nm)^ε。

对 Q₁=X、Q₂=N−X，取次数 g=2、定理参数 α=δ=1/2、ε=1/1600<1/800；支撑由两个长度与 N 同阶的区间覆盖，故所有定理常数一致。勘误后的精确赋值密度在 ℓ∤N 时给内 Euler 因子至多 1+[1_{ℓ>N^(1/10)}+a_ℓ]/ℓ；ℓ|N 的正赋值被单位条件全部删去。外筛乘积为 O(S/L²)。于是：

```math
\begin{aligned}
\sum_{\substack{p+m=N\\(p,N)=1}}w_N(p)F_r(m)
&\ll\frac{NS}{L^2}
\exp\left(\sum_{\ell\le N}\frac{a_\ell}{\ell}\right)
\ll\frac{NS}{L^2}(1+r)^2,\\
\sum_{\ell\le N}\frac{a_\ell}{\ell}
&\le2\log(1+r)+O(1).
\end{aligned}
```

第二行按 log ℓ=2L/r 分段，用 Mertens 部分和；r≫L 时直接用 Σ_{ℓ≤N}2/ℓ 即可。再乘 log p≤L 与 L/r，得到一次前因子。|z|≤1 时由完成 Euler 权的非负 Taylor 系数，|H(z)|≤H(1)，补上小圆盘。

```math
\begin{aligned}
|B_{z/L}(m)|&\le B_{|z|/L}(m)\le L e^{|z|/2},\\
\sum_{\substack{a\ge2\\p^a\le N}}\log p&\ll\sqrt N,\\
V_N^{\rm u}(0,z/L)
&=NS\mathsf H_N(z)
+O(\sqrt N\,L e^{|z|/2}),\\
NS\mathsf H_N(0)
&=G_N^{\rm prime}+O(\sqrt N L^2).
\end{aligned}
```

第三行删第一侧的真素数幂；第四行再删第二侧的真素数幂并补回可能的 N=2p。增长复窗口中保留第三行的指数预算，不把零点处的误差无说明地沿用到任意复参数。

## 21.6 半指数型素数行的显式竖线重建

若整函数 H 满足 |H(z)|≤C(1+|z|)exp(|Re z|/2)，对任意固定 b>0 定义：

```math
\begin{aligned}
K_b^{\rm row}(v)
&=\frac{(2b)^2e^{(b+iv)/2}}
{2\pi(b+iv)(b-iv)^2},\\
\boxed{\ H(0)&=\int_{\mathbb R}K_b^{\rm row}(v)H(b+iv)\,dv.\ }
\end{aligned}
```

将 (2b)²e^{z/2}H(z)/[z(2b−z)²] 向左闭合，唯一包围极点为 z=0，半圆边界为 O(C/R)。指数型从 1 降到 1/2 后，三次分母已足够绝对可积。

```math
\begin{aligned}
|K_b^{\rm row}(v)|
&=\frac{2b^2e^{b/2}}{\pi(b^2+v^2)^{3/2}},\\
\int_{\mathbb R}|K_b^{\rm row}|\,dv
&=\frac4\pi e^{b/2},\\
\int_{\mathbb R}|K_b^{\rm row}|(1+|b+iv|)\,dv
&=e^{b/2}(4/\pi+2b),\\
\int_{\mathbb R}\frac{|K_b^{\rm row}|}{|b+iv|}\,dv
&=\frac{e^{b/2}}b.
\end{aligned}
```

```math
\left|H(0)-\int_{-V}^{V}K_b^{\rm row}(v)H(b+iv)\,dv\right|
\le
\frac{4Cb^2e^b}{\pi}
\left(\frac1V+\frac{1+b}{2V^2}\right).
```

下文取 b=log(3/2)、V=√log L，绝对核质量为 (4/π)√(3/2)。这里只计算本核的范数，不声称它在所有重建核中最优。复核带相位；样本误差仅有实部的逐点下界不足以控制其加权积分。

## 21.7 一个对数导数与一个实际有限比值

本节起的实际谱表示使用 GRH_N；它只涉及原始导子 q|N，包含 q=1。沿用 §20 的 k=2⌈24log L⌉、Φ_k 与共同 T_N=N^{o(1)}，必要时增大该高度中的固定常数。取 c=1>b/2，并定义 Γ_{c,T} 为 Re s=1/2+c/L 上从 −iT 到 +iT 的上行线段，Γ_{0,T} 为中心线段。

```math
\begin{aligned}
J_\psi^T
&=\frac1{2\pi i}\int_{\Gamma_{c,T}}
-\frac{L'}L(s,\psi)N^s\Phi_k(s)\,ds,\\
A_\psi(0)
&=\mathbf1_{q=1}\frac N3+J_\psi^{T_N}+O_c(N^{-20}),\\
\left|\frac{L'}L(1/2+c/L+it,\psi)\right|
&\ll_c L\log(q(3+|t|)).
\end{aligned}
```

这由 −L′/L 的 Mellin 线从 Re s=2 移到 1/2+c/L 独立得到，不取有有限常数漏项的逐字符 I_ψ(ε) 极限。GRH_N 使新线严格位于非平凡零点右侧；只跨 q=1 的 s=1 极点，留数 NΦ_k(1)=N/3。Φ_k 的高阶衰减使横边沿所有高度趋零。

```math
\begin{aligned}
\text{尾}(J_\psi^T)
&\ll_c\sqrt N L\left(\frac{k}{c_0}\right)^kT^{-k}
\left(\frac{\log(q(3+T))}{k}+\frac1{k^2}\right),\\
J_1^{T_N}&\ll_c\sqrt N L\,\ell^2,
\qquad \ell=\log(k+2),\quad c_0=\log(9/8).
\end{aligned}
```

在 §20 的 T_N 上，第一行一致为 O(N⁻²⁰)。令 η=z/L，|Im z|≤V、Re z=b，沿用 §20 已核对的 I_ψ^{T_N}(z) 与主极点幅度 M(z)：

```math
\begin{aligned}
M(z)&=\frac{N^{1+\eta/2}\Phi_k(1+\eta/2)}
{\eta\zeta(1+\eta)},\\
P_N^{\rm row}(z)&=\frac{(N/3)M(z)}{\varphi(N)},\\
\mathcal R_{N,\rm all}^{\rm row,T}(z)
&=\frac1{\varphi(N)}
\sum_{q\mid N}\sum_{\psi\bmod q}^{*}
\psi(-1)J_\psi^T I_{\bar\psi}^{T}(z).
\end{aligned}
```

```math
\begin{aligned}
\mathcal R_{N,\rm all}^{\rm row,T}(z)
={}&\frac1{\varphi(N)\eta(2\pi i)^2}
\int_{\Gamma_{c,T}}\int_{\Gamma_{0,T}}
N^{s+t}\Phi_k(s)\Phi_k(t)\\
&\times\sum_{q\mid N}\sum_\psi^*
\psi(-1)\left(-\frac{L'}L(s,\psi)\right)
\frac{L(t-\eta/2,\bar\psi)}
{L(t+\eta/2,\bar\psi)}\,dt\,ds.
\end{aligned}
```

共轭字符的位置如式所示；这是保留奇偶符号的双线性式，不是模平方。完整族含 q=1 的中央积分，主极点 P 仍另计。展开两个幅度后，交叉项为 [(N/3)I₁+MJ₁]/φ(N)，总计 O(√N S L^{1+o(1)})。

```math
\begin{aligned}
V_N(0,\eta)
&=P_N^{\rm row}(z)
+\mathcal R_{N,\rm all}^{\rm row,T_N}(z)
+O_{b,c}(\sqrt N S L^{1+o(1)}+N^{-19}L^{1+o(1)}),\\
|V_N(0,\eta)-V_N^{\rm u}(0,\eta)|
&\le V_N^{\rm nu}(\rho/L,\rho/L)
\ll NS\,\rho e^{5\rho}\frac{\log L}{L},
\quad \rho=\max(1,|z|).
\end{aligned}
```

第二行使用完整反射核的非负条目、B₀≤B_{ρ/L} 与 §15.1 的非单位上界；不能从一般半正定性推出，因为该反射核并不半正定。结合上一节的素数幂删除，两行在当前窗口给实际素数行的统一有限表示，归一化误差为 L⁻¹⁺ᵒ⁽¹⁾。

## 21.8 零第一位移的显式有限模型

本节模型及下一节校准均无条件。记 ζ_q(s)=ζ(s)∏_{p|q}(1−p⁻ˢ)，m_e(q) 为准确的原始奇偶字符数，X_{q,e} 沿用 §20.5。置 a=s、d=t−η/2、w=a+d−1。在 Γ_c×Γ_0 上，Re w=(c−b/2)/L>0。定义：

```math
\begin{aligned}
U_q^{\rm row}(s,t;\eta)
&=\frac1\eta\sum_{p\nmid q}
\frac{\log p(1-p^{-\eta})}{p^{s+t-\eta/2}-1},\\
E_q(w;\eta)
&=\prod_{p\nmid q}
\frac{1-p^{-1}-p^{-1-\eta}+p^{-1-w-\eta}}
{(1-p^{-1})(1-p^{-1-\eta})},\\
R_q^{\rm row}(w;\eta)
&=\frac{q/\varphi(q)}{\eta\zeta_q(1+\eta)}
\,\zeta_q(1-w)E_q(w;\eta).
\end{aligned}
```

U 的素数级数绝对收敛；E 的首个非恒定指数为 1+w+η，实部为 1+(c+b/2)/L>1，所以修正乘积也绝对收敛。ζ_q(1−w) 使用通常的亚纯延拓，不把它误当成绝对收敛 Euler 乘积。

```math
\begin{aligned}
\mathcal M_{N,\rm all}^{\rm row,T}(z)
={}&\frac1{\varphi(N)(2\pi i)^2}
\int_{\Gamma_{c,T}}\int_{\Gamma_{0,T}}
N^{s+t}\Phi_k(s)\Phi_k(t)\\
&\times\sum_{q\mid N}\sum_{e=0}^1(-1)^em_e(q)
\left[U_q^{\rm row}
+X_{q,e}(s)X_{q,e}(t-\eta/2)R_q^{\rm row}\right]dt\,ds.
\end{aligned}
```

这就是 §14.5 混合 2/2 Euler 处方在第一位移为零时的正规化导数。有限矩形上必须先减去未反射常数 1，再取导数；具体积分核等于：

```math
\frac1\eta
\left.\partial_\varepsilon\!
\left[
Z_q^{\rm u}(\varepsilon,\eta)-1+
X_{q,e}(s-\varepsilon/2)X_{q,e}(t-\eta/2)
Z_q^{\rm d}(\varepsilon,\eta)
\right]\right|_{\varepsilon=0}.
```

此处 Z^u(0,η)=1；Z^d(0,η)=0 是抽出 ζ_q(1+ε)⁻¹ 后的解析零点，故 Gamma 因子的导数不另生一项。完整族的 Σ_{q|N}Δ(q)=0 也会独立消去公共常数，但不能据此声称逐字符有限 Mellin 常数积分为零。实际 J_ψ 的移线证明与此模型求导分开完成。

```math
|U_q^{\rm row}|
+\left|X_{q,e}(s)X_{q,e}(t-\eta/2)R_q^{\rm row}\right|
\ll_{b,c} L^8(1+|\Im s|+|\Im t|)^2.
```

此界对两条无限直线及当前全部 z 一致。可从 E 抽出 ζ_q(1+w+η)，其余无限乘积一致有界；ζ(1−w) 由 Euler 求和控制，ζ(1+w+η) 由绝对收敛控制，有限 Euler 因子只付出 q/φ(q) 的固定次幂。Gamma 的 q 次幂为 q^{(b/2−c)/L}≤1。故没有在长高度上调用向左移动的 ζ 零点自由区。

如 §20.6，把所有 Δ(q) 项留在原线上，代价 O(√N L¹²)。由 Φ 的矩估计及 2⁻ᵏ 尾，从无限模型截到任意 T≥T₀=2k/c₀ 的代价为 O(NL⁻²⁰)。两个估计均无条件。

## 21.9 平衡反射的唯一留数与精确主系数

```math
\begin{aligned}
D_{q;0,\eta}(w)
&=\frac{q/\varphi(q)}{\eta\zeta_q(1+\eta)}
\,\zeta(w)E_q(w;\eta)\prod_{p\mid q}(1-p^{w-1}),\\
\mathcal D_{N,\eta}(w)
&=\frac1{\varphi(N)}
\sum_{q\mid N}\varphi^*(q)q^{-w}D_{q;0,\eta}(w)
=\sum_{h\ge1}\frac{c_{N,\eta}(h)}{h^w}
\quad(\Re w>1),\\
f_\eta(x)&=x^{\eta/2}f(x),\qquad
g_{0,\eta}=f*f_\eta.
\end{aligned}
```

平衡 Gamma 差与 §11.5 的 Mellin–Barnes 合并给下式，其中 g̃ 为 g 的 Mellin 变换。起始线满足 Re w<Re a<1。完整族包含 q=1；以下保留其唯一留数，不与旧的仅 q>1 表达式混用。

```math
\mathcal B_{N,0,\eta}^{\infty}
=\frac{N^{1+\eta/2}}{2\pi i}
\int_{\Re w=(c-b/2)/L}
N^w\mathcal D_{N,\eta}(w)\widetilde g_{0,\eta}(w)\,dw.
```

```math
\begin{aligned}
E_q(1;\eta)&=1,\qquad
\operatorname*{Res}_{w=1}D_{1;0,\eta}(w)
=[\eta\zeta(1+\eta)]^{-1},\\
\widetilde g_{0,\eta}(1)
&=\Phi_k(1)\Phi_k(1+\eta/2),\\
-\frac{N^{2+\eta/2}}{\varphi(N)}
\frac{\widetilde g_{0,\eta}(1)}{\eta\zeta(1+\eta)}
&=-P_N^{\rm row}(z),\\
\mathcal B_{N,0,\eta}^{\infty}
&=N^{1+\eta/2}\sum_{h\ge1}c_{N,\eta}(h)
g_{0,\eta}(h/N)-P_N^{\rm row}(z).
\end{aligned}
```

对 q>1，至少一个 1−p^{w−1} 消去 w=1 的极点。起始线上行移到 Re w=3/2 时，左积分等于右积分减留数，所以符号确为 −P。g̃ 的 O((1+|Im w|)⁻²) 衰减与 ζ 的普通凸性保证横边消失；若抽出 ζ(1+w+η)，其极点 w=−η 位于起始线左侧，不被跨越。

完整导子局部代数可进一步精确化。令 A=1/p、u=p⁻η、x=p⁻ʷ，并提取全局 a₁=[ηζ(1+η)]⁻¹。则：

```math
\begin{aligned}
\mathcal A_p(x)
&=\frac{1-A-Au+Aux}{(1-A)(1-Au)(1-x)}
\qquad(p\nmid N),\\
\mathcal B_{p,e}(x)
&=\frac{x^e}{(1-Au)(1-x)}
+\frac{A(1-u)}
{\varphi(p^e)(1-A)(1-Au)}
\qquad(p^e\parallel N).
\end{aligned}
```

```math
\begin{aligned}
&1-A-Au+Aux
+\sum_{j=1}^{e}\varphi^*(p^j)x^j(1-A/x)\\
&\hspace{15mm}
=\varphi(p^e)(1-A)x^e+A(1-u)(1-x).
\end{aligned}
```

后一恒等式核查了导子归一化，包含 p=2、e=1、φ*(2)=0 的情形。与双正位移相比，此处 ramified 余项为常数项；其分子中的 1−x 已完整约掉。全选第一项得到支撑在 N|h 的主部分 m，其他选择为 r。

```math
\begin{aligned}
m_{N;0,\eta}(N)
&=\frac1{\eta\zeta(1+\eta)}
\prod_{p\nmid N}
\frac{1-p^{-1}-p^{-1-\eta}}
{(1-p^{-1})(1-p^{-1-\eta})}
\prod_{p\mid N}(1-p^{-1-\eta})^{-1}\\
&=\boxed{\frac1\eta\prod_{p\nmid N}
\left(1-\frac{p^{-\eta}}{p-1}\right)
=h_N(\eta).}
\end{aligned}
```

取消 Euler 因子先在 Re η>0 合法，再全纯延拓至零点附近。这与 §21.3 的实际 BV 主系数完全相同；没有额外的 N/φ(N)、φ(N)/N 或第二个 η⁻¹。

```math
\begin{aligned}
r_p&=\frac{1-p^{-\eta}}{(p-1)\varphi(p^e)}
\quad(p^e\parallel N),\\
c_p&=\frac{1-1/p}{1-1/p-p^{-1-\eta}}
\quad(p\nmid N),\\
r_d((N/d)j)
&=h_N(\eta)
\left(\prod_{p\mid d}r_p\right)
\mathbf1_{(j,d)=1}
\prod_{\substack{p\mid j\\p\nmid N}}c_p
\quad(d\parallel N,\ d>1).
\end{aligned}
```

每个余项至少缺失一个 p|N，所以 r(h)=0 对所有 N|h 成立。完整系数 c_{N,η}(N) 本身也精确等于 h_N(η)。保留 h=(N/d)j 的稀疏支撑后，h≤3N/2 只要求 j≤3d/2。

```math
\begin{aligned}
|c_p|&\le\frac{p-1}{p-2},\qquad
p^e|r_p|\le2|\eta|\frac{\log p}{p-1}
\quad(\Re\eta\ge0),\\
\gamma_N(j)
&=\prod_{\substack{p\mid j\\p\nmid N}}\frac{p-1}{p-2},
\qquad \sum_{j\le X}\gamma_N(j)\le X/C_2,\\
\sum_{h\le3N/2}|r(h)|
&\le\frac{3|h_N(\eta)|}{2C_2}
\left(e^{2|\eta|B_N}-1\right)
\ll S|\eta|B_N.
\end{aligned}
```

最后的线性化仅用于当前窗口，此时 |η|B_N=o(1)、|h_N(η)|≪S。对大参数应保留指数形式；对 Re η<0 不沿用本节系数主控。这里没有遗漏长度 N：酉因子支撑使每部分的计数为 O(d)，再用 pᵉ|r_p| 求和。

```math
\begin{aligned}
g_{0,\eta}(1)&=\kappa_N+O(|\eta|),\qquad
|g_{0,\eta}(x)|\le(f*f)(x),\\
P_N^{\rm row}(z)+\mathcal M_{N,\rm all}^{\rm row,T_N}(z)
&=\boxed{\kappa_NNS e^{z/2}
+O_{b,c}\!\left(
NS\frac{(1+|z|)\log L}{L}
+\sqrt N L^{12}+\frac N{L^{20}}\right).}
\end{aligned}
```

卷积支撑在 [16/27,3/2]，其中正整数倍 h/N 只有 1；这解释主支撑为何只读出 h=N。该校准无条件完成，包含全部导子及主导子的中央项。

## 21.10 已闭合的素数行复窗口身份

```math
\begin{aligned}
\mathcal E_N^{\rm row}(z)
&=\mathcal R_{N,\rm all}^{\rm row,T_N}(z)
-\mathcal M_{N,\rm all}^{\rm row,T_N}(z),\\
\mathcal W_N^{\rm row}
&=\Re\int_{-V}^{V}
K_b^{\rm row}(v)\mathcal E_N^{\rm row}(b+iv)\,dv.
\end{aligned}
```

```math
\boxed{
G_N^{\rm prime}
=\kappa_NNS+\mathcal W_N^{\rm row}
+O_{b,c}\!\left(\frac{NS}{\sqrt{\log L}}\right)
\qquad(\mathrm{GRH}_N).
}
```

实际有限表示、模型校准、素数幂删除和竖线尾在同一窗口合并得到此式。与 §20 的双比值对角相比，此处保留一个真实 −L′/L 因子，只有一个位移分母，算术整函数的指数型为 1/2。

```math
\mathcal W_N^{\rm row}\ge-\frac{NS}{12}
\quad\Longrightarrow\quad
G_N^{\rm prime}\ge
\left(\frac{11}{108}
-O((\log L)^{-1/2})\right)NS.
```

左侧是本轮明确的充分目标，尚未证明。校准显式 Euler 模型没有证明它与实际字符族误差的符号；复重建能读出奇偶方向，也没有自动赋予该方向正性。

## 21.11 正因子模型在素数行仍保留奇偶参数

令 κ>0、0≤g≤2κ，取 §20.10 的非负双边因子单纯形模型，并令第一参数为零。仅 a=1 层留下；其第二侧 b 因子层为 [κ+(g−κ)(−1)^{b−1}]ν_b，ν_b 为标准坐标单纯形测度除以 b!。

```math
\begin{aligned}
R_g(z)
&=\kappa e^{z/2}+(g-\kappa)e^{-z/2},\\
R_g^{\rm pp}(z)
&=g\,\operatorname{sinhc}(z/2),\\
W_g(t):=e^{-t/2}R_g(t)
&=\kappa+(g-\kappa)e^{-t},\\
W_g^{\rm comp}(t)
&=\kappa-g\frac{1-e^{-t}}t+(g-\kappa)e^{-t},\\
t[\kappa-W_g^{\rm comp}(t)]
&=g(1-e^{-t})-t(g-\kappa)e^{-t}\longrightarrow g.
\end{aligned}
```

所有因子层测度仍非负，复合数块在实 t≥0 上非负，且满足本轮的半指数型增长。g=0 时 W_comp=κ(1−e⁻ᵗ)，缺额仅为 κe⁻ᵗ，不能提供固定正的 1/t 缺额。

```math
\begin{aligned}
\int_{\mathbb R}K_b^{\rm row}(v)
\left[R_g(b+iv)-\kappa e^{(b+iv)/2}\right]\,dv
&=g-\kappa,\\
\sup_{T\le t\le2T}|W_{g_1}(t)-W_{g_2}(t)|
&=|g_1-g_2|e^{-T}.
\end{aligned}
```

复核准确读出该方向；g=0 时得到 −κ，确实违反 −1/12 的充分阈值。远正窗在此比较族上的逆条件数至少为 eᵀ，相比双变量的 e²ᵀ 有所改善，但没有消除自由参数。

本节的精确性属于模型内部。它与一阶亏损身份及固定参数极限相容；没有声称它在有限 N 满足 §21.3 含 h_N 的精细渐近式。h_N/S−1=O((log L)²/L) 大于该式的细余项，但乘 t_N 后仍为 o(1)，所以只可在 §21.4 的较粗身份中略去。有限 N 的局部校正、细余项和整数条件 n+m=N 均未由此模型实现。

## 21.12 固定粗数截断给合法的实际边际

对每个固定 u>1，定义实际归一化粗数素数行。P⁻(m) 表示 m 的最小素因子；本节不令 u 随 N 趋于无穷。

```math
\mathcal S_N(u)
=\frac L{NS}
\sum_{\substack{p+m=N\\p\ {\rm prime},\ (p,N)=1\\
P^-(m)\ge N^{1/u}}}
w_N(p)\log p.
```

§20.12 的平方自由经验测度有以下精确关系，s_j=log q_j/L。逆因子权只作用于第二侧，第一侧的 log p 权得以保留。

```math
\sum_b\int_{\min_j s_j\ge1/u}
\frac{d\mu_{N;1,b}^{\rm arith}}{\prod_j s_j}
=
\frac L{NS}
\sum_{\substack{p+m=N\\p\ {\rm prime},\ (p,N)=1\\
m\ {\rm squarefree},\ P^-(m)\ge N^{1/u}}}
w_N(p)\log p.
```

```math
\left|\mathcal S_N(u)
-\sum_b\int_{\min s_j\ge1/u}
\frac{d\mu_{N;1,b}^{\rm arith}}{\prod_j s_j}\right|
\ll
\frac{L^2}{S N^{1/u}}=o(1).
```

因为粗数中的平方因子 q² 必有 q≥N^(1/u)，其删除代价由 L²(NS)⁻¹Σ_{q≥N^(1/u)}N/q² 控制。只有有限个 b≤u 的层，截断区域上的逆权有界；对下节的候选单纯形测度，阈值边界还具有零质量，所以这些截断积分可以合法通过弱收敛极限。对任意其他候选测度仍须核对边界质量，不能仅凭有界性宣称连续。

```math
\mathcal S_N(u)=g_N^{\rm prime}+O(L^{-1})
\qquad(1<u\le2,\ u\ {\rm fixed}).
```

这是因为中央 m<N，若所有素因子均至少为 √N，则 m 只能为真素数；再用 log m=L+O(1) 及已知 g_N^prime≪1。端点 u=1 不纳入此式：有限 N 的中央 m<N 在该截断下为空。

## 21.13 逆因子单纯形恰给 Buchstab–Dickman 身份

```math
\begin{aligned}
I_b(u)
&=\frac1{b!}\int_{\substack{s_1+\cdots+s_b=1\\s_j\ge1/u}}
\frac{ds_1\cdots ds_{b-1}}{s_1\cdots s_b},
\qquad I_1(u)=1\quad(u>1),\\
M_g(u)
&=\sum_{b\ge1}
[\kappa+(g-\kappa)(-1)^{b-1}]\,I_b(u).
\end{aligned}
```

b>u 时积分为空；b=u≥2 时区域只有退化边界、坐标测度为零。令 h(x)=1_{x≥1}/x，缩放 x_j=us_j 给 I_b(u)=u h^{*b}(u)/b!。这里的 u 不能省略：坐标体积贡献 u^{−(b−1)}，逆积贡献 uᵇ。

```math
\begin{aligned}
u h^{*b}(u)
&=b\,[(xh)*h^{*(b-1)}](u),\qquad xh(x)=\mathbf1_{x\ge1},\\
I_b'(u)&=\frac{I_{b-1}(u-1)}{u-1}\quad(b\ge2,\ u>2),\\
B(u):=\sum_{b\ge1}I_b(u),\quad
D(u)&:=\sum_{b\ge1}(-1)^{b-1}I_b(u),\\
B'(u)&=\frac{B(u-1)}{u-1},\qquad
D'(u)=-\frac{D(u-1)}{u-1},\\
B(u)&=D(u)=1\qquad(1<u\le2).
\end{aligned}
```

这分别是 uω(u) 与 ρ(u−1) 的延迟方程和初值，其中 ω 是 Buchstab 函数、ρ 是 Dickman 函数。因此模型内有精确身份：

```math
\boxed{
B(u)=u\omega(u),\qquad
D(u)=\rho(u-1),\qquad
M_g(u)=\kappa u\omega(u)+(g-\kappa)\rho(u-1).
}
```

```math
\boxed{
M_g'(u)=\frac{M_{2\kappa-g}(u-1)}{u-1}\quad(u>2).
}
```

这是模型中的精确因子删除关系：删除一个因子把参数 g 交换成 2κ−g，并不决定 g。本关系没有把真实共 N 的加性筛转换成一个已封闭的一变量微分方程。

```math
M_g(u)=
\begin{cases}
g,&1<u\le2,\\
g+(2\kappa-g)\log(u-1),&2\le u\le3.
\end{cases}
```

为避免与平滑权 f 混淆，以下把标准线性筛函数记为 f_lin、F_lin。其常用归一化及延迟方程见 [Matomäki–Zuniga-Alterman，Weighted sieves with switching，§2.3、式 (2.4)](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/weighted-sieves-with-switching/986429394BA969687D48224E177E2F1C)。

```math
\begin{gathered}
sF_{\rm lin}(s)=2e^\gamma\quad(0<s\le3),\qquad
sf_{\rm lin}(s)=0\quad(0<s\le2),\\
(sF_{\rm lin}(s))'=f_{\rm lin}(s-1)\quad(s>3),\qquad
(sf_{\rm lin}(s))'=F_{\rm lin}(s-1)\quad(s>2).
\end{gathered}
```

把 B±D 的方程与上述系统比较，直接得到经典函数间的恒等式及本轮模型的精确分解；这里不把这些经典函数关系本身称为新的筛定理。

```math
\begin{aligned}
u\omega(u)+\rho(u-1)&=e^{-\gamma}uF_{\rm lin}(u),\\
u\omega(u)-\rho(u-1)&=e^{-\gamma}uf_{\rm lin}(u),\\
\boxed{\ M_g(u)
&=\frac{e^{-\gamma}u}{2}
[gF_{\rm lin}(u)+(2\kappa-g)f_{\rm lin}(u)].\ }
\end{aligned}
```

| 模型参数 | 精确粗数剖面 | 素数—素数质量 |
| --- | --- | --- |
| g=0 | κe⁻ᵞu f_lin(u) | 0 |
| g=κ | κuω(u) | κ |
| g=2κ | κe⁻ᵞu F_lin(u) | 2κ |

## 21.14 标准实际筛界仍容纳整个模型族

对 §21.12 的实际素数行，局部整除密度为 λ_N(p)=1/(p−1) 当 p∤N，λ_N(p)=0 当 p|N。取大小 X=κ_NN，BV 给任意固定 θ<1/2 的分布水平 D=N^θ；有界变差和单位条件的误差处理与 §21.3 相同。

```math
\begin{aligned}
V_N(y)&=\prod_{\substack{p<y\\p\nmid N}}
\left(1-\frac1{p-1}\right),\\
V_N(N^{1/u})
&=(1+o(1))\frac{e^{-\gamma}uS}{L}
\qquad(u>1\ {\rm fixed}).
\end{aligned}
```

此归一化由 Mertens 乘积与完整 Goldbach 奇异级数比较得到。p|N 且 p≥N^(1/u) 的局部尾有一致 o(1) 贡献。移除 p|N 只缩小区间筛乘积，故一维筛条件的常数可对 N 一致。

```math
\boxed{
\kappa_Ne^{-\gamma}u f_{\rm lin}(\theta u)+o(1)
\le\mathcal S_N(u)
\le\kappa_Ne^{-\gamma}u F_{\rm lin}(\theta u)+o(1)
\quad(\theta u>1).
}
```

这里使用的是上述文献 Lemma 2.5 的标准水平参数 s=θu。模型等式 M₀(u)=κe⁻ᵞu f_lin(u) 的参数是 u，不能说它精确饱和了 BV 在 θu 处的实际下界。f_lin 递增、F_lin 递减，故对 0<θ≤1、θu>1 有：

```math
\kappa e^{-\gamma}u f_{\rm lin}(\theta u)
\le\kappa e^{-\gamma}u f_{\rm lin}(u)
\le M_g(u)
\le\kappa e^{-\gamma}u F_{\rm lin}(u)
\le\kappa e^{-\gamma}u F_{\rm lin}(\theta u).
```

所以已有的一维粗数素数行上下包络不能排除 g=0；即使另有输入提供同样形式、θ=1 的包络，它仍恰落在参数 u 的下筛剖面上。这里没有证明实际分布达到水平 1，也没有证明该模型满足所有标记除子、切换或双线性身份。

## 21.15 未筛边际与绝对短尾各自遗漏了什么

不能去掉粗数截断后，把普通加权素数定理当作因子测度的有限边际。逆积在单纯形边界无界，而且对每个 b≥2，∫(∏s_j)⁻¹dν_b=∞；实际未筛恒等式还有 squarefree 限制，Euler 权下的平方因子删除估计不能在去掉 Euler 权后照搬。固定 u 的结论也不能未经一致性证明改成 u=u_N→∞。

```math
M_{g_1}(u)-M_{g_2}(u)
=(g_1-g_2)\rho(u-1).
```

粗数截断合法保留的奇偶方向正是 Dickman 项。它在 u→∞ 时趋零，但这只描述模型的正则化边际，不允许交换实际经验测度的无界逆矩极限。

同样，§21.2 的绝对短尾自然包含 D⁻δ=e⁻ᶿᵗ，而 R_g 的未完成总行奇偶信号为 e⁻ᵗ。在这类绝对估计中，相比目标信号的指数损失是 e^{(1−θ)t}，还未计 δ⁻¹ 等多项式损失。这是对当前绝对估计能力的界定，不是实际有符号误差的下界，也不是对抵消方法的不可能性结论。

```math
\begin{aligned}
\mathcal H_{\delta,\mathrm{tail}}^{\rm pp}
&=-\frac1\delta
\sum_{\substack{p+q=N\\(p,N)=1}}
w_N(p)\log p\,q^{-\delta}
\qquad(D<N/4),\\
\frac{\mathcal H_{\delta,\mathrm{tail}}^{\rm pp}}{NS}
&=-g_N^{\rm prime,u}\frac{e^{-t}}t
\left[1+O\left(\frac{1+t}{L}\right)\right],
\quad \delta=t/L,\quad t=O(\log L),\\
g_N^{\rm prime,u}&=g_N^{\rm prime}+O(L^2/N).
\end{aligned}
```

被截掉的 d=q 项已含一个真实 Goldbach 子和。它并不独自等于完整奇偶方向：复合数块也随 g 变化，合并后才留下总行的 (g−κ)e⁻ᵗ。另须保留 §15.10 的区别：BV 可估剩余 c 不受限的 Σ_cΛ(N−dc)w_N(dc)，在 c 上恢复 Λ(c) 后成为 Σ_cΛ(c)Λ(N−dc)w_N(dc)，仍是一项两素数线性形式相关。

## 21.16 本轮状态与后续实际目标

| 本轮事项 | 已证明的结论 | 尚未完成的输入 |
| --- | --- | --- |
| 真素数行的大正位移 | 无条件 H=Nκh_N+O(N/[L(log L)²])，t_N=16log L | 未控制复合数部分的最后 1/t_N 缺额 |
| 一阶亏损 | 无条件恢复 g_N^prime；保留 h_N 时误差 O(1/L) | H_comp/(NS)≤κ−1/(12t_N) 未证 |
| 全复增长与竖线重建 | 无条件，半指数型、一次前因子；核质量 (4/π)√(3/2) | 重建本身不提供实际误差符号 |
| 一个对数导数加一个比值 | GRH_N 下实际完整族共同有限表示 | 未证明有符号字符族与模型的尖锐接近 |
| 素数行显式模型 | 无条件校准；c_{N,η}(N)=h_N(η) 精确 | 不把模型校准当作 Ratios 误差估计 |
| 素数行复窗口 Goldbach 身份 | GRH_N 下 G=κNS+W_row+O(NS/√log L) | W_row≥−NS/12 未证 |
| 粗数正因子模型 | 精确为线性筛上、下剖面的凸组合 | 未实现有限 N 局部校正及完整 n+m=N |
| 标准粗数筛约束 | 实际 BV 包络成立，整个 0≤g≤2κ 模型族仍相容 | 标记余因子及双线性相关仍须实际估计 |
| 完整 Ratios 与整数强哥猜 | 未证明 | 不产生新的有限核验阈值 |

后续主攻固定在真实共同 N 的相关上：无条件路线需要给 H_comp 一个 1/t_N 级的严格缺额；Ratios 路线需要给 W_row 尖锐的单边界。因子删除、普通分布水平和粗数筛包络所能保留的奇偶自由度现已明确，继续推进时应直接检验带素数余因子或等价的有符号字符投影，而不再把已闭合的复位移表示当成剩余缺口。
