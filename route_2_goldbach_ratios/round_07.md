# 第七轮：低阶特征标消去与三重对数高度窗口

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（截至第 29 轮，2026-11-28）。本文件按页面原文分轮归档；不等于独立数学审稿、同行评议或 Lean 验证。  
> **证明状态**：二元 Goldbach 尚未证明；所有条件性命题、待证上界、计算复核须按原文标注区分。


本轮得到一组新的谱归约。第一，在 GRH 下，任意固定幂次的对数阶特征标都可整族删除；特别是实特征标的零点配对部分（含函数方程强制配对）的总贡献只有 N^{o(1)}。第二，对两种 Mellin 核同时施加一个固定解析平滑因子，可以在明确的原权重误差预算内，把 GRH 下所需的零点高度从 O(log log N) 缩为 O(log log log N)。新窗口仍须证明同等级的奇偶加权异标签相关下界。本轮没有补齐这个正余量，强哥猜仍未证明。

这里的缩窗改变了谱权重，并支付固定而明确的 O(N·S(N)) 小余量；不是对第五、六轮原始硬截断公式声称更小的无损截断。以下给出完整参数、转移误差、重数约定和证明。

## 7.1 固定参数与新的有限目标

N 为充分大的偶数，所有对数均为自然对数。沿用第五轮的导子截断，并固定一个具体平滑参数：

```math
L=\log N,\qquad
Q_0(N)=\left\lfloor\frac{\varphi(N)}
{\tau(N)L^{14}}\right\rfloor,\qquad
\alpha=2^{-17}.
```

定义整函数及新高度：

```math
F_\alpha(s)
=\exp\!\left(\cos\frac{\alpha}{2}
-\cos\!\left(\alpha(s-\tfrac12)\right)\right),
```

```math
U_\alpha(N)=
\min\!\left\{
\frac{20}{\pi}\log\log N,\,
\frac1\alpha\log(100\log\log N)
\right\}
=O_\alpha(\log\log\log N).
```

取两种上界的较小值，是为了保留原高度截断已经给出的界。α 的具体值来自保守的有理常数证书；三重对数是渐近阶数结论，不据此声称实际计算规模已经显著下降。

新的字符族是：

```math
\mathscr F_N=
\left\{\psi\ \mathrm{primitive}\pmod q:
q\mid N,\quad q>Q_0(N),\quad
\operatorname{ord}(\psi)>\log N\right\}.
```

对每个 ψ，保留所有满足 |γ|≤Uα(N) 的非平凡零点，并按重数逐个编号。记编号为 ν，ρν=1/2+iγν。一个 m 重零点有 m 个编号；不同编号即使位于同一点，也仍进入异标签部分。设：

```math
z_{\psi,\nu}^{(\alpha)}
=N^{\rho_\nu}\Phi_0(\rho_\nu)F_\alpha(\rho_\nu),
\qquad
r(s)=\frac{s}{7-s},
```

```math
\mathcal R_{N,\alpha}^{\mathrm{new}}
=
\frac1{\varphi(N)}
\sum_{\psi\in\mathscr F_N}\psi(-1)
\sum_{\nu\ne\mu}
\left(2-r(\rho_\nu)-\overline{r(\rho_\mu)}\right)
z_{\psi,\nu}^{(\alpha)}
\overline{z_{\psi,\mu}^{(\alpha)}}.
```

内层为有序异标签和，由 Hermitian 对称性其总和为实数。定义可显式积分的正数：

```math
c_{\Gamma,\alpha}
=
\frac14\int_{\mathbb R}
g(t)\,
e^{\,2\cos(\alpha/2)-2\cosh(\alpha t)}
\operatorname{sech}(\pi t)\,dt,
```

```math
g(t)=
\frac{\pi^2(4t^2+78)}{(7!)^2}
\prod_{j=1}^{6}\left(t^2+(j-\tfrac12)^2\right)
\operatorname{sech}^2(\pi t).
```

它满足 0<cΓ,α<cΓ，且当 α→0 时 cΓ,α=cΓ+O(α²)。积分的数值检查为 cΓ,α≈0.12604807384366045043；这个小数不用于任何证明或误差预算。

本轮的有限目标公式为：

```math
\boxed{
H_N=
\frac{5N^2}{147\varphi(N)}
-c_{\Gamma,\alpha}N
+\mathcal R_{N,\alpha}^{\mathrm{new}}
+E_N,\qquad
|E_N|\le\frac{N\mathfrak S(N)}{16384}.
}
\qquad(\mathrm{GRH})
```

该式对充分大的偶数 N 成立，GRH 仍仅涉及导子整除 N 的原始 Dirichlet L 函数（含 ζ）。下面分别证明删区、平滑转移和谱公式。

## 7.2 低阶特征标可以整族消去

先给出一个对任意字符子族都有效的删除界。由 Gamma 递推和反射公式：

```math
\Phi_0(\tfrac12+it)
=
\frac{\pi}{7!\cosh(\pi t)}
\prod_{\nu=0}^{6}(\nu+\tfrac12-it),
\qquad
|r(\tfrac12+it)|\le1.
```

按重数计的标准零点计数与指数衰减给出：

```math
\sum_{\rho=\frac12+i\gamma}
m_\rho|\Phi_0(\rho)|
\ll \log(q+2).
```

因此，一个字符的全部有序零点对，在逐对取绝对值后仍满足下式；它也同时控制任意选出的配对子集：

```math
\sum_{\nu,\mu}
\left|
\left(2-r(\rho_\nu)-\overline{r(\rho_\mu)}\right)
N^{\rho_\nu+\overline{\rho_\mu}}
\Phi_0(\rho_\nu)\overline{\Phi_0(\rho_\mu)}
\right|
\ll N\log^2(q+2).
```

乘上 Fα 不会增大此界，因为临界线上 0<Fα≤1。因此，对任意字符子族 A，其全部、自配对、异标签、同位置不同编号，或其他指定配对项的归一化绝对贡献均不超过：

```math
\ll
\frac{N}{\varphi(N)}
\,|\mathscr A|\,L^2.
```

这一步使用 GRH，但不使用简单零点、奇偶抵消或零点间距假设。

### 一个比群秩界更强的低阶计数

令 G_N=(Z/NZ)×，k=ω(N)，并令 h_d(N) 为模 N 的满足 χ^d=1 的字符数。有限交换群对偶及局部单位群结构给出：

```math
h_d(N)=|G_N[d]|
\le
2d\prod_{p\mid N}\gcd(d,p-1).
```

其中素数幂部分的乘积至多为 d，2 次幂单位群的非循环部分至多多出因子 2。把各个 p|N 按 g=gcd(d,p−1) 分组；组数至多 τ(d)。同组的素数可写成 p=1+gt，且 t 是互异正整数。若该组大小为 k_g，其素数乘积至少为 g^{k_g}k_g!。于是：

```math
N\ge
\left(\prod_{p\mid N}\gcd(d,p-1)\right)
\prod_g k_g!,
\qquad
\frac{k!}{\prod_g k_g!}\le\tau(d)^k.
```

结合平凡界 ∏gcd(d,p−1)≤d^k，得到：

```math
\boxed{
h_d(N)\le
2d\min\!\left(d^k,\frac{N\tau(d)^k}{k!}\right).
}
```

令 M_R(N) 表示阶不超过 R 的字符数，D(R)=max_{d≤R}τ(d)。求和得到：

```math
M_R(N)\le
2R^2\min\!\left(R^k,\frac{N D(R)^k}{k!}\right).
```

对任意固定 C>0，取 R=L^{C+o(1)}，则 D(R)=L^{o(1)}。在 k=L/((C+1)log L) 处分情形：较小的 k 使用第一项；较大的 k 使用 k!≥(k/e)^k 和第二项。两个区域都给出：

```math
\boxed{
M_{L^{C+o(1)}}(N)
\le N^{C/(C+1)+o(1)}.
}
```

再由 N/φ(N)≤ω(N)+1=N^{o(1)}，得到 GRH 下的整族删除界：

```math
\boxed{
E_{\operatorname{ord}\le L^C}(N)
\ll N^{C/(C+1)+o(1)}
=o\!\left(\frac{N}{L^A}\right)
\quad\text{对每个固定 }A>0.
}
```

C 必须固定；这里没有把该结论外推到随 N 任意增长的 C。本轮选择 C=1，删去 ord(ψ)≤log N 的误差为 N^{1/2+o(1)}。所有原始导子 q|N 的字符与模 N 字符一一对应，诱导保持字符阶，因此计数可直接用于当前原始字符族。

### 实特征标及其强制配对的更小界

写 N=2^a m，m 为奇数。实字符的准确数量为：

```math
\#\{\chi\bmod N:\chi^2=1\}
=
2^{\omega(m)}
\begin{cases}
1,&a=1,\\
2,&a=2,\\
4,&a\ge3.
\end{cases}
```

故实字符全部配对项的归一化绝对贡献至多：

```math
\ll
\frac{N}{\varphi(N)}
2^{\omega(N)+1}L^2
=N^{o(1)}.
```

这包含实字符的 ±γ 配对、中心零点、重零点，以及所有同位置不同编号的交叉项。删除依据是整族绝对上界，而不是假设这些项不存在。这里删除的是零点配对部分；主字符的主极点 5N²/(147φ(N)) 已单独保留。

## 7.3 固定解析平滑保持主极点与核的比例

Fα 具有以下准确性质：

```math
F_\alpha(0)=F_\alpha(1)=1,\qquad
F_\alpha(1-s)=F_\alpha(s),\qquad
F_\alpha(\overline s)=\overline{F_\alpha(s)},
```

```math
F_\alpha(\tfrac12+it)
=
e^{\cos(\alpha/2)-\cosh(\alpha t)}
\in(0,1].
```

以 σ=1 定义两种实值平滑权：

```math
f_j^{(\alpha)}(u)=
\frac1{2\pi i}\int_{(1)}
\Phi_j(s)F_\alpha(s)u^{-s}\,ds,
\qquad j=0,1.
```

两核同时乘以同一个 Fα，因此 Φ1/Φ0=s/(7−s) 仍然成立；Fα(1)=1 又使主极点常数 5N²/(147φ(N)) 完全不变。不过，新的物理权一般不再满足 f1(u)=u f0(u)，不能把原来的精确 (2−h) 层符号直接搬到新权重上。

### 有明确常数的 Mellin 误差界

对 0<α≤1/16，在 σ=−1/2 或 σ=6 上：

```math
|F_\alpha(\sigma+it)-1|
\le
\frac{e\alpha^2}{2}
\left(t^2+(\sigma-\tfrac12)^2+\tfrac14\right)
e^{\alpha|t|}.
```

其证明是对指数应用 |e^z−1|≤|z|max(1,e^{Re z})，再分别估计两个余弦之差。在整个移线条带中，cos(α(σ−1/2)) 保持正下界，故水平边界上的被积函数趋零。

对差额 Φj(Fα−1) 左移到 σ=−1/2 时，Φ0 在 0 的极点被 Fα(0)−1=0 消去；Φ1 在该范围没有极点。右移到 σ=6 不跨越任一右侧极点。Gamma 递推给出适用于两个 j 的界：

```math
|\Phi_j(-\tfrac12+it)|
\le
\frac{\pi}{5040}(|t|+\tfrac{15}2)^7
\operatorname{sech}(\pi t),
```

```math
|\Phi_j(6+it)|
\le
\frac{(|t|+6)^6}{5040}
\frac{\pi|t|}{\sinh(\pi|t|)}.
```

用 e<3、π−α>3，两个竖线积分的有理上界为：

```math
\frac3{5040}\int_0^\infty
(t+\tfrac{15}2)^7(t^2+\tfrac54)e^{-3t}\,dt
=
\frac{26181973289}{41803776}<1024,
```

```math
\frac3{5040}\int_0^\infty
(t+6)^6(t^2+\tfrac{61}2)(t+1)e^{-3t}\,dt
=
\frac{141393148}{229635}<1024.
```

前者给出 u≤1 时的 1024α²u^{1/2} 上界，后者给出 u≥1 时的 1024α²u^{-6} 上界。转成统一包络至多损失因子 64，故：

```math
\boxed{
|f_j^{(\alpha)}(u)-w_j(u)|
\le 2^{16}\alpha^2(1+u)^{-6},
\qquad j=0,1,\ u>0.
}
```

以上不需要 GRH，且常数及积分均已用精确有理计算和独立推导复核。

## 7.4 用反射素数对上界支付权重扰动

定义包含所有整数对的非负反射范数：

```math
V_6(N)=
\sum_{N\mid n+m}
\frac{\Lambda(n)\Lambda(m)}
{(1+n/N)^6(1+m/N)^6}.
```

在 n+m=hN 上，(1+n/N)(1+m/N)≥1+h。标准 Selberg 反射筛给出，所有充分大的偶数 M 一致满足 RΛ(M)≤(8+o(1))M·S(M)；真素数幂只有 O(√M log²M)，已吸收到此式。于是，由 S(hN)≤hS(N)：

```math
\limsup_{\substack{N\to\infty\\2\mid N}}
\frac{V_6(N)}{N\mathfrak S(N)}
\le
8\sum_{h\ge1}\frac{h^2}{(h+1)^6}
=
8\bigl(\zeta(4)-2\zeta(5)+\zeta(6)\bigr).
```

这里用的是对 M≥N 一致趋零的相对误差，且正项级数收敛。一个简单的有理证书已经足够：

```math
\sum_{h\ge1}\frac{h^2}{(h+1)^6}
\le
\frac1{64}+\frac4{729}+\frac9{4096}+\frac8{1875}
=
\frac{51463249}{1866240000}
<\frac1{32}.
```

尾界使用 h≥4 时 h²/(h+1)^6≤(h+1)^{-4}，再以 5^{-4}+∫_5^∞x^{-4}dx=8/1875 求和。因此，对充分大的偶数 N：

```math
\boxed{V_6(N)\le\frac14N\mathfrak S(N).}
```

令 H_{N,α} 为把 H_N 的两个权分别换成 f0、f1 后的反射二次式：

```math
H_{N,\alpha}
=
\sum_{N\mid n+m}\Lambda(n)\Lambda(m)
\left[
2f_0(u)f_0(v)-f_1(u)f_0(v)-f_0(u)f_1(v)
\right],
\quad u=n/N,\ v=m/N.
```

若 b=2¹⁶α²，直接逐项展开新旧核，绝对差至多为 (8b+4b²)(1+u)^{-6}(1+v)^{-6}。取 α=2⁻¹⁷ 时 b=2⁻¹⁸，因此：

```math
\boxed{
|H_{N,\alpha}-H_N|
\le (2b+b^2)N\mathfrak S(N)
=
(2^{-17}+2^{-36})N\mathfrak S(N)
<
\frac{N\mathfrak S(N)}{32768}.
}
```

这是对原权重的无条件比较；没有把新权重误当成仍具有 (2−h) 的精确层符号。由 f_j 的衰减及原点展开，新权重的非单位素数幂项仍为 Oα(ω(N)log²N)，可在谱接口中吸收。

## 7.5 新平滑权重的有限谱公式与自配对项

先对所有字符进行谱展开，再删除小导子与低阶字符，避免遗漏主字符项。定义：

```math
Z_{j,\psi}^{(\alpha)}(N)
=
\sum_\rho m_\rho N^\rho
\Phi_j(\rho)F_\alpha(\rho).
```

沿用第五轮的正规化移线：第零权使用 (N^s−2^s)Φ0(s)Fα(s)，第一权使用 N^sΦ1(s)Fα(s)，从初始绝对收敛线移到 Re s=−1/2。Fα 在所用闭条带上的纵向衰减充分，且在 0、1 的值均为 1，原点留数和主极点的归一化保持不变。原始到非本原字符的 Euler 修正仍须保留。GRH 下把正规化零点和换回上述 Zj，只产生 Oα(log(q+2)) 的每字符误差。

新权重由 (1+u)^{-6} 控制。字符正交、每个剩余类的 Oα(log N) 包络和总加权质量 Oα(N)，仍给出平均平方 Oα(N log N)。因此，把每字符 Oα(log²N) 的误差代入二次式所造成的总误差为 Oα(√N log³N)，小于任意固定 N/log^A N。主字符交叉项在 GRH 下也具有这一较小量级。得到：

```math
H_{N,\alpha}
=
\frac{5N^2}{147\varphi(N)}
+
\frac1{\varphi(N)}
\sum_{q\mid N}\ \sum_{\psi\bmod q}^{*}
\psi(-1)\,
Q\!\left(Z_{0,\psi}^{(\alpha)},Z_{1,\psi}^{(\alpha)}\right)
+
O_{\alpha,A}(N/L^A).
```

这里只对 j=0,1 的固定新权重使用显式公式，不引入完整 Ratios 假设。

### 为什么高度可以再缩一层对数

在临界线上有双指数衰减：

```math
0<F_\alpha(\tfrac12+it)
\le e\exp\!\left(-\tfrac12e^{\alpha|t|}\right).
```

局部零计数给出，对每个原始 ψ 及 U≥1：

```math
\left|
\sum_{|\gamma|>U}
m_\rho N^\rho\Phi_j(\rho)F_\alpha(\rho)
\right|
\ll_\alpha
\sqrt N\,
(U+2)^7e^{-\pi U}
\log(q(U+3))
e^{\,1-\cosh(\alpha U)}.
```

当 U=α^{-1}log(100 log log N) 时，最后一个指数因子至多为 eL^{-50}；代入二次式，截断误差远小于 N/L^{10}。另一方面 Fα≤1 保留第五轮原高度 T=(20/π)log log N 的尾界，故两个高度的较小值同样有效。

小导子总数仍至多为 τ(N)Q0(N)，其二次贡献为 O(N/L^{12})。第 7.2 节删除低阶字符再产生 N^{1/2+o(1)}。于是，全部谱和可换成第 7.1 节的新有限字符和零点窗口，总误差为 Oα(N/L^{10})。

### 新自配对常数仍由一层显式公式算出

不能直接把 g(t)Fα(1/2+it)² 当作满足 Weil 条带条件的函数：g 的原有极点并没有被 Fα 消去。仍须使用第六轮的正规化函数：

```math
\mathscr A_\alpha(s)
=(N^s-2^s)\Phi_0(s)F_\alpha(s),
\qquad
\mathscr B_\alpha(s)
=N^s\Phi_1(s)F_\alpha(s),
```

```math
\mathscr H_{N,\alpha}(s)
=
2\mathscr A_\alpha(s)\mathscr A_\alpha(1-s)
-\mathscr B_\alpha(s)\mathscr A_\alpha(1-s)
-\mathscr A_\alpha(s)\mathscr B_\alpha(1-s).
```

由于 Fα(1−s)=Fα(s)，这个函数恰好等于第六轮的正规化 H 函数乘以 Fα(s)²。它在 −1<Re s<2 解析，在所需闭子条带充分衰减，满足 Guinand–Weil 公式的条件。并且：

```math
\mathscr H_{N,\alpha}(0)=\mathscr H_{N,\alpha}(1)
=\mathscr H_N(0),
```

```math
\mathscr H_{N,\alpha}(\tfrac12+it)
=
Ng(t)F_\alpha(\tfrac12+it)^2
+
O\!\left(\sqrt N\,|\Phi_0(\tfrac12+it)|^2\right).
```

为核对素数侧误差，分别把两种新权重的 Mellin 线移到 −3/2。跨越 −1 后得到原点展开：

```math
f_0^{(\alpha)}(u)
=1-8F_\alpha(-1)u+O_\alpha(u^{3/2}),
\qquad
f_1^{(\alpha)}(u)
=F_\alpha(-1)u+O_\alpha(u^{3/2}).
```

令 Aα(t)=f0(t/N)−f0(t/2)，Bα(t)=f1(t/N)。这些展开和无穷远衰减给出：

```math
|A_\alpha(t)|
\ll_\alpha\min\!\left(t,(1+t/N)^{-6}\right),
\qquad
|B_\alpha(t)|
\ll_\alpha\min\!\left(t/N,(1+t/N)^{-6}\right).
```

Weil 素数项对应的 Mellin 逆核为：

```math
\mathscr K_{N,\alpha}(x)=
\int_0^\infty
\left[
2A_\alpha(xt)A_\alpha(t)
-B_\alpha(xt)A_\alpha(t)
-A_\alpha(xt)B_\alpha(t)
\right]dt,
```

```math
|\mathscr K_{N,\alpha}(x)|
\ll_\alpha
\min\!\left(\frac N x,\frac{N^2}{x^2}\right),
\qquad x\ge1.
```

积分测度仍是 dt。第一界用衰减权的 L¹ 范数；第二界再使用未缩放变量的原点一阶消失。由此，第六轮原始字符拼接后的两类素数项都保持 Oα(log N)：p∤N 时只有 p^k≡−1 mod N；p|N 时准确系数为 φ(p^v)^{-1}·1_{p^k≡−1 mod N/p^v}，其中 p^v∥N。后者必须保留，不能用单位字符正交直接删去。

导子项仍由准确恒等式 Σ_{q|N}P(q)log q=−Λ(N)−Λ(N/2) 控制。Gamma 奇偶差仍为 −πsech(πt)，带归一化系数 1/4。因此：

```math
\frac1{\varphi(N)}
\sum_{q\mid N}\sum_{\psi\bmod q}^{*}\psi(-1)
\sum_{\nu}
N\,g(\gamma_\nu)
F_\alpha(\tfrac12+i\gamma_\nu)^2
=
-c_{\Gamma,\alpha}N
+O_\alpha(\sqrt N\log N).
```

左侧按重数线性计数。转换到新高度、q>Q0 和 ord(ψ)>log N 后，各删区误差仍为 Oα(N/L^{10})，故新窗口的自配对项为 −cΓ,αN+Oα(N/L^{10})。结合异标签定义：

```math
\boxed{
H_{N,\alpha}
=
\frac{5N^2}{147\varphi(N)}
-c_{\Gamma,\alpha}N
+\mathcal R_{N,\alpha}^{\mathrm{new}}
+O_\alpha(N/L^{10}).
}
```

再使用第 7.4 节的无条件权重比较，并在 N 足够大时把解析误差控制在 N·S(N)/32768 内，就得到第 7.1 节的 |E_N|≤N·S(N)/16384。整个论证没有假设零点简单。

## 7.6 中心零点重数的二次平均：可控到 O(N)，还不能删除

删除实字符并不意味着剩余复字符没有中心零点或重零点。这里另给一条 GRH 下的二次平均界，明确目前能控制的范围。令 mψ(0)=ord_{s=1/2}L(s,ψ)，χ* 为模 N 字符 χ 所诱导的原始字符，则：

```math
\boxed{
\frac1{\varphi(N)}
\sum_{\substack{\chi\bmod N\\\chi\ne\chi_0}}
m_{\chi^*}(0)^2
\ll1.
}
```

证明取 B=(log N)/2，并使用在实轴非负的整函数检验：

```math
h_B(t)=\left(\frac{\sin(Bt/2)}{Bt/2}\right)^2,\qquad
h_B(0)=1,
```

```math
\widehat h_B(\xi)
=\frac{2\pi}{B}
\left(1-\frac{2\pi|\xi|}{B}\right)_+.
```

Fourier 约定为 exp(−2πitξ)。Weil 公式及原始到非本原修正给出：

```math
0\le m_{\chi^*}(0)\le
Y_\chi:=\sum_\gamma m_\gamma h_B(\gamma)
=
A_\chi-\frac2B\Re P_\chi,
```

```math
P_\chi=
\sum_{\substack{n\le\sqrt N\\(n,N)=1}}
\frac{\Lambda(n)}{\sqrt n}
\left(1-\frac{\log n}{B}\right)\chi(n),
\qquad |A_\chi|\ll1.
```

这里 log q/B≤2；Gamma 积分是 O(1/B)；Euler 修正除以 B 后由 Σ_{p|N}log p/(√p−1)≪log N 控制。主字符单独排除，避免遗漏 ζ 的极点项。

由于 n,m≤√N<N，字符正交中的 n≡m mod N 只有整数对角，故：

```math
\frac1{\varphi(N)}
\sum_{\chi\bmod N}|P_\chi|^2
=
\sum_{\substack{n\le\sqrt N\\(n,N)=1}}
\frac{\Lambda(n)^2}{n}
\left(1-\frac{\log n}{B}\right)^2
\ll B^2.
```

末界可由 Λ(n)²≤Λ(n)log n 和 Chebyshev 上界作分部求和得到。这就证明中心重数二次平均有界。对任意固定 c>0，改取 B_c=log N/(2(1+c))，在 |γ|≤c/log N 上 h_{B_c} 有固定正下界，同法得到该微小高度窗内零点总重数的二次平均为 O_c(1)。

因此，两个编号都为中心零点的完整二次块（含 m²），以及其中 m(m−1) 个异标签项，其归一化绝对贡献至多 O(N)；两个编号都落在上述微小窗口内的块也至多 O_c(N)。

这个结论不是 o(N)，不能被 Goldbach 的固定正余量预算自动吸收。它也不控制所有“一个中心零点、一个非中心零点”的混合项；不能据此从完整二次式中删除中心零点。

## 7.7 函数方程配对及奇偶扭转的准确边界

复共轭和函数方程分别把 (ψ,ρ) 变为 (barψ,barρ) 与 (barψ,1−ρ)。组合以后，同一字符中的映射为 ρ→1−barρ；在 GRH 上它固定零点位置。因而，对一般复字符，函数方程并不强制同一个 L 函数中再有一个不同位置的 −γ 零点。

新窗口及权重在共轭下不变，故准确有：

```math
Z_{j,\overline\psi}^{(\alpha)}
=\overline{Z_{j,\psi}^{(\alpha)}},
\qquad
\overline\psi(-1)=\psi(-1),
```

```math
\psi(-1)Q(Z_\psi^{(\alpha)})
+
\overline\psi(-1)Q(Z_{\overline\psi}^{(\alpha)})
=
2\psi(-1)Q(Z_\psi^{(\alpha)}).
```

没有额外 root-number 因子。共轭配对保持同一个奇偶符号，而 Q 的 Hermitian 矩阵 [[2,−1],[−1,0]] 仍有一个负特征值。因此，这个配对恒等式没有给出新的正下界。它也没有排除复字符偶然出现 ±γ 两个零点或重零点。

另检验了用奇字符 η 交换奇偶族的办法。对完整模 N 字符族，换元 χ→χη 得：

```math
H_N^u=
\frac1{2\varphi(N)}
\sum_{\chi\bmod N}\chi(-1)
\left[Q(S_\chi)-Q(S_{\chi\eta})\right],
\qquad \eta(-1)=-1.
```

算术展开产生因子 1−η(m)barη(n)。在单位反射支撑 m≡−n mod N 上，这个因子恒为 2，与 h=(m+n)/N 无关。因此它同时保留 h=1 正层和 h≥3 负层，不能按层分开。

对 N=2^k、k≥3，χ4 扭转保持原始导子 N，原始投影为：

```math
\frac1{\varphi(N)}
\sum_{\chi\bmod N}^{*}\chi(-1)\chi(m)\overline{\chi(n)}
=
\mathbf1_{N\mid m+n}
-\frac12\mathbf1_{N/2\mid m+n},
\qquad (mn,N)=1.
```

这两个支撑上的和均为 4 的倍数，χ4 仍取相同的反射值。此路线没有得到超过现有负层预算的下界。以上是对具体代数操作的核查，不宣称函数方程连同其他算术信息不可能有更强用途。

## 7.8 新窗口上的已证界与仍待证明的正余量

把无条件 H_N≥−N·S(N)/640 代入第 7.1 节的新公式，得到：

```math
\mathcal R_{N,\alpha}^{\mathrm{new}}
\ge
c_{\Gamma,\alpha}N-\frac{5N^2}{147\varphi(N)}
-\left(\frac1{640}+\frac1{16384}\right)N\mathfrak S(N)
\ge
c_{\Gamma,\alpha}N-\frac{5N^2}{147\varphi(N)}
-\frac{N\mathfrak S(N)}{512}.
```

因此，第六轮的已证单边预算可以转移到这个更窄、只含高阶复字符的新窗口。足以推出此前 Goldbach 下界的一条明确新目标是：

```math
\boxed{
\mathcal R_{N,\alpha}^{\mathrm{new}}
\ge
c_{\Gamma,\alpha}N-\frac{5N^2}{147\varphi(N)}
+\frac{3N\mathfrak S(N)}{8192}.
}
\qquad\text{仍待证明}
```

如果这条目标成立，扣除新总误差后：

```math
H_N\ge
\left(\frac3{8192}-\frac1{16384}\right)
N\mathfrak S(N)
=
\frac5{16384}N\mathfrak S(N)
\ge
\frac1{4096}N\mathfrak S(N).
```

继而原固定权重判据给出 RΛ(N)≥N·S(N)/16，并在扣除真素数幂后给出此前的充分大偶数素数对下界。这里只陈述条件蕴含，没有证明方框内的新相关估计。

| 项目 | 第六轮 | 第七轮 |
| --- | --- | --- |
| 导子 | q>Q0(N) | 保留同一范围 |
| 字符阶 | 未限制 | ord(ψ)>log N；可推广到任意固定 log^C N |
| 零点高度 | O(log log N) | 平滑后 O(log log log N)，使用两种截断的较小值 |
| 谱权重 | Φ0、Φ1 | 同乘固定 Fα；主极点不变 |
| 自配对项 | −cΓN | −cΓ,αN；新常数由一层显式公式计算 |
| 实字符强制配对 | 混在总谱中 | 整族绝对贡献 N^{o(1)}，已删除 |
| 中心—中心及微小中心窗块 | 未单列二次界 | O(N)、O_c(N)；仍不能删除 |
| 已证单边余量 | −N·S(N)/512 | 同一预算在新窗口成立 |
| Goldbach 充分余量 | +3N·S(N)/8192 | 同一充分余量；仍未证明 |

已证界和所用充分界之间，写成这组统一常数后仍差 19N·S(N)/8192。这个差是两条预算的差，不是对真实相关和距离目标的估计。低阶删除和高度压缩没有产生所缺的正相关估计；它们明确了下一步必须控制的字符与零点范围。

## 7.9 来源与复核范围

按重数计的零点计数及完成函数的函数方程，核对自 Bennett–Martin–O’Bryant–Rechnitzer, [Counting zeros of Dirichlet L-functions](https://personal.math.ubc.ca/~bennett/BeMaObRe-MathComp-2021.pdf), Theorem 1.1、§2。同一复字符的零点不必关于实轴对称，也可直接核对 [DLMF §25.15(ii)](https://dlmf.nist.gov/25.15)。

Selberg 反射上界继续使用第六轮已核验的局部根数证明；相应的 Goldbach 上界明确列于 Montgomery–Vaughan, [Multiplicative Number Theory I](https://ndl.ethernet.edu.et/bitstream/123456789/23715/1/Hugh%20L.%20Montgomery.pdf), §3.4.1 Exercise 2。一致位移版本见该书 Corollary 3.14。

Guinand–Weil 公式、解析条带要求和 Fourier 归一化核对自 Chirre–Hagen–Simonič, [Conditional estimates for the logarithmic derivative of Dirichlet L-functions](https://arxiv.org/pdf/2206.00819), Lemma 8。其版本假设 GRH；本轮谱结论也明确保留该条件。

本轮独立复核了：低阶字符的分组阶乘计数、诱导保持字符阶、任意零点配对子集的绝对界、复共轭的奇偶符号、Mellin 两侧移线与 0 点消极点、两个有理积分证书、反射范数的有理尾界、权重扰动常数、两个高度截断、正规化 Weil 核的解析条带、坏素数 Euler 项、新自配对常数、中心重数二次平均及混合项边界。积分小数仅作交叉检查，关键预算使用精确有理不等式。以上属于分析推导及独立审查，未运行 Lean，也未给出强哥猜证明；不主张标准方法应用或这些归约的文献首创性。
