# 第三轮：平方根附近的截断、交叉项消去与二次长尾

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


续推日期：2026 年 11 月 26 日。本轮完成三项新的估计：原长项中一整段除子范围的消去、双短截断的共同主项，以及单位部分的短长交叉项。最终未控项是一条有限的双长 Möbius 相关。另给出反射筛选反例，说明现有线性分布界和短矩信息本身不足以推出所需下界。所有“已证明”均指下列数学推导及独立核查，不主张文献首创；强哥猜和所需二次下界仍未证明。

## 1. 先把原长项中的一整段算掉

```math
D_0=\lfloor N^{1/3}\rfloor,\qquad
D_*=\left\lfloor\frac{\sqrt N}{(\log N)^{20}}\right\rfloor.
```

对充分大的 N，D*>D₀。沿用第二轮的单短截断证明，Bombieri–Vinogradov 的第二误差项在乘权并对 h 求和后为 √N·D*·log⁷N，因此可以保留较强的误差：

```math
B_N(\Lambda,\lambda_{D_*})
=N\mathfrak m_N+O\!\left(\frac N{\log^{13}N}\right),\qquad
B_N(f,g):=\sum_{\substack{n,m\ge1\\N\mid n+m}}f(n)g(m)W(n/N,m/N).
```

这里 λ_D 与上一轮的 Λ_{≤D} 是同一个函数。系数卷积尾部为 Oε(N^(7/8+ε)log⁷N)，端点和非互素项更小，均可吸收。使用的 BV 形式仍是 [Vaughan 作者讲义](https://personal.science.psu.edu/rcv4/Bombieri.pdf) 中带最大部分和端点的版本。

```math
\lambda_D(n)=\sum_{\substack{d\mid n\\d\le D}}\mu(d)\log(n/d),
\qquad
R_D(n)=\Lambda(n)-\lambda_D(n)
=\sum_{\substack{d\mid n\\d>D}}\mu(d)\log(n/d).
```

两个单短主项相减，原长块中的整个区间 D₀<d≤D* 被无条件控制：

```math
\sum_{\substack{n,m\ge1\\N\mid n+m}}\Lambda(n)W(n/N,m/N)
\sum_{\substack{d\mid m\\D_0<d\le D_*}}\mu(d)\log(m/d)
=O\!\left(\frac N{\log^{13}N}\right).
```

若同时采用第二轮 h≤⌈log²N⌉、(dℓ,hN)=1 的有限核心，则相应区间为 O(N/log⁷N)。剩余变量满足 d>√N/log²⁰N、ℓ≪√Nlog²²N。这是两个已算出主项相消的估计，不需要假设新的 μΛ 相关界。

## 2. 双短截断也有完全相同的主项

先保留全部剩余类。固定 M=hN，双短块展开为：

```math
\sum_{d,e\le D}\mu(d)\mu(e)
\sum_{\substack{d\mid n,\ e\mid M-n\\d\le n\le M-e}}
V_h(n/M)\log(n/d)\log((M-n)/e).
```

CRT 的兼容条件是 (d,e)∣M；兼容时，n 落在模 [d,e] 的一个剩余类中，密度为 (d,e)/(de)。设 g(t)=V_h(t/M)log(t/d)log((M−t)/e)，它在两个端点均为零，总变差为 O(h^(−7)log²M)。因此每个 (d,e) 的格点误差是同一量级，求和后为 O(h^(−7)D²log²M)。把积分补到 [0,M] 也可吸收，因为 d/[d,e]、e/[d,e] 均不超过 1。

```math
\text{全体 }h\text{ 的格点及端点误差}
=O(D^2\log^2N).
```

需要计算的双 Dirichlet 级数是：

```math
F_M(s,t)=
\sum_{d,e\ge1}
\frac{\mu(d)\mu(e)(d,e)}{de}
\mathbf1_{(d,e)\mid M}\,d^{-s}e^{-t}.
```

写 x=p^(−1−s)、y=p^(−1−t)，局部因子和分解为：

```math
F_{M,p}(s,t)=
\begin{cases}
1-x-y,&p\nmid M,\\
1-x-y+p\,xy,&p\mid M,
\end{cases}
\qquad
F_M(s,t)=\frac{G_M(s,t)}{\zeta(1+s)\zeta(1+t)}.
```

这里没有全局的 ζ(1+s+t) 极点：较大的共同除子局部项只出现在有限集合 p∣M。写 G_M(s,t)=Σg_M(a,b)a^(−s)b^(−t)，其非恒定局部系数为：

```math
g_M(p^\alpha,p^\beta)=
\begin{cases}
-p^{-\alpha-\beta},&p\nmid M,\\
(p-1)p^{-\alpha-\beta},&p\mid M,
\end{cases}
\quad \alpha,\beta\ge1,
\qquad
g_M(p^\alpha,1)=g_M(1,p^\beta)=0.
```

```math
G_M(0,0)=\mathfrak S(M),\qquad
\sum_{a,b}|g_M(a,b)|\ll\frac M{\varphi(M)},\qquad
\sum_{a,b}|g_M(a,b)|(\sqrt a+\sqrt b)\ll_\varepsilon M^\varepsilon.
```

定义四个有限对数系数：

```math
C_{ij}(M,D)=
\sum_{\substack{d,e\le D\\(d,e)\mid M}}
\frac{\mu(d)\mu(e)(d,e)}{de}
(\log d)^i(\log e)^j,\qquad i,j\in\{0,1\}.
```

用第二轮的 U₀(x)=Σμ(k)/k→0、U₁(x)=Σμ(k)log k/k→−1，把双卷积分成 a,b≤√D 的矩形和其补集，得到：

```math
\begin{aligned}
|C_{00}|+|C_{10}|+|C_{01}|+|C_{11}-\mathfrak S(M)|
\ll_{L,\varepsilon}\;&
\frac{M/\varphi(M)}{(\log D)^L}\\
&+M^\varepsilon D^{-1/4}(1+\log D)^2.
\end{aligned}
```

例如 C₁₁ 的矩形内主项来自 (−1)(−1)G_M(0,0)，其余三个系数均至少含一个趋零的 U₀。矩形外只需上述 √a+√b 的加权绝对和，不需要不收敛的 √(ab) 绝对和。

完整积分中四个系数出现为：

```math
\begin{aligned}
M\int_0^1 V_h(x)\big[&
(\log M+\log x)(\log M+\log(1-x))C_{00}\\
&-(\log M+\log(1-x))C_{10}\\
&-(\log M+\log x)C_{01}+C_{11}\big]\,dx.
\end{aligned}
```

因此只留下 M𝔖(M)∫V_h，对 h 求和仍为 N𝔪_N。一个足够的一致误差模板为：

```math
\begin{aligned}
B_N(\lambda_D,\lambda_D)
=N\mathfrak m_N+
O_{A,\varepsilon}\!\left(
\frac N{\log^A N}
+N^{1+\varepsilon}D^{-1/4}\log^4N
+D^2\log^2N
\right).
\end{aligned}
```

该模板用于最终位于 N^(1/4)≤D≤√N 的截断。取 D=D*，系数尾部为 Oε(N^(7/8+ε)log⁹N)，格点误差为 N/log³⁸N，故：

```math
B_N(\lambda_{D_*},\lambda_{D_*})
=N\mathfrak m_N+O(N/\log^{38}N),\qquad
B_N(\lambda_{D_*},R_{D_*})=O(N/\log^{13}N).
```

后一式是混合短块减去双短块所得的真正交叉项小量。方法属于截断除子相关的标准范围；[Goldston–Yıldırım 原文](https://math.colgate.edu/~integers/d5/d5.pdf) 讨论了纯除子相关和混合素数相关，但其 log(D/d) 截断与这里的 log(n/d) 不同，因此本节保留并计算了全部四个对数系数。

## 3. 调整截断，闭合单位字符接口

二次块 R_D(n)R_D(m) 的非互素项不能沿用第二轮的素数幂理由直接删去，因为 R_D 在合数上也非零。为直接接入模 N 字符正交，定义单位双线性型：

```math
B_N^u(f,g)=
\sum_{\substack{n,m\ge1\\N\mid n+m\\(nm,N)=1}}
f(n)g(m)W(n/N,m/N).
```

令 ρ_N 为 rad(N) 的除子个数，并采用稍作调整的截断：

```math
\rho_N=2^{\omega(N)}=\sum_{k\mid N}|\mu(k)|,\qquad
D_u=\left\lfloor
\frac{\sqrt N}{\sqrt{\rho_N}(\log N)^{20}}
\right\rfloor.
```

因为 ρ_N=N^{o(1)}，D_u=N^(1/2−o(1))，最终仍大于 N^(1/3)。对全部 h 层始终使用同一个 D_u。它付出的额外因子专门用于支付单位条件的容斥误差。

单位 CRT 的主密度精确为：

```math
\frac{\varphi(N)}N\,
\frac{(d,e)}{de}\,
\mathbf1_{(d,e)\mid hN}\,
\mathbf1_{(de,N)=1}.
```

容斥每个平方自由 k∣N 后，有 ρ_N 个格点误差。新截断使总格点误差满足：

```math
\rho_N D_u^2\log^2N\le\frac N{\log^{38}N}.
```

p∤N 的 Euler 局部因子仍如上一节；p∣N 的 G 局部改成：

```math
G^u_{hN,N,p}(s,t)
=\frac{1-1/p}{(1-p^{-1-s})(1-p^{-1-t})}
\qquad(p\mid N).
```

该局部在 (0,0) 的值为 p/(p−1)，绝对系数和及 √a、√b 加权和与前述估计同量级。因此 G^u(0,0)=𝔖(hN)，主项完全不变。常数系数 g^u(1,1)=φ(N)/N 已包含于该分解，不能在主项外再乘一次 φ(N)/N。系数尾部只额外含 ρ_N^(1/8)，仍有固定幂次节省。

```math
B_N^u(\lambda_{D_u},\lambda_{D_u})
=N\mathfrak m_N+O(N/\log^{38}N).
```

混合块中的非单位项仍含真实 Λ，因此可用素数幂支撑及除子界控制为 Oε(N^εlog³N)。于是：

```math
\begin{gathered}
B_N^u(\Lambda,\lambda_{D_u})
=N\mathfrak m_N+O(N/\log^{13}N),\\
\boxed{B_N^u(\lambda_{D_u},R_{D_u})
=O(N/\log^{13}N).}
\end{gathered}
```

这是本轮直接用于 Ratios 的已证交叉项结论。另有 H_N−B_N^u(Λ,Λ)≪ω(N)log²N：非单位的两个 Λ 只能来自同一底数 p∣N 的素数幂，固定权使各底数的总量为 O(log²N)。从而：

```math
\boxed{
H_N=N\mathfrak m_N+B_N^u(R_{D_u},R_{D_u})
+O(N/\log^{13}N).
}
```

## 4. 最终的有限双长目标

由 |R_D(n)|≤τ(n)log n 及初等除子二次矩界，有：

```math
\sum_{n\le M}\tau(n)^2
\le M\sum_{g\le M}\frac1g
\left(\sum_{a\le M/g}\frac1a\right)^2
\ll M\log^3(2M).
```

Cauchy–Schwarz 给出每层二次余项绝对值 O(Nh^(−6)log⁵(hN))。因此这里应取 K₂=⌈log³N⌉；不能混用第二轮单长块的 log²N 尾部预算。

```math
K_2=\lceil(\log N)^3\rceil,\qquad
\sum_{h>K_2}|Q_h|
\ll NK_2^{-5}\log^5(NK_2)
\ll N/\log^{10}N.
```

最终未控对象可以精确写成下面的有限和：

```math
\boxed{
Q_{N,u}^{\mathrm{fin}}
=
\sum_{h=1}^{K_2}(2-h)
\sum_{\substack{
d,e>D_u,\ a,b\ge2\\
ad+be=hN\\
(abde,N)=1}}
\frac{\mu(d)\mu(e)\log a\log b}
{(1+ad/N)^8(1+be/N)^8}.
}
```

a=1 或 b=1 的项因对数为零而消失。所有指标均为整数，互素条件完整保留。两个长除子均大于 √N/(√ρ_Nlog²⁰N)，两个余因子至多为 O(√N√ρ_Nlog²³N)。

```math
\boxed{
H_N=N\mathfrak m_N+Q_{N,u}^{\mathrm{fin}}
+O\!\left(\frac N{\log^{10}N}\right).
}
```

该公式完全无条件。当前仍待证明的一个足够目标是：

```math
\boxed{
Q_{N,u}^{\mathrm{fin}}
\ge-\frac{N\mathfrak S(N)}{8192}
\qquad\text{对所有充分大的偶数 }N.
}
```

若该界成立，由前文主项余量、检测器不等式和素数幂预算，可依次推出 H_N≥N𝔖(N)/4096、R_Λ(N)≥N𝔖(N)/16，以及充分大 N 的有序素数对下界 N𝔖(N)/(32log²N)。本轮尚未证明这个 Q 下界，因此没有得到这些新的 Goldbach 结论。

## 5. 与倒数 L 长尾的精确联系

对模 N 的任意 Dirichlet 字符 χ，在 Re s>1 上定义有限倒数多项式 P_D。绝对收敛和字符完全乘法性给出以下恒等式：

```math
\begin{aligned}
P_D(s,\chi)&=\sum_{d\le D}\frac{\mu(d)\chi(d)}{d^s},\\
\sum_{n\ge1}\frac{\lambda_D(n)\chi(n)}{n^s}
&=-L'(s,\chi)P_D(s,\chi),\\
\sum_{n\ge1}\frac{R_D(n)\chi(n)}{n^s}
&=-L'(s,\chi)
\left(\frac1{L(s,\chi)}-P_D(s,\chi)\right).
\end{aligned}
```

χ 若为诱导字符，L 必须是该模 N 字符对应的 imprimitive L；删去 Euler 因子的修正不能省略。这里的身份已经明确：长余项对应的是倒数 L 的截断长尾乘上 −L′。

记 f_j(x)=(1+x)^(−j)，并定义 A_j(χ)=ΣR_D(n)χ(n)f_j(n/N)。单位字符正交精确给出：

```math
B_N^u(R_D,R_D)
=\frac1{\varphi(N)}
\sum_{\chi\bmod N}\chi(-1)
\left(4|A_8(\chi)|^2
-2\Re\!\left(A_7(\chi)\overline{A_8(\chi)}\right)\right).
```

因此，第三节已经控制当前固定 W 投影下的 mollified logarithmic-derivative 线性交叉项。剩下的正是同一投影中的双长尾二次相关。这不等于证明完整多参数 2/2 Ratios 猜想；在临界条带作进一步移线时，仍须逐项处理主字符、留数与 GRH 条件。原始 parity 重建及模型框架见 [Gou–Wang–Xu §3](https://arxiv.org/html/2611.18825v1)。

## 6. 二次相关没有自动正性

对单位剩余类 r 定义 A_j(r)=Σ_{n≡r mod N}R_D(n)f_j(n/N)，并令 A_j^±(r)=(A_j(r)±A_j(−r))/2。则：

```math
\begin{aligned}
B_N^u(R_D,R_D)
={}&4\left(\|A_8^+\|_2^2-\|A_8^-\|_2^2\right)\\
&-2\left(
\langle A_7^+,A_8^+\rangle
-\langle A_7^-,A_8^-\rangle
\right).
\end{aligned}
```

反射有正、负两类方向，两个有理权之间还有交叉项。二次形式不能直接当作非负方差。真实 R_D 本身也有两种符号：所有素数上 R_D=0；两个素因子均大于 D 的半素数 m 上 R_D(m)=−log m；若 n 是三个不同素数之积，三个素数均≤D而两两乘积均>D，则 R_D(n)=+log n。后两类数配成 n+m=N 时，第一层出现负项。它们与 D_u=N^(1/2−o(1)) 的尺度相容，故逐项正性并不存在。

## 7. 反射筛选反例：现有线性信息不够推出 Q 下界

本节反例针对一种推理方法：把残差当成只需满足线性分布界及已算短矩的任意序列，再试图用正性或 Cauchy 推出二次下界。它不保留真实 Λ=μ∗log 的完整算术身份，因此不否定进一步利用 Möbius 或 Euler 结构的路线。

固定偶数 N。在 1≤n<N、n≠N/2 的每个反射对 {n,N−n} 中随机选一侧。选中侧置为 2Λ(n)，另一侧置零；n=N/2 置零；n≥N 保持 Λ(n)。得到非负权 a_N，且 0≤a_N≤2Λ，仍只支撑真实素数幂，修改仅发生在有限区间。

第一层的每个乘积 a_N(n)a_N(N−n) 都为零，第二层权为零，所有更高层权非正。因此：

```math
B_N(a_N,a_N)\le0,\qquad B_N^u(a_N,a_N)\le0.
```

与此同时，可以选出同一个 a_N，使对所有 x≥1、模数 q,d、字符 χ mod q 和剩余类 b mod d，下列两个差额界同时成立，常数绝对且不依赖 N：

```math
\left|\sum_{n\le x}(a_N(n)-\Lambda(n))\chi(n)\right|
\ll \sqrt x\,\log^2(2qx),
```

```math
\left|
\sum_{\substack{n\le x\\n\equiv b\pmod d}}
(a_N(n)-\Lambda(n))
\right|
\ll\sqrt{x/d+1}\,\log^2(2xd).
```

证明：x<N 时，差额是独立反射对符号的线性组合，系数平方和分别不超过 2xlog²(2x)、2(x/d+1)log²(2x)。Hoeffding 界在所示阈值上给出 exp(−cC²log²(2qx)) 或 exp(−cC²log²(2xd)) 的失败概率。按 φ(q)≤q 和每个 d 有 d 个剩余类计数，对全部正整数 x,q,d 的总失败概率可求和；取足够大的绝对 C 即可。唯一的自反点确定性误差至多 log x，可吸收。x≥N 时差额冻结，右侧继续增大。

等差数列差额进一步满足：

```math
\sum_{d\le Q}\max_{b\bmod d}\sup_{y\le x}
\left|
\sum_{\substack{n\le y\\n\equiv b\pmod d}}
(a_N(n)-\Lambda(n))
\right|
\ll(\sqrt{xQ}+Q)\log^2(2xQ).
```

在 Q≤√x 时，新增误差仅 O(x^(3/4)log²x)，小于任意固定 x/log^A x。因此它保留真实 Λ 已有的 BV 结论。字符差额则无条件具有 GRH 形状；若真实 Λ 满足 GRH 所给的线性界，a_N 也满足同量级线性界。这里不声称 a_N 具有真实 L 函数或满足 GRH。

当前单位混合矩也能同时保持。由 |W(u,v)|≤2(1+u)^(−7)(1+v)^(−7) 及 |λ_D(m)|≤τ(m)log m，每个随机反射对的混合矩系数为 Oε(N^εlog²N)。方差估计允许以固定正概率取得：

```math
B_N^u(a_N-\Lambda,\lambda_{D_u})
=O_\varepsilon(N^{1/2+\varepsilon}\log^2N)=o(N).
```

这一事件与上述全尺度线性事件有共同的正概率。因此可选同一 a_N，使混合短矩仍为 N𝔪_N+o(N)。双短矩不涉及 a_N，已经由第三节算出。于是对假残差 r_N=a_N−λ_{D_u}，纯代数给出：

```math
\begin{aligned}
B_N^u(r_N,r_N)
&=B_N^u(a_N,a_N)
-2B_N^u(a_N,\lambda_{D_u})
+B_N^u(\lambda_{D_u},\lambda_{D_u})\\
&\le-N\mathfrak m_N+o(N).
\end{aligned}
```

因 |r_N(n)|≤3τ(n)log n，有限 h≤⌈log³N⌉ 的版本也满足同样结论，尾部仍是 O(N/log¹⁰N)。这比允许的 −N𝔖(N)/8192 负得多。

所以，非负性、素数幂支撑、BV 型分布、GRH 形状的线性估计和这两类短矩，仍容许负的完整主量。下一条关键估计必须实质使用真实 R_D=Σ_{d>D,d∣n}μ(d)log(n/d) 的结构，或者其他能够区分上述有限修改的相关信息。

## 8. 两项 Ratios 误差预算核查

不同的 Mellin 线本身不能救回直接绝对值预算。设位移 η₁,η₂>0，两个倒数截断长度为 q^κ₁、q^κ₂。若仍逐项估计线性交叉尾项，要获得 o(N)，必须：

```math
\min(\kappa_1\eta_1,\kappa_2\eta_2)>\eta_1+\eta_2.
```

存在正 η₁,η₂ 满足这个条件，当且仅当 1/κ₁+1/κ₂<1；对称情形仍要求 κ>2。当前特定投影的线性交叉项已经由算术计算处理，但二次尾项的同类绝对值预算仍要求 (κ₁−1)η₁+(κ₂−1)η₂>0，对称情形为 κ>1。近平方根长度不能靠这一预算给出 o(N)。

普通平均 L² 也不会额外缩小短 dyadic Möbius 尾块。令 q 为素数、2X<q，并设：

```math
U_X(\chi)=
\sum_{X<n\le2X}
\frac{\mu(n)\chi(n)}{n^{1/2+\eta+it}}.
```

完整字符正交精确给出：

```math
\frac1{q-1}\sum_{\chi\bmod q}|U_X(\chi)|^2
=\sum_{X<n\le2X}\frac{\mu(n)^2}{n^{1+2\eta}}
\asymp_\eta X^{-2\eta}.
```

在 X=q^κ、κ<1 时，删去主字符只产生相对 O(X/q) 的改变量，故 L² 范数仍为 X^(−η) 量级。Cauchy 本身没有新增的幂次节省。另一方面，当 4X<q 时，带符号矩精确为零：

```math
\frac1{q-1}\sum_{\chi\bmod q}\chi(-1)|U_X(\chi)|^2=0
\qquad(4X<q).
```

原因是展开后要求 q∣m+n，而 m+n<q。这说明保留符号有实际作用；但乘上分子 L′ 后，完整整数指标变成 n=ℓd，不再处于该短支撑内，不能把零恒等式直接搬过去。

补充：把 η 改为 c/logN 不能自动提供所需节省，固定 η 的常数也不能直接视为一致。原文 [§3.1 式 (3.3)–(3.4)](https://arxiv.org/html/2611.18825v1) 的 parity 重建分母在低高度含 sin(πη)，点态系数随 η→0 退化。将 1/L 的 Mellin 线移过零点线还会引入零点留数，不能照搬无此类极点的 L 函数近似函数方程。

## 9. 本轮完成边界

已完成：中等除子区间的消去、全体和单位双短主项、单位短长交叉项、有限双长表达式及其与倒数 L 长尾的精确身份。反射筛选反例说明，现有线性信息与短矩不能单独完成二次下界。待证对象已经具体到 Q_{N,u}^{fin}，但尚无满足 N𝔖(N)/8192 预算的下界；完整 Ratios 假设和强哥猜均未证明。
