# 第二十四轮：中央薄层的增长素因子数截断与临界余因子层

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮的主要实际进展是：在 ε=C(log log N)²/log N 的中央薄层中，Ω(N−p)≤⌊(log log N)/3⌋ 的全部真实素数行贡献，其总变差为 o(1)。该结论允许素因子数随 N 增长，包含重复素因子，并同时控制一致有界的 Laplace／Ratios 测试。临界余因子窗口则已分解为真正的 N=p+qr 三素数层及可量化的复合余因子余项；普通 BV 与单侧线性筛给出明确的常数 4 包络。本轮还在实际整数余因子系数上建立了完整的素因子层与奇偶参考测度。高 Ω 的中央相关、全 K_N^♯ 的所需单边上界、完整 Ratios 与整数强哥猜仍待证明。

## 24.1 参数、权重与本轮结论的范围

沿用前轮的固定中央权。下式中的 Ω 按重数计数，ω 只计不同素因子；H 是中央薄层的对数半宽，与原有的共同零点高度截断无关。所有隐含常数均明确保持对偶整数 N 的一致性。

```math
\begin{gathered}
L=\log N,\qquad B=\log L,\qquad t=16B,\qquad \delta=t/L,\qquad S=\mathfrak S(N),\\
H=CB^2,\qquad \varepsilon=H/L,\qquad
k_N=\lfloor B/3\rfloor,\qquad
\gamma_0=\frac{2-\log6}{3}>0,\\
0\le w_N\le1,\quad \operatorname{TV}(w_N)\le4,\quad
\operatorname{supp}w_N\subset[8N/27,19N/27],\\
\int w_N(p)\,dp=\kappa_NN,\qquad 5/27\le\kappa_N\le1/3.
\end{gathered}
```

记素数行集合为下式。中央支撑使 m 也位于 [8N/27,19N/27]，所以充分大时 m>1；互素条件自动传给 m 的每个因子。

```math
\begin{aligned}
\mathcal R_N&=\{(p,m):p+m=N,\ p\in\mathbb P,\ (p,N)=1\},\\
F_m(x)&=\sum_{\substack{d\mid m\\d\le\sqrt m\,N^{-x}}}\mu(d),\\
\mathfrak h_{N,\le k}(x)
&=\frac{L}{NS}\sum_{\substack{(p,m)\in\mathcal R_N\\\Omega(m)\le k}}
 w_N(p)\log p\,F_m(x),\\
\mathfrak h_{N,>k}&=\mathfrak h_N-\mathfrak h_{N,\le k}.
\end{aligned}
```

## 24.2 新的实际定理：低 Ω 中央测度在总变差意义下消失

```math
\boxed{
\int_{-\varepsilon}^{\varepsilon}
 |\mathfrak h_{N,\le k_N}(x)|\,dx
\ll_C B^4L^{-\gamma_0}+O_A(L^{-A})=o(1).
}
```

这不是固定层数的结论：k_N 随 N 趋于无穷。它也不是只控制有符号积分，而是控制该薄层上密度所定义的测度的总变差。证明在每一步保留 p 为真实素数，并保留共同等式 p+m=N。

第一步，m>1 的非零 Möbius 除数中，正号和负号各有 2^{ω(m)−1} 个。因此任意阈值部分和都满足以下逐项界；它无需 m 平方自由。

```math
\begin{aligned}
|F_m(x)|&\le2^{\omega(m)-1},\\
\int_{-\varepsilon}^{\varepsilon}|\mathfrak h_{N,\le k}(x)|\,dx
&\le\frac{2^kH}{NS}
 \sum_{\substack{(p,m)\in\mathcal R_N\\\Omega(m)\le k}}
 w_N(p)\log p,\\
2\varepsilon\sup_x|\mathfrak h_{N,\le k}(x)|
&\le\frac{2^kH}{NS}
 \sum_{\substack{(p,m)\in\mathcal R_N\\\Omega(m)\le k}}
 w_N(p)\log p.
\end{aligned}
```

第二步，对每个 m 唯一选取最大素因子 r=P⁺(m)，写 m=dr。即使 r²|m，这个选择仍唯一，且 Ω(d)=Ω(m)−1；没有额外的标记重数。去掉 r 必须为最大素因子的限制，只会扩大后续的非负计数。

```math
\Omega(m)\le k
\Longrightarrow
r\ge m^{1/k},\qquad
d\le m^{1-1/k}\le N^{1-1/k},\qquad
\Omega(d)\le k-1,\qquad (d,N)=1.
```

令 P_{N,d} 是 p=N−dr 与 r 同时为真素数的 w_N 加权计数。§23.3 的有限 Selberg 证明对所有 N,d 一致，而非仅对固定 d 成立：局部因子为 S·C(d)，权的绝对值不超过 1，有限 Euler 乘积给出的 G 下界也未引入依赖 Nd 的常数。因此可在 X=N/d≥N^{1/k} 趋于无穷的整个范围直接使用。所用 Selberg 权界可核对 [Green–Tao，§7，Lemmas 7.7–7.8](https://arxiv.org/pdf/math/0405581)。

```math
\begin{aligned}
C(d)&=\prod_{\substack{q\mid d\\q>2}}\frac{q-1}{q-2},\qquad C(1)=1,\\
P_{N,d}
&:=\sum_{\substack{r\in\mathbb P\\p=N-dr\in\mathbb P\\(p,N)=1}}w_N(p),\\
P_{N,d}
&\le
2^{14}\kappa_NS\,C(d)\frac{N/d}{\log^2(N/d)}
+4\sqrt{N/d}\left(1+\frac{\log(N/d)}4\right)^2.
\end{aligned}
```

代入逐项总变差界，并使用 log p≤L、log(N/d)≥L/k、Σ_{d≤D}d^{−1/2}≤2√D，得到对增长 k 仍有效的显式估计。此处 κ_N 的上下界均为原有固定权的性质。

```math
\begin{aligned}
D&=N^{1-1/k},\\
\int_{-\varepsilon}^{\varepsilon}|\mathfrak h_{N,\le k}(x)|\,dx
\le{}&
2^{k+14}\kappa_N\frac{Hk^2}{L}
\sum_{\substack{d\le D\\(d,N)=1\\\Omega(d)\le k-1}}\frac{C(d)}d\\
&+\frac{2^{k+3}HL}{S}
 \left(1+\frac L4\right)^2N^{-1/(2k)}.
\end{aligned}
```

第三步，使用与 Ω 相适配的 Euler–Rankin 估计。对固定 0<ρ<1，C(q^a)=C(q) 的全部幂次恰好产生下面的局部因子；不能把它误写成只计 ω 的一次因子。

```math
\begin{aligned}
\sum_{\substack{d\le D\\(d,N)=1\\\Omega(d)\le k-1}}\frac{C(d)}d
&\le
\rho^{-(k-1)}
\prod_{3\le q\le N}
 \left(1+\frac{C(q)\rho}{q-\rho}\right),\\
\log\left(1+\frac{C(q)\rho}{q-\rho}\right)
&=\frac{\rho}{q}+O_\rho(q^{-2}),\\
\sum_{\substack{d\le D\\(d,N)=1\\\Omega(d)\le k-1}}\frac{C(d)}d
&\ll_\rho \rho^{-(k-1)}L^\rho.
\end{aligned}
```

最后一行只用了 Σ_{q≤N}1/q=log log N+O(1)。这条 Mertens 公式及其由 Σ log q/q=log N+O(1) 得到的分部积分证明，见 [Rudnick 官方讲义，Theorems 2.1–2.2](https://www.math.tau.ac.il/~rudnick/courses/analytic%20number%20theory%202022/lecture_2.pdf)。

```math
\begin{aligned}
k=\lfloor\alpha B\rfloor,\quad \rho=\alpha
&\Longrightarrow
\text{主项}\ll_\alpha HB^2L^{-\gamma(\alpha)},\\
\gamma(\alpha)&=1-\alpha\left(1+\log\frac2\alpha\right).
\end{aligned}
```

取 α=1/3 后 γ(α)=γ₀>0；H=CB² 给出 B⁴L^{−γ₀}。筛余项的指数衰减足以压入任意固定负对数幂，由此完成本节定理。

```math
\frac{2^{k_N}HL^3}{S}N^{-1/(2k_N)}
\ll_C
B^2L^{3+(\log2)/3}
 \exp\!\left(-\frac{3L}{2B}\right)
=O_{A,C}(L^{-A}).
```

同一论证还给出 2ε·sup_x|𝔥_{N,≤k_N}(x)| 的相同上界。这里只声称带薄层宽度的界；不能由此宣称密度本身点态趋零，也不能再任意乘以 1/ε。

## 24.3 对 Ratios 测试的直接推论

```math
\begin{aligned}
\left|\int_{-\varepsilon}^{\varepsilon}
 \psi_N(x)\mathfrak h_{N,\le k_N}(x)\,dx\right|
&\ll_C\|\psi_N\|_\infty
 \left(B^4L^{-\gamma_0}+O_A(L^{-A})\right),\\
\left|\int_{-\varepsilon}^{\varepsilon}
 e^{zx}\mathfrak h_{N,\le k_N}(x)\,dx\right|
&\ll_C e^{\varepsilon|\Re z|}
 \left(B^4L^{-\gamma_0}+O_A(L^{-A})\right).
\end{aligned}
```

因此，只要 ε|Re z| 有界，低 Ω 部分对这些复 Laplace 投影就一致为 o(1)，这里不需要限制 Im z。这个结论使用的是已经得到的总变差控制；对尚未控制的高 Ω 部分，不能同样仅凭薄层窄就作删除。

## 24.4 中央帽形身份与真正剩余的高 Ω 量

下面把中央剩余量写成明确的近对角相关。定义截断线性函数 c_H。利用 Σ_{d|m}μ(d)=0，逐项积分给出精确等式。

```math
\begin{aligned}
c_H(u)&=\max(-H,\min(H,u)),\\
R_H(m)&=\sum_{d\mid m}\mu(d)\,
 c_H\!\left(\frac12\log m-\log d\right),\\
\int_{-\varepsilon}^{\varepsilon}\mathfrak h_N(x)\,dx
&=\frac1{NS}\sum_{(p,m)\in\mathcal R_N}
 w_N(p)\log p\,R_H(m).
\end{aligned}
```

```math
\begin{aligned}
a_m&=\sqrt m\,e^{-H},\qquad b_m=\sqrt m\,e^H,\\
R_H(m)
&=2H\sum_{\substack{d\mid m\\d\le a_m}}\mu(d)
+\sum_{\substack{d\mid m\\a_m<d\le b_m}}
 \mu(d)\log\frac{b_m}{d},\\
\mathcal B_N(H)
&=\sum_{\substack{p+de=N\\p\in\mathbb P,\ (p,N)=1\\
 e^{-2H}\le e/d<e^{2H}}}
 w_N(p)\log p\,\mu(d)
 \left(H+\frac12\log\frac ed\right),\\
\int_{-\varepsilon}^{\varepsilon}\mathfrak h_N(x)\,dx
&=2\varepsilon\mathfrak h_N(\varepsilon)+\frac{\mathcal B_N(H)}{NS}.
\end{aligned}
```

边界约定已经核对：d=a_m 归入第一项，因此帽形和在 e/d=e^{2H} 处严格排除；d=b_m 的帽形权为零，包含它不改变等式。所有公式都对非平方自由 m 成立。若以旧 T_N(s) 表示阈值 √m·N^{−s} 以上的对数正部，则符号方向是下式。它说明帽形身份只是旧量两个截点之差，不能把这个重写本身当作新抵消。

```math
\sum_{(p,m)\in\mathcal R_N}w_N(p)\log p\,R_H(m)
=T_N(-\varepsilon)-T_N(\varepsilon).
```

取 C 足够大，使前轮正分支估计能在 x=ε 使用。若要求 O(L^{−A})，应相应取 C≥C_A，而不是对任意固定 C 同时宣称任意对数节省。由 §24.2 的逐项界，低 Ω 部分在中央积分、帽形和及 2ε 边界项中都可删去，误差为 o(1)。故剩余的有符号中央质量问题可以准确写成下式。

```math
\begin{aligned}
\mathcal B_N^{>k_N}(H)
&=\sum_{\substack{p+de=N\\p\in\mathbb P,\ (p,N)=1\\
 e^{-2H}\le e/d<e^{2H}\\\Omega(de)>k_N}}
 w_N(p)\log p\,\mu(d)
 \left(H+\frac12\log\frac ed\right),\\
\int_{-\varepsilon}^{\varepsilon}\mathfrak h_N(x)\,dx
&=\frac{\mathcal B_N^{>k_N}(H)}{NS}+o(1).
\end{aligned}
```

本轮尚未证明 𝓑_N^{>k_N}(H)=o(NS)。为同时记录一般测试投影，定义高 Ω 的累计截断曲线。

```math
\mathcal C_N^{>k_N}(s)=
\sum_{\substack{(p,m)\in\mathcal R_N\\\Omega(m)>k_N}}
w_N(p)\log p
\sum_{\substack{d\mid m\\a_m<d\le\sqrt m\,e^s}}\mu(d),
\qquad -H\le s\le H.
```

```math
\begin{aligned}
\mathcal B_N^{>k_N}(H)
&=\int_{-H}^{H}\mathcal C_N^{>k_N}(s)\,ds,\\
\int_{-\varepsilon}^{\varepsilon}
 \psi_N(x)\mathfrak h_N(x)\,dx
&=\frac1{NS}\int_{-H}^{H}
 \psi_N(-s/L)\mathcal C_N^{>k_N}(s)\,ds+o(1),
\qquad \|\psi_N\|_\infty=O(1).
\end{aligned}
```

后一式包括已控制的常数边界项：其绝对值至多 2ε·||ψ_N||∞·|𝔥_{N,>k_N}(ε)|，由正分支界与 §24.2 的带宽点值界为 o(1)。对于 ψ_N(x)=e^{zx}，可以把帽形权替换为下面的解析核；z=0 取连续延拓。

```math
K_{z,H}(d,e)=
\begin{cases}
\dfrac Lz\left[
 \exp\!\left(\dfrac z{2L}\log\dfrac ed\right)-e^{-zH/L}
 \right],&z\ne0,\\[6pt]
H+\dfrac12\log\dfrac ed,&z=0.
\end{cases}
```

控制 ∫𝓒(s)ds 只解决有符号质量。若要控制所有一致有界测试，一个更强的充分条件是 ∫|𝓒(s)|ds=o(NS)。高 Ω 部分目前没有这个绝对估计，不能用 e^{zx}−1 在小区间上较小来跳过它。

## 24.5 反射和双边界核：剩余中央量的精确结构

对每个 m>1 配对 d 与 e=m/d，可得全体整数上的反射身份。对角 d=e 的权为零，不需要另加修正。

```math
R_H(m)=
\sum_{\substack{de=m\\d<e}}
(\mu(d)-\mu(e))
\min\!\left(H,\frac12\log\frac ed\right).
```

若 m 平方自由，则 μ(e)=μ(m)μ(d)。因此 μ(m)=+1 的平方自由整数，其有符号中央质量逐项为零。这是有符号积分的精确抵消；对一般测试函数不能直接宣称其总变差也为零。非平方自由时，正确的中心移位由 rad(m) 决定，不能把 μ(m)=0 代入平方自由反射式。

```math
\begin{gathered}
\mu^2(m)=1,\quad \mu(m)=1\quad\Longrightarrow\quad R_H(m)=0,\\
r=\operatorname{rad}(m),\qquad
\eta_m=\frac{\log(m/r)}{2L}
\quad\Longrightarrow\quad
F_m(x)=F_r(x-\eta_m).
\end{gathered}
```

还可在每个含有两个不同素因子的 m 上严格消去截断函数的常数和线性部分。设 q^a∥m、r^b∥m、q≠r，并把它们的完整幂次从 m 中移出。以下核是两个区间指示函数的卷积。

```math
\begin{aligned}
n&=\frac{m}{q^ar^b},\qquad
\alpha=\log q,\quad\beta=\log r,\quad
v_d=\frac12\log m-\log d,\\
K_{\alpha,\beta}(u)
&=(\mathbf1_{[0,\alpha]}*\mathbf1_{[0,\beta]})(u)\\
&=\max(0,\min(\alpha,\beta,u,\alpha+\beta-u)),\\
R_H(m)
&=\sum_{d\mid n}\mu(d)
 \bigl[K_{\alpha,\beta}(v_d+H)-K_{\alpha,\beta}(v_d-H)\bigr].
\end{aligned}
```

证明是 c_H(v)=(v+H)_+−(v−H)_+−H 的二阶有限差分：四个 Möbius 系数为 μ(d)、−μ(d)、−μ(d)、μ(d)。核支撑使剩余除数只能落在下面两个边界窗口；各窗口的对数宽度为 log(qr)，核高度至多 min(log q,log r)。若 q,r 很大，这些窗口也会变宽，本节不把它们一概称为窄窗口。

```math
\frac{\sqrt m\,e^H}{qr}\le d\le\sqrt m\,e^H,
\qquad
\frac{\sqrt m\,e^{-H}}{qr}\le d\le\sqrt m\,e^{-H}.
```

这个身份尚未估计两个边界窗口在 p=N−m 为素数条件下的有符号和。剩余奇数平方自由层也没有统一符号：若 m 有 2j+1 个不同素因子，且至多 j 个素因子组成的全部除数都小于 √m e^{−H}，则互补除数都大于 √m e^H，因而有下式。

```math
\begin{aligned}
F_m(x)&=\sum_{\ell=0}^{j}(-1)^\ell{2j+1\choose\ell}
=(-1)^j{2j\choose j}\qquad(|x|\le\varepsilon),\\
R_H(m)&=2H(-1)^j{2j\choose j}.
\end{aligned}
```

三个平衡素因子给 −4H，五个给 +12H，七个给 −40H。这是除数结构的逐项计算；没有据此假定这些 m 出现在真实素数行中的频率。结合 §24.2，可以删除可增长的低 Ω 层，但高 Ω 的两种符号及非平方自由部分仍需相关估计。

## 24.6 实际余因子系数的素因子层极限

接下来分析临界尺度 u=δlog d。这里处理的是整数 d 上的实际系数，包括 (d,N)=1、局部因子与全部素数幂；暂不把它等同于带 Λ(c)Λ(N−dc) 的实际相关。令 δ_x 表示 x 处的 Dirac 质量，并记 ε_N^*=δ(1+B)。

```math
\begin{aligned}
F_\delta(d)&=\prod_{q\mid d}(1-q^{-\delta}),\qquad F_\delta(1)=1,\\
a(d)&=\mathbf1_{(d,N)=1}F_\delta(d)C(d),\qquad a(1)=1,\\
\epsilon_N^*&=\delta(1+B),\\
b(u)&=\frac{1-e^{-u}}u\ (u>0),\qquad b(0)=1,\\
\lambda(du)&=b(u)\,du,\qquad
I(v)=\int_0^v b(u)\,du,\\
\mu_{j,N,\delta}
&=\sum_{\omega(d)=j}\frac{a(d)}d\,\delta_{\delta\log d},\\
I_j(v)&=\frac1{j!}
\int_{\substack{u_1,\ldots,u_j\ge0\\u_1+\cdots+u_j\le v}}
 \prod_{\ell=1}^{j}b(u_\ell)\,du_1\cdots du_j\quad(j\ge1),\\
I_0(v)&=1.
\end{aligned}
```

对固定 V、固定 j≥1，实际第 j 层具有如下累计误差。更一般地，以 ξ 标记不同素因子数，得到对任意固定复参数紧集都一致的生成测度结论。

```math
\boxed{
\mu_{j,N,\delta}([0,v])
=I_j(v)+O_{V,j}(\epsilon_N^*v^{j-1}),
\qquad 0\le v\le V.
}
```

```math
\begin{aligned}
Z_\xi(v)
&=\sum_{d\le e^{v/\delta}}\xi^{\omega(d)}\frac{a(d)}d,\\
\mathcal E_\xi(v)
&=\left(\exp_*(\xi\lambda)\right)([0,v])
=\sum_{j\ge0}\xi^jI_j(v),\\
Z_\xi(v)
&=\mathcal E_\xi(v)
+O_R\!\left(\epsilon_N^*e^{RI(v)}\right)
=\mathcal E_\xi(v)
+O_R\!\left(\epsilon_N^*(1+v)^R\right),
\qquad |\xi|\le R,\ v\ge0.
\end{aligned}
```

其中 exp_* 表示卷积指数。对 ξ=±1，极限测度和累计函数有精确闭式；特别要保留 d=1 的单位原子。

```math
\begin{gathered}
\exp_*(\lambda)=\delta_0+du,\qquad
\exp_*(-\lambda)=\delta_0-e^{-u}\,du,\\
\sum_{d\le e^{v/\delta}}\frac{a(d)}d
=1+v+O\!\left(\epsilon_N^*(1+v)\right),\\
\sum_{d\le e^{v/\delta}}(-1)^{\omega(d)}\frac{a(d)}d
=e^{-v}+O\!\left(\epsilon_N^*(1+v)\right).
\end{gathered}
```

本节新增的是层分解与带符号生成测度。上一轮 Q(D)=h_N(δ)(1+δlog D)/S 加更精细误差的总质量校准继续保留；本节较粗的 1+v 公式不替代、也不改善那个常数项结果。

## 24.7 层极限的证明：Mertens、幂次和重复素数均有预算

先令 ν_δ=δΣ_q(log q/q)δ_{δlog q}。Mertens 第一式给出 ν_δ([0,u])=u+O(δ)，包括 u<δlog2 的小区间。b(u) 非负递减，b(0)=1，故 Stieltjes 分部积分得到对全部 v≥0 一致的素数层估计。所需的 Mertens 输入是 [Rudnick，Theorem 2.1](https://www.math.tau.ac.il/~rudnick/courses/analytic%20number%20theory%202022/lecture_2.pdf)。

```math
\sup_{v\ge0}\left|
\sum_{q\le e^{v/\delta}}\frac{1-q^{-\delta}}q-I(v)
\right|\ll\delta.
```

对允许的奇素数 q，定义包含其全部幂次的单素数测度。其一次幂局部修正和高幂总质量都由同一个可和级数控制；删去 q|N 的损失则在 q=L 处分拆，得到对 N 一致的 ε_N^* 预算。

```math
\begin{aligned}
c_\delta(q)&=(1-q^{-\delta})\frac{q-1}{q-2},\\
\mathfrak q_q
&=c_\delta(q)\sum_{\nu\ge1}q^{-\nu}\delta_{\nu\delta\log q},
\qquad
A_*=\sum_{q\nmid N}\mathfrak q_q,\quad A_v=A_*([0,v]),\\
\sum_{q>2}\frac{1-q^{-\delta}}{q(q-2)}
&\ll\delta,\\
\sum_{q\mid N}\frac{1-q^{-\delta}}q
&\le\delta\sum_{q\mid N}\frac{\log q}{q}
\ll\delta(1+B).
\end{aligned}
```

```math
\begin{gathered}
\sup_{v\ge0}|A_v-I(v)|\ll\epsilon_N^*,\qquad
A_v\le I(v)+O(\delta),\qquad A_v\ll v,\\
\sum_{\substack{q\mid N\\q>L}}\frac{\log q}{q}
\le \frac1L\sum_{q\mid N}\log q\le1.
\end{gathered}
```

这里的 A_v≪v 也对 v 很小成立：若 e^{v/δ}<3 则 A_v=0，否则用 δΣ_{3≤q≤e^{v/δ}}log q/(q−2)≪v。删去 q|N 只减小正质量，因此上界 A_v≤I(v)+O(δ) 不损失一个随 N 增长的指数。

唯一分解给出精确的测度 Euler 乘积。把它与 exp_*(ξA_*) 比较时，唯一新增的是同一素数被重复选择的碰撞项，并非对素数作任何独立性假设。

```math
\begin{aligned}
\sum_{j\ge0}\xi^j\mu_{j,N,\delta}
&=\mathop{*}_{q\nmid N}(\delta_0+\xi\mathfrak q_q),\\
C_2(v)&=\sum_{q\nmid N}(\mathfrak q_q*\mathfrak q_q)([0,v])
\ll\min(\delta^2,\delta v),\\
0\le \frac{A_*^{*j}([0,v])}{j!}-\mu_{j,N,\delta}([0,v])
&\le\frac{C_2(v)A_v^{j-2}}{2(j-2)!}\qquad(j\ge2).
\end{aligned}
```

碰撞界来自 𝔮_q 的总质量 (1−q^{−δ})/(q−2)≪δ log q/(q−2)：其平方之和为 O(δ²)，其最大值乘 A_v 则给 O(δv)。若有符号测度 ρ 的累计函数绝对值至多 D，τ 非负，则 |(ρ*τ)([0,v])|≤Dτ([0,v])。卷积幂的望远镜分解因此给出下式。

```math
\begin{aligned}
M(v)&=\max(A_v,I(v)),\\
\left|A_*^{*j}([0,v])-\lambda^{*j}([0,v])\right|
&\le j\sup_{x\ge0}|A_x-I(x)|\,M(v)^{j-1},\\
M(v)&\le I(v)+O(\delta),\qquad M(v)\ll v.
\end{aligned}
```

乘 |ξ|^j/j! 求和即得 §24.6 的复参数估计。因为 I(v)≤1+log_+v，增长窗口的误差只带 (1+v)^R，而非 e^{Cv}。卷积指数在每个紧区间的总变差意义下绝对收敛；其 Laplace 变换可直接计算为下式，从而得到 ξ=±1 的闭式。

```math
\begin{aligned}
b(u)&=\int_0^1e^{-ru}\,dr,\\
\widehat\lambda(s)
&=\int_0^\infty e^{-su}b(u)\,du
=\log\frac{s+1}{s}\qquad(s>0),\\
\widehat{\exp_*(\xi\lambda)}(s)
&=\exp\!\left(\xi\log\frac{s+1}{s}\right).
\end{aligned}
```

小窗口中，把上面的级数从 j=2 起求和，比两个粗总质量式相减更精细。它给出实际多素因子质量的二阶起点，以及纯素数幂必须另留 O(δ) 的原因。

```math
\begin{aligned}
\sum_{\substack{d\le e^{v/\delta}\\\omega(d)\ge2}}\frac{a(d)}d
&=v-I(v)+O_V(\epsilon_N^*v)
\ll_V v^2,\qquad 0\le v\le V,\\
v-I(v)&=\frac{v^2}{4}-\frac{v^3}{18}+O(v^4),\\
\sum_{\substack{d\le e^{v/\delta}\\d\ {\rm composite}}}\frac{a(d)}d
&\ll_V v^2+\delta,\\
I_j(v)&=\frac{v^j}{(j!)^2}+O_j(v^{j+1}).
\end{aligned}
```

其中完全一致的 O(v²) 上界来自正性：多素因子质量≤e^{A_v}−1−A_v。全部非平方自由整数的系数质量为 O(δ(1+v))；因此固定 Ω 层与固定 ω 层有相同极限。若标记整个 Ω 生成族，则复参数统一范围应取 |ξ|≤R<3。ξ=±1 仍可用，但不能把 Ω 版本无条件推广到任意固定复参数：当 3∤N、ξ=3 时，纯 3 幂已给出 2v+o(1) 的额外质量。ω 版本没有这个限制。

## 24.8 实际整数余因子上的非负奇偶参考族

令 0≤g≤2κ_N；g 在本节只是参考参数，不预设它等于实际 g_N^prime。下面的函数在偶数 ω 层取值 g，在奇数 ω 层取值 2κ_N−g，故非负，并在 d=1 精确取值 g。

```math
\begin{aligned}
M_{g,N}(d)&=\kappa_N+(g-\kappa_N)(-1)^{\omega(d)},\\
M_{g,N}(1)&=g,\\
\nu_{g,N}^{\rm ref}
&=g\delta_0+\bigl[\kappa_N+(\kappa_N-g)e^{-u}\bigr]\,du.
\end{aligned}
```

```math
\sum_{2\le d\le e^{v/\delta}}\frac{a(d)M_{g,N}(d)}d
=\kappa_Nv+(\kappa_N-g)(1-e^{-v})
+O\!\left(\kappa_N\epsilon_N^*(1+v)\right).
```

即使 κ_N 不收敛，上一行的有限 N 误差陈述仍有效；ν_{g,N}^{ref} 是对应的主测度。若要保留 §23 的精确 h_N(δ)/S 校准，使用下面的恒等式，把旧 Q(D) 精细式原样代入，只有带符号部分使用本轮新估计。

```math
\begin{aligned}
Q(D)&=\sum_{d\le D}\frac{a(d)}d,\\
\sum_{2\le d\le e^{v/\delta}}\frac{a(d)M_{g,N}(d)}d
&=\kappa_N\bigl[Q(e^{v/\delta})-1\bigr]
 +(g-\kappa_N)\bigl[Z_{-1}(v)-1\bigr],\\
\operatorname*{Res}_{s=1}\sum_{d\ge1}\frac{a(d)}{d^s}
&=\delta\,\frac{h_N(\delta)}S.
\end{aligned}
```

乘以 f_t(u)=1−e^{u−t}，对累计误差作分部积分。对 0≤v≤t，得到与上一轮自然余因子模型完全相同的主响应，但现在是在实际整数 d、实际互素条件和实际局部系数上实现它。

```math
K_g^{\rm cof,ref}(v,t):=
\frac1t\sum_{2\le d\le e^{v/\delta}}
\frac{a(d)M_{g,N}(d)}d(1-e^{\delta\log d-t}),
\qquad 0\le v\le t.
```

```math
\begin{aligned}
&\sum_{2\le d\le e^{v/\delta}}
 \frac{a(d)M_{g,N}(d)}d(1-e^{\delta\log d-t})\\
&\quad=\kappa_N\bigl[v-e^{-t}(e^v-1)\bigr]\\
&\qquad\quad+(\kappa_N-g)\bigl[1-e^{-v}-ve^{-t}\bigr]
+O\!\left(\kappa_N\epsilon_N^*(1+v)\right).
\end{aligned}
```

在 v=t、即 d≤N 时，端点 f_t(t)=0 使误差为 O(κ_Ntε_N^*)。精确加回 d=1 的质量后，有下式。tε_N^*≍B³/L 趋于零，因此这个参考构造的误差小于所研究的固定负幂 t 精度。

```math
\begin{aligned}
&\sum_{d\le N}\frac{a(d)M_{g,N}(d)}d(1-e^{\delta\log d-t})\\
&\qquad=t\bigl[\kappa_N+(g-\kappa_N)e^{-t}\bigr]
+O(\kappa_Nt\epsilon_N^*),\\
&\text{排除 }d=1\text{ 时精确减去 }g(1-e^{-t}).
\end{aligned}
```

这一结果是余因子参考测度的算术实现。它没有实现 Λ(c)Λ(N−dc) 的平均值，没有构造共同 N 下的实际素数对系统，也不构成 Goldbach 反例。它的用途是检验哪些仅依赖余因子系数及奇偶分层的校准仍容纳 g=0。

## 24.9 临界余因子窗口：真正的 N=p+qr 层

现在重新放回实际 Λ(c)Λ(N−dc) 条件。固定 v₀>0，令 0<v≤v₀、D_v=e^{v/δ}=N^{v/t}。K_N(D_v) 是 §22–23 的非负长标记块对 2≤d≤D_v 的限制。

```math
\begin{aligned}
K_N(D_v)
={}&\frac1\delta
\sum_{\substack{2\le d\le D_v\\(d,N)=1}}F_\delta(d)
\sum_{\substack{c>N^{5/16}\\(c,N)=1\\N-dc\ge2}}
\Lambda(c)\Lambda(N-dc)w_N(N-dc)
\frac{1-c^{-\delta}}{\log(dc)},\\
\mathcal T_N(v)
:={}&\frac1\delta
\sum_{\substack{q\le D_v\\q\in\mathbb P,\ q\nmid N}}
(1-q^{-\delta})
\sum_{\substack{p,r\in\mathbb P\\p+qr=N\\(r,N)=1}}
w_N(p)\frac{\log r\,\log p}{\log(qr)}
(1-r^{-\delta}).
\end{aligned}
```

在中央支撑和有界 v 下，r≥(8/27)N/D_v=N^{1−o(1)}，所以原有 c>N^{5/16} 截断自动满足，且最终 r>q。该窗口中小素因子 q 的角色唯一，不需要额外的交换因子 2。𝓣_N(v) 正好是 d 为素数、两个 Mangoldt 变量都为真素数的实际子块。

```math
\boxed{
0\le K_N(D_v)-\mathcal T_N(v)
\ll_{v_0}
\frac{NS}{t}(v^2+\delta)
+\frac{D_v\sqrt N}{\delta}.
}
```

复合 d 的估计使用 §24.7 的实际正系数质量及下一节的统一素对上界。两个 Mangoldt 变量的真素数幂可以直接删除，且预算比上一轮的粗界再少一个 L：

```math
\begin{gathered}
\sum_{\substack{n\le X\\n=\ell^a,\ a\ge2}}\Lambda(n)\ll\sqrt X,\\
\Lambda(c)/\log(dc)\le1,\qquad
\Lambda(N-dc)/\log(dc)\ll1\quad\text{在中央支撑上},\\
E_{\rm pp}\ll\frac1\delta
 \sum_{d\le D_v}\left(\sqrt N+\sqrt{N/d}\right)
\ll\frac{D_v\sqrt N}{\delta}
=\frac{LD_v\sqrt N}{t}.
\end{gathered}
```

第一行由 Chebyshev 的 θ(X)≪X 求和即可：平方项为 O(√X)，三次及更高幂的总量也被 O(√X) 吸收。删去 p 的真素数幂时，c↦N−dc 是单射；删去 c 的真素数幂时直接使用其加权总量。所有原权非负，所以上述差也确实非负。

若只保留小 v 的一阶量，可以把指数权和相近对数之比也显式展开。定义没有指数权的三素数和 𝓙_N(v)：

```math
\begin{aligned}
\mathcal J_N(v)
&=\sum_{\substack{p,q,r\in\mathbb P\\p+qr=N\\q\le e^{v/\delta}\\(qr,N)=1}}
w_N(p)(\log q)(\log r),\\
K_N(D_v)
&=\mathcal J_N(v)
+O_{v_0}\!\left(\frac{NS}{t}(v^2+\delta)\right)
+O\!\left(\frac{LD_v\sqrt N}{t}\right).
\end{aligned}
```

逐项使用 (1−q^{−δ})/(δlog q)=1+O(v)、r^{−δ}≪e^{−t+v}、log p/log(qr)=1+O(1/L)，并用 𝓙_N(v)≪(NS/t)(v+δ)，即可得到这一式。O(δ) 不能在任意下降的 v=v_N 中直接删除，因为 F_δ(q²)=1−q^{−δ} 只有一份 O(δ) 抑制。若 v≥√δ，或先令 N→∞ 再令 v↓0，才可把该误差简写为 O(v²NS/t)。有界 v 下的真素数幂误差远小于 δNS/t。

## 24.10 普通 BV 加单侧线性筛：常数 4 的完整来源

令 d≤D_v、(d,N)=1，保留 r 的 Λ 权，筛另一个线性式 N−dr。写 x_d=N/d，W_N(u)=w_N(Nu)，并定义 a_d(n)=Λ(n)W_N(1−n/x_d)。这样使用 BV 的长度是 N/d，累计误差自带 1/d；无需把每个 d 的误差粗暴相加成 D_v 倍。

```math
\begin{aligned}
H_{N,d}&=
\sum_{\substack{r\in\mathbb P\\N-dr\in\mathbb P}}
(\log r)\,w_N(N-dr),\\
\sum_{\substack{n\\m\mid N-dn}}a_d(n)
&=\frac{\kappa_Nx_d}{\varphi(m)}+R_d(m)
\quad\left(m\text{ 平方自由},\ (m,Nd)=1\right),\\
|R_d(m)|
&\ll
\max_{y\le x_d}\max_{(a,m)=1}
 \left|\psi(y;m,a)-\frac y{\varphi(m)}\right|.
\end{aligned}
```

这里 N·d^{-1} 模 m 是可逆剩余类，w_N 的统一有界变差允许分部求和。取 Q_d=√x_d/(log x_d)^{B_A}，普通 BV 对 max_y、max_a 的版本给出任意固定对数节省。依据见 [Montgomery–Vaughan 作者版，Theorem 20.2，印刷页 194](https://personal.science.psu.edu/rcv4/571s25/montgomery-vaughanII.pdf)。

```math
\sum_{m\le Q_d}|R_d(m)|\ll_A x_d(\log x_d)^{-A}.
```

筛密度在 ℓ∤Nd 时为 1/(ℓ−1)，在 ℓ|Nd 时为 0。需要使用乘积形式的一维筛条件：删除例外素数只减小逆乘积，故常数对 N,d 一致。不能对这些随 N 变化的例外素数错误地宣称逐点 g_d(ℓ)=1/ℓ+O(ℓ^{−2}) 仍一致成立。

```math
\begin{aligned}
g_d(\ell)&=
\begin{cases}
1/(\ell-1),&\ell\nmid Nd,\\
0,&\ell\mid Nd,
\end{cases}\\
\prod_{u\le\ell<z}(1-g_d(\ell))^{-1}
&\le\frac{\log z}{\log u}
 \left(1+O\!\left(\frac1{\log u}\right)\right),\\
V_d(z)
&=\prod_{\substack{\ell<z\\\ell\nmid Nd}}
 \left(1-\frac1{\ell-1}\right)
\le(1+o(1))\frac{e^{-\gamma}S\,C(d)}{\log z}.
\end{aligned}
```

最后一行只需上界：未纳入截断的 Nd 的大素因子，只会增大右侧完整奇异级数。取 z_d=Q_d^{1/2}，则筛参数 s=2，F(2)=e^γ。所有目标素数 p 都在中央支撑上，满足 p>z_d；上界筛允许剩余集合还有合数。线性筛的乘积假设、定理和函数值分别见同一作者版 (21.26)、Theorem 21.9、(21.64)。

```math
\begin{aligned}
\log z_d&=\frac14\log x_d-\frac{B_A}{2}\log\log x_d,\\
H_{N,d}
&\le
(4+o(1))
\frac{\kappa_NNS\,C(d)}{d\log(N/d)}
+O_A\!\left(\frac{N}{d(\log(N/d))^A}\right).
\end{aligned}
```

该式对 d≤D_v=N^{o(1)} 一致。序列 a_d 包含 r 的素数幂只会扩大上界；原 K 中的素数幂则已在 §24.9 单独扣算。由 κ_N≥5/27、S≥1，可进一步得到 H_{N,d}≪NS·C(d)/(dL)，用于前节的统一小窗口分解。

## 24.11 全窗口、复合余因子与每一实际层的增强包络

统一单侧筛可以施加于任意 d 子集。设 E⊂{2,…,⌊D_v⌋}，K_E^{(1,1)} 表示两个 Mangoldt 变量均为真素数的 E 子块，M_E 是实际局部系数质量。用 log p/log(dc)=1+O(1/L)、1−c^{−δ}≤1，可保留以下有限 N 形式。

```math
\begin{aligned}
M_E&=\sum_{d\in E}\frac{a(d)}d,\qquad L_*=\log(N/D_v)=L(1-v/t),\\
\frac{tK_E^{(1,1)}}{\kappa_NNS}
&\le(4+\eta_N)
 \sum_{d\in E}\frac{a(d)}{d(1-\log d/L)}
+C_A\frac{L}{L_*^A}M_E\\
&\le\left[
 \frac{4+\eta_N}{1-v/t}
 +C_A L^{1-A}(1-v/t)^{-A}
 \right]M_E,
\qquad \eta_N\longrightarrow0.
\end{aligned}
```

这里 BV 余项按 ΣF_δ(d)/d 累计，而该和不超过 M_E。上式常数对有界 v 一致；真素数幂的归一化误差为 O(LD_v/√N)。

```math
\begin{aligned}
\sum_{2\le d\le D_v}\frac{a(d)}d
&=v+O\!\left(\epsilon_N^*(1+v)\right),\\
\sum_{\substack{q\le D_v\\q\in\mathbb P}}\frac{a(q)}q
&=I(v)+O(\epsilon_N^*),\\
\sum_{\substack{d\le D_v\\d\ {\rm composite}}}\frac{a(d)}d
&=v-I(v)+O\!\left(\epsilon_N^*(2+v)\right).
\end{aligned}
```

因此，对每个固定 v>0，得到针对真实相关的三个明确上界。κ_N 随 N 的变化保留在归一化中。

```math
\boxed{\begin{aligned}
\frac{t\,\mathcal T_N(v)}{\kappa_NNS}
&\le4I(v)+o(1),\\
0\le\frac{t\,[K_N(D_v)-\mathcal T_N(v)]}{\kappa_NNS}
&\le4[v-I(v)]+o(1),\\
\frac{tK_N(D_v)}{\kappa_NNS}
&\le4v+o(1).
\end{aligned}}
```

复合余因子的上界首项常数也被算清：先 N→∞、再 v↓0 时，其归一化上界是 v²+O(v³)。若让 v=v_N 下降，要保留质量与素数幂误差，至少需这些误差为 o(v_N²) 才能读取该首系数。

```math
\begin{aligned}
I(v)&=v-\frac{v^2}{4}+\frac{v^3}{18}-\frac{v^4}{96}+O(v^5),\\
4[v-I(v)]&=v^2-\frac{2v^3}{9}+\frac{v^4}{24}+O(v^5).
\end{aligned}
```

对固定 j，令 𝓣_{j,N}(v) 是 d 平方自由、ω(d)=j 且两个 Mangoldt 变量均为真素数的实际子块。其条件仍是共同等式 N=p+r q₁⋯q_j；套用同一子集上界和 §24.6 的层质量，得到

```math
\frac{t\,\mathcal T_{j,N}(v)}{\kappa_NNS}
\le4I_j(v)+o(1)\qquad(j,v\text{ 固定}).
```

也可保留前 M 个真实层：其余平方自由层由正 Euler 级数尾控制，非平方自由系数另给 O(δ)。若 B_v=Σ_{q≤D_v,q∤N}(1−q^{−δ})/(q−2)≤v+O(δ)，则

```math
0\le K_N(D_v)-\sum_{j=1}^{M}\mathcal T_{j,N}(v)
\ll_{v_0}
\frac{NS}{t}e^{B_v}
 \left(\delta+\frac{B_v^{M+1}}{(M+1)!}\right)
+\frac{D_v\sqrt N}{\delta}.
```

## 24.12 这些包络留下的具体缺口

本次常数 4 是普通 BV 加本节单侧线性筛得到的常数，不声称它是实际三素数问题的最优常数。g=0 参考族在固定小窗口的响应如下：

```math
\begin{aligned}
tK_{0}^{\rm cof,ref}(v,t)
&=\kappa_N\bigl[v+1-e^{-v}\bigr]+o(1),\\
&=2\kappa_Nv-\frac{\kappa_Nv^2}{2}
 +O(v^3)+o(1).
\end{aligned}
```

其奇数 ω 层归一化质量为 2I_j(v)，偶数层为 0，均位于本轮实际上界 4I_j(v) 的包络之内。故这些层上界尚未排除此参考响应。这里也不能反过来声称某个窗口若优于 2κ_Nv，就已经推出实际 g_N^prime>0：实际 g_N^prime 与这些参考窗口响应的对应尚未证明，而且其余窗口仍参与全局 K_N^♯。

文献输入也已核对。Ramaré 的 [On Bombieri’s asymptotic sieve，§8.3、Corollary 32](https://ramare-olivier.github.io/Maths/V12BombieriSieve.pdf) 处理 Goldbach 混合 Λ 与 Λ*Λ 权，其渐近依赖该文 H10 的近满水平分布假设。不能把那一条件性结果当成普通 BV 已提供了本节 p+qr 窗口的渐近。本轮证明只使用已明确写出的普通 BV、有限 Selberg／线性筛和 Mertens 输入。

最终充分目标继续沿用 §23 的全局非负剩余块；本轮局部进展没有改变这条尚待证明的方向性要求。

```math
\begin{gathered}
r_N=\kappa_N\frac{h_N(\delta)}S,\qquad
K_N^\sharp=K_N-K_N\!\left(e^{L/t^3}\right),\\
g_N^{\rm prime}
=r_N\left(\frac{11t}{16}+1-e^{-5t/16}\right)
-\frac{tK_N^\sharp}{NS}+O(t^{-2}),\\
\boxed{
\frac{K_N^\sharp}{NS}
\le\frac{11}{16}r_N+\frac{r_N-1/12}{t}
}
\quad\text{仍未证明}.
\end{gathered}
```

本轮完成的实际消去是低 Ω 中央总变差，以及临界余因子窗口内的复合层预算；实际三素数层获得了统一常数包络。接下来应直接处理 Ω(de)>k_N 的近对角 Möbius—素数相关／其测试投影，或建立能够进入全 K_N^♯ 的实际素数相关缺额。余因子参考族与完整素数相关之间的边界继续保留，完整 Ratios 和整数强哥猜的状态仍为未证明。

## 24.13 本轮核验记录

低 Ω 总变差估计已作独立交叉审核：最大素因子选择唯一，重复素因子允许，(d,N)=1 自动保留，逐 d 筛常数在成长范围内统一，Euler 生成函数使用 Ω 的正确局部因子，筛余项对成长 k 仍可任意对数节省。余因子层的累计误差、碰撞项、纯素数幂、复参数交换级数，以及实际三素数筛的 BV 长度与常数均逐项核对。上述核验属于数学推导与来源审核，不是 Lean 或其他形式化证明。
