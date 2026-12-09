# 第三十轮：倒数 Ratios 奇偶投影、实际平方因子误差与一级筛法的定量障碍

> **来源**：[原始研究页](https://chatgpt.com/space/page_d38cd369ca4c8191b0d128b582491915)（第 30 轮，2026-11-29）。按页面原文分轮归档；本文件不是独立同行评审或 Lean 形式化证明。  
> **证明状态**：整数强 Goldbach 未证明；上一轮 66/17 的 FR 中心移动剩余类扩展目前需独立审核。

本轮新增两类可独立核验的结论：第一，ζ(s+δ)/ζ(s) 的 Dirichlet 系数对所有整数精确提供偶／奇不同素因子层的非负软投影；其与原奇偶权的差只来自重复素因子，经过实际两素数筛转移后远小于 NS/t。第二，结合正系数的自然尺度剖面，给出一级 Selberg 上筛在任意分布水平 ϑ≤1 时仍容纳 g=0 参考族的精确定量障碍。独立审计第 29 轮援引的 Fouvry–Radziwiłł：原 Theorem 1.1 的 |a|≤X/3 无法直接覆盖本题 a=N；上一轮的中心支撑推广须单独视为待全面验证的扩展引理，因此 66/17 目前不作为无需额外证明的已发表定理推论。未得到 Goldbach 的最后正余量。

## 30.1 参数及三种不同的论证层次

沿用 N 为充分大的偶数、L=log N、t=16log L、δ=t/L、S=𝔖(N)，以及先前的中央权 w_N 与实际两素数标记权。为避免把模型与实际相关混同，本轮分别记录：(a) 逐整数代数恒等式；(b) 由以前的统一两素数上筛转移的实际误差估计；(c) 对抽象 g=0 因子参考族的逻辑非排除性。第三类不是任何真实偶数无素数对的构造。

```math
F_\delta(n)=\prod_{p\mid n}(1-p^{-\delta}),\quad F_\delta(1)=1,\qquad\omega(n)=\#\{p:p\mid n\},\quad \operatorname{rad}(n)=\prod_{p\mid n}p.
```

## 30.2 完整整数上的倒数 Ratios 系数

定义 B_δ 为 F_δ 在普通 Dirichlet 卷积下的逆。对 Re s>1，两个 Euler 级数的逐项乘积精确为 1。

```math
\begin{aligned}
\sum_{n\ge1}\frac{F_\delta(n)}{n^s}
&=\frac{\zeta(s)}{\zeta(s+\delta)},\\
\sum_{n\ge1}\frac{B_\delta(n)}{n^s}
&=\frac{\zeta(s+\delta)}{\zeta(s)},\\
F_\delta*B_\delta&=\mathbf 1_{\{1\}}.
\end{aligned}
\tag{30.1}
```

局部代数不需要平方自由条件。对于 p^k (k≥1)，

```math
\frac{1-z}{1-p^{-\delta}z}
=1-\sum_{k\ge1}(1-p^{-\delta})p^{-(k-1)\delta}z^k,\qquad
B_\delta(p^k)=-(1-p^{-\delta})p^{-(k-1)\delta}.
\tag{30.2}
```

由乘法性立刻得到本轮的核心精确式。

```math
\boxed{\quad
B_\delta(n)=(-1)^{\omega(n)}F_\delta(n)
\left(\frac{n}{\operatorname{rad}(n)}\right)^{-\delta}.
\quad}
\tag{30.3}
```

定义 F_δ^±=(F_δ±B_δ)/2；因括号中的幂因子处于 (0,1]，逐整数均有 F_δ^±≥0 且和为 F_δ。对 μ²(n)=1，这两个分量分别精确选取偶数／奇数个不同素因子的层。对素数幂只发生由 (n/rad(n))^{-δ} 测量的软化；不能说它对所有整数是硬奇偶投影。

```math
\boxed{\quad
F_\delta^\pm(n)=\frac{F_\delta(n)}2
\left[1\pm(-1)^{\omega(n)}
\left(\frac n{\operatorname{rad}(n)}\right)^{-\delta}\right]\ge0,\qquad
F_\delta^++F_\delta^-=F_\delta.
\quad}
\tag{30.4}
```

## 30.3 重复素因子误差具有统一的 δ² 调和界

定义有符号原奇偶权 P_δ(n)=(-1)^{ω(n)}F_δ(n)。式 (30.3) 给出两者差的绝对值恰为

```math
|P_\delta(n)-B_\delta(n)|
=F_\delta(n)\left[1-\left(\frac n{\operatorname{rad}(n)}\right)^{-\delta}\right].
\tag{30.5}
```

利用 1−e^{−u}≤u，对 n=∏p^{k_p} 有逐项上界

```math
1-\left(\frac n{\operatorname{rad}(n)}\right)^{-\delta}
\le\delta\sum_{p^{k_p}\parallel n,\ k_p\ge2}(k_p-1)\log p.
\tag{30.6}
```

记旧局部上筛系数 C(n)=∏_{p|n,p>2}(p−1)/(p−2)，只对 (n,N)=1 求和；因 N 为偶数，相关素数至少为 3。设 A_{N,δ}(D)=Σ_{n≤D,(n,N)=1}C(n)F_δ(n)/n。对每个重复素因子 p^k 精确剥离其幂次，再放宽余因子的互素和上端，可得

```math
\begin{aligned}
&\sum_{\substack{n\le D\\(n,N)=1}}\frac{C(n)}n
\bigl|P_\delta(n)-B_\delta(n)\bigr|\\
&\quad\le\delta A_{N,\delta}(D)
\sum_{p\ge3}C(p)(1-p^{-\delta})\log p
\sum_{k\ge2}\frac{k-1}{p^k}\\
&\quad\le\delta^2 A_{N,\delta}(D)
\sum_{p\ge3}\frac{C(p)(\log p)^2}{(p-1)^2}
\ll\delta^2 A_{N,\delta}(D).
\end{aligned}
\tag{30.7}
```

最后的素数和绝对收敛。这里同时保留了所有素数幂和 C(p) 局部修正；平方自由整数逐项误差为零。

对 D≥e²，使用 Rankin 参数 ε=1/log D，且逐素数比较 Euler 因子，有

```math
\begin{aligned}
A_{N,\delta}(D)
&\le e\sum_{\substack{n\ge1\\(n,N)=1}}
\frac{C(n)F_\delta(n)}{n^{1+\varepsilon}}\\
&\ll\frac{\zeta(1+\varepsilon)}{\zeta(1+\varepsilon+\delta)}
\ll 1+\delta\log D.
\end{aligned}
\tag{30.8}
```

其中额外的 C(p) Euler 比值的对数 O(δ Σ_p log p/p²)=O(δ)，且删除 p|N 只减少正系数。故得到真正对 N、δ、D 一致的界

```math
\boxed{\quad
\sum_{\substack{n\le D\\(n,N)=1}}\frac{C(n)}n
\bigl|P_\delta(n)-B_\delta(n)\bigr|
\ll \delta^2(1+\delta\log D).
\quad}
\tag{30.9}
```

## 30.4 将奇偶逆权替换传回实际 p+dq=N

本节调用前第 26 轮已经建立的固定 d 两素数上筛转移 (26.1)，只适用于本题的实际正权和和适当范围内的 q、d；它不是凭调和质量假设 p、q 独立。令 𝒯 为真实三元组集合 p+dq=N、p,q∈𝔓、(dq,N)=1、d≤D≤N^{2/3}、q≥N^{5/16}，可以再加入任何模长不超过 1 的行选择 χ。沿用 𝒲=w_N(p)log p·[log q/log(dq)](1−q⁻δ)≥0。

```math
\boxed{\quad
\left|\frac1{\delta NS}\sum_{\mathcal T}\chi(p,d,q)
\mathcal W(p,d,q)\{P_\delta(d)-B_\delta(d)\}\right|
\ll \frac{\delta^2}{t}(1+\delta\log D).
\quad}
\tag{30.10}
```

在 D≤N^{2/3} 时 δlog D≤2t/3，故其归一化误差为 O(δ²)，而乘以 Goldbach 提取式中的 t 后只有 O(tδ²)=O(t³/L²)=o(t^{-A})，每个固定 A 均成立。这里被替换的是同一个实际三元组上的有符号奇偶权，并非原非负总量 F_δ 本身。

于是对任意该域 𝒯，定义 k_𝒯^±=(δNS)^{-1}Σ_𝒯 𝒲F_δ^±(d)。有

```math
\begin{gathered}
k_{\mathcal T}^+,\ k_{\mathcal T}^-\ge0,\qquad
k_{\mathcal T}^++k_{\mathcal T}^-=
\frac1{\delta NS}\sum_{\mathcal T}\mathcal WF_\delta(d),\\
k_{\mathcal T}^+-k_{\mathcal T}^-=
\frac1{\delta NS}\sum_{\mathcal T}\mathcal WB_\delta(d),\\
\frac1{\delta NS}\sum_{\mathcal T}\mathcal W(-1)^{\omega(d)}F_\delta(d)
=(k_{\mathcal T}^+-k_{\mathcal T}^-)
+O\!\left(\frac{\delta^2}{t}(1+\delta\log D)\right).
\end{gathered}
\tag{30.11}
```

这是一个在实际整数和上可计算、对平方因子鲁棒的奇偶—Ratios 接口；要获得 Goldbach 正余量，仍须对右侧带符号的真实相关建立独立估计。代数分解本身不能提供那个符号。

## 30.5 临界尺度上的精确谐和极限

构造带局部修正的有符号离散测度 ν_{N,δ}=Σ_{(n,N)=1}C(n)B_δ(n)n^{-1}δ_{δlog n}。对任意固定 z>0，其 Laplace 变换为

```math
\int_0^\infty e^{-zu}\,d\nu_{N,\delta}(u)
=\sum_{\substack{n\ge1\\(n,N)=1}}
\frac{C(n)B_\delta(n)}{n^{1+z\delta}}
=\frac{\zeta(1+(z+1)\delta)}{\zeta(1+z\delta)}
\{1+O_z(\delta(1+\log L))\}
\longrightarrow\frac{z}{z+1}.
\tag{30.12}
```

逐素数修正的对数在 p∤N 处为 O((C(p)−1)(1−p^{-δ})/p)；在 p|N 处为 O(δlog p/p)。两者合计 O(δ(1+log L))，对偶数 N 一致。由于 |B_δ(n)|≤F_δ(n)，(30.8) 提供每个紧区间内一致总变差界和所有固定正 z 的指数矩界。Laplace 唯一性于是给出局部弱收敛

```math
\boxed{\quad
\nu_{N,\delta}\Longrightarrow
\delta_0-e^{-u}\,du.
\quad}
\tag{30.13}
```

该极限测度在任意 v>0 处无原子，故累计函数也收敛。另一方面，第 23、29 轮的正系数累积公式给出 Σ_{n≤e^{v/δ},(n,N)=1}C(n)F_δ(n)/n→1+v。取两者半和、半差得到以下**系数**质量，不能冒充实际两素数相关渐近。

```math
\boxed{\begin{aligned}
\sum_{\substack{n\le e^{v/\delta}\\(n,N)=1}}
\frac{C(n)B_\delta(n)}n&\to e^{-v},\\
\sum_{\substack{n\le e^{v/\delta}\\(n,N)=1}}
\frac{C(n)F_\delta^+(n)}n&\to\frac{1+v+e^{-v}}2,\\
\sum_{\substack{n\le e^{v/\delta}\\(n,N)=1}}
\frac{C(n)F_\delta^-(n)}n&\to\frac{1+v-e^{-v}}2.
\end{aligned}}
\tag{30.14}
```

注意 F_δ^+(1)=1、F_δ^−(1)=0。实际剩余块排除 d=1 后，两个连续质量分别为 E(v)=(v−1+e^{-v})/2 和 O(v)=(v+1−e^{-v})/2。小 v 展开 E(v)=v²/4+O(v³)、O(v)=v−v²/4+O(v³)，与前轮素数／复合层的次序相符。

## 30.6 纯单侧筛法的最优分布水平仍无法排除 g=0

回忆早期正因子参考族在零 Goldbach 参数 g=0 时，临界窗口响应为 R_0(v)=κ[v+1−e^{-v}]。本轮新测度揭示它精确等于两倍奇数不同素因子层的非单位调和质量：R_0(v)=2κO(v)。

若一条证书只通过分布水平 0<ϑ≤1 和一级 Selberg 平方上筛，使用 U_ϑ(v)=(2κ/ϑ)v 作为该窗口的上界，则必有

```math
\boxed{\begin{aligned}
U_\vartheta(v)-R_0(v)
&=\kappa\left[\left(\frac2\vartheta-2\right)v
+v-1+e^{-v}\right]\\
&=\kappa\left(\frac2\vartheta-2\right)v
+2\kappa E(v)>0
\quad(v>0,\ 0<\vartheta\le1).
\end{aligned}}
\tag{30.15}
```

即使假设这种单侧分布达到极限 ϑ=1，上界与 g=0 参考族之间仍留下正的 κ[v−1+e^{-v}]，恰等于两倍偶数素因子层的谐和质量。形式上，若仅想靠 U_ϑ(v)<R_0(v) 排除该参考族，必要条件是

```math
\vartheta>\vartheta_{\rm crit}(v):=
\frac{2v}{v+1-e^{-v}}
=1+\frac v4+O(v^2)>1.
\tag{30.16}
```

此处的“不可能”只针对上面这个**纯单侧平方筛上界证书**与该参考模型的比较，不是普遍断言所有 level≤1 的方法或实际 Goldbach 都不能取得进展。带符号相关、不同权的切换或真正的 Type II 估计不受此推断排除。以第 29 轮提议的 ϑ=17/33 代入，额外的水平损失项为 (32/17)κv，其余 κ[v−1+e^{-v}] 是独立的奇偶损失。这个分解说明进一步优化常数并不能代替真实奇偶相关输入。

## 30.7 Ratios 方向变换带来的极点

对任意 Dirichlet 特征标 χ，最初在 Re s>1 的系数恒等式是

```math
\boxed{\quad
\sum_{n\ge1}\frac{B_\delta(n)\chi(n)}{n^s}
=\frac{L(s+\delta,\chi)}{L(s,\chi)}.
\quad}
\tag{30.17}
```

这就是与原 F_δ 的正方向 L(s,χ)/L(s+δ,χ) 对偶的倒数 Ratios。对唯一的原始主特征（ζ），Q_-(s)=ζ(s+δ)/ζ(s) 在 s=1 处有零点，在 s=1−δ 处有极点，并且

```math
\operatorname*{Res}_{s=1-\delta}
\frac{\zeta(s+\delta)}{\zeta(s)}
=\frac1{\zeta(1-\delta)}
=-\delta+O(\delta^2).
\tag{30.18}
```

因此把 Mellin 线从 σ>1 移向中心线时必须保留该负的主极点留数；不能把它误记成原正方向比值中的 s=1 留数。非主字符的分母 L(s,χ) 零点仍可能产生极点，在 GRH 下沿 Re s>1/2 的轮廓可以避开非平凡零点，但穿越临界线时需另作留数／零点处理。精确的字符族求和与符号单边界尚未完成。

## 30.8 文献适用性独立审计：第 29 轮的 66/17 必须标条件

已直接核对 [Fouvry–Radziwiłł, Level of distribution of unbalanced convolutions, arXiv:1811.08672, Theorem 1.1](https://arxiv.org/html/1811.08672)。其字面假设是 M>Q(MN)^ε、M>N>D¹⁰ 以及 **1≤|a|≤X/3，X=MN**。本研究中心乘积盒的 a=N 与 X≈N 不符合这一条件。原文 Corollary 1.1 的固定剩余类约束还更强，不能拿 Corollary 消除该问题。

第 29 轮给出了利用 N−mn 的中心支撑余量来改写原 dispersion 证明的论证。该扩展在本研究中属于**新增证明义务 H_FR^shift**：需要逐处完整核验 Lemma 6.1 的五类公因子尾、所有 dyadic 分块、Poisson 余项、Shiu 输入、Bettin–Chandee 参数、最后主项抵消与 N,X 一致性。仅检查相位因子 (1+|a|/X)^{1/2} 有界不足以将已发表定理直接推广。

因此将第 29 轮 “66/17 是无需额外假设的已证实际常数” 的状态下调为 “**在 H_FR^shift 完整成立时的条件性实际推论；当前未独立认证该扩展**”。在不调用这一推广的情况下，前轮基于标准 BV 与一级筛的系数 4 仍是可使用的基础界。这个状态修正不否定已经核对的 Euler 系数、分数卷积与奇偶代数身份，也不声称 H_FR^shift 一定错误。

## 30.9 新的实际单边接口与后续义务

对第 28–29 轮的真实剩余三元组域 𝒯_{N,J}，定义归一化奇偶分量 k^±_{N,J}，并令 σ_{N,J}=k^+_{N,J}−k^-_{N,J}，则 k_{N,J}=k^++k^-=2k^-+σ 为精确恒等式。式 (30.10) 允许用 (-1)^ωF_δ 替换 σ 的倒数 Ratios 系数，所耗误差比任意 t 的负幂更小。

因此未来可以二选一：直接验证原有限实际二次型的 1/t 单边上界；或对 σ_{N,J} 及 k^-_{N,J} 建立真正不同来源的有符号和正上界，使 2k^-+σ 严格低于原目标。若仅分别使用粗非负筛上界，式 (30.15) 显示零质量参考族仍可能存活。

```math
\begin{gathered}
J_*=\lceil4\log t+4\log\log t\rceil,\qquad
k_{N,J_*}=\frac{\mathcal K_{N,J_*}^{\rm pr}}{NS},\\
\boxed{\quad
k_{N,J_*}\le
\frac{r_N}{2}+\frac{r_N(J_*+1)-1/12}{t}
\quad\text{仍未证明}.
\quad}
\end{gathered}
\tag{30.19}
```

未获得这条实际单边估计，也未完成全部 karakter／Mellin 极点预算或整数强 Goldbach。新增可验算成果包括 (30.1)–(30.4) 的逐整数身份、(30.9) 的带 C(d) 调和范数、(30.10) 的真实三元组传递、(30.14) 的自然尺度测度极限，以及 (30.15) 的奇偶／分布水平两项损失分解。

## 30.10 检查记录与下一轮目标

利用独立的符号因数分解检验 n≤400 的逐整数逆权身份、非负性与乘法因子；对 v=0.2,0.5,1,2 计算 ϑ_crit(v)，均严格大于 1。这些有限检查只验证代数实现，不能充当解析均匀误差的证明。前轮的普通双素数筛与调和上界被作为本轮实际转移输入；其假设和适用域明确保留。下轮优先尝试实质有符号估计，并单独审查 H_FR^shift，而非继续仅提高一级非负上界常数。

