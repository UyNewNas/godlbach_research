# R32 补充：保留频率平均的大平方尾估计，以及仍不足的幂次

日期：2026-12-08，Asia/Shanghai。本文是谱路线 (32.SQTAIL) 的一个独立尝试，不改变该路线的原包络、投影或权。结论是一个合法上界及其准确停止范围，强哥德巴赫未证明。

## 1. 保留 d、n、h 平均的正计数

采用谱稿的 T≈X^(7/40)、M≈X^(1/2)、H≈X^(13/40)、L=p/H≈X^(13/40)、p≈X^(13/20)、B=TM。固定一个 dyadic 大素数平方区间 ℓ∈[K,2K)，其中 X^ζ≤K≤C√M，ζ>0 固定。设

\[
b_n=\sum_{\substack{K\le\ell<2K\\\ell\ {\rm prime}}}1_{\ell^2\mid n},
\qquad n\in[cM,CM].
\]

则
\[
\sum_n b_n\ll M/K,\qquad
\sum_n b_n^2\ll_\zeta M/K. \tag{SQ.1}
\]
第一式逐 ℓ 计倍数；第二式使用不同 ℓ² 的乘积整除 n，因而 b_n≤log(CM)/(2log K)≪ζ1。没有假设平方除数事件独立。

实际正权 HΦ(d/T,n/M,h/L) 可用固定的非负分离包络
\[
C_AH\,1_{d\le C T}\,1_{cM\le n\le CM}(1+|h|/L)^{-A}
\]
主控。Λ 的真素数部分 log d 仍保留；这一步只用于上界，常数不是原主项的系数1。

先取 |h|≤C'L。令 a_d=(log d)1_{d\in\mathbb P\cap[cT,CT]}，c_h=1_{0<|h|\le C'L}。所有 d,n 小于 p，h=0(p) 的项仍排除。对任意 r∈U_p，研究

\[
C_r(K)=\sum_{d,n,h}a_d b_n c_h\,1_{h\equiv rdn\ (p)}. \tag{SQ.2}
\]

## 2. 乘法能量与四—二—四次 Hölder

对单位群上的序列 a，记
\[
\mathcal E(a)=\sum_{v\in U_p}
\left|\sum_{d_1d_2\equiv v(p)}a_{d_1}a_{d_2}\right|^2.
\]
字符正交给
\[
\frac1{p-1}\sum_\chi|\widehat a(\chi)|^4=\mathcal E(a).
\]

由于 T²<p，d_1d_2 的同余可以用有界正整数乘积及除数数目控制，得到
\[
\mathcal E(a)\ll_\varepsilon T^2X^\varepsilon.
\]
这里 log d 的四次费用吸收到任意固定 X^ε，且可直接以整个整数区间主控真素数子集。

同理，h 的正负号只改变固定常数；因 L²≈p，
\[
\mathcal E(c)\ll_\varepsilon L^2X^\varepsilon. \tag{SQ.3}
\]
具体地，每个非零乘积剩余类内有 O(1+L²/p) 个可能整数乘积，每个整数的有序因子数≪εX^ε。乘积表示总数 O(L²)，所以能量至多 Oε(L²(1+L²/p)X^ε)。这是整数除数界，不要求把 h 看成随机变量。

对 (SQ.2) 作乘法字符展开。主字符贡献
\[
\ll TML/(pK).
\]
其余字符同时保留 d、n、h 的平均，以 Hölder 指数 (4,2,4)、Parseval 和 (SQ.1)–(SQ.3)，得到

\[
\boxed{C_r(K)\ll_{\varepsilon,\zeta}
\frac{TML}{pK}+
\left(\frac{TML}{K}\right)^{1/2}X^\varepsilon.} \tag{SQ.4}
\]

没有逐 h 取绝对值；代价来自三个实际变量的能量估计。该式也可从非主字符准确中心化后的四阶/二阶矩得到，不需要任何未知算术下界。

## 3. Schwartz 尾与原尺度付款

对 h 的 dyadic 区间 |h|≈2^jL，(SQ.3) 换成
\[
\mathcal E(c_j)\ll_\varepsilon (2^jL)^2
(1+(2^jL)^2/p)X^\varepsilon.
\]
固定足够大的 Schwartz 阶 A 可以求和这些费用。|h|≥p/4 的尾可逐 d,n 作平凡估计：每个指定剩余类上的尾≪A(L/p)^A，乘 HB 后小于任意所需固定幂。故恢复原 H 幅度后，dyadic ℓ 块满足

\[
\boxed{\mathcal R_K(r,\tau_*)
\ll_{\varepsilon,\zeta}\frac BK+
X^{33/40+\varepsilon}K^{-1/2}.} \tag{SQ.5}
\]

对 K≥Z_0 的 dyadic 块求和仍有同形上界，以最小 K=Z_0 控制。它可与无平方自由限制的逐行 cap O(B) 合并，但这不能给原所需 U/4 的准确小常数。

设 K=X^κ。为了使第二项为 o(B)，这个上界需要
\[
\frac{33}{40}-\frac\kappa2<\frac{27}{40},
\qquad\text{即}\qquad \kappa>\frac3{10}. \tag{SQ.6}
\]
实际平方因子范围只有 κ≤1/4；即使在顶端，第二项指数也为
\[
33/40-1/8=7/10>27/40,
\]
仍差1/40。对于谱稿能处理的小平方截断 ζ<1/120，差距更大。

**停止信号：** 普通除数能量加 (4,2,4) Hölder 虽保留 h 平均，但其已证明价格不能给逐行大平方尾 o(B)。这是对这套估计的停止，不是实际尾的下界，也不排除更精细的相关矩或特殊平方结构带来的改进。

## 4. 直接接现成平方自由分布定理的核查

本轮实际查读以下一手定理，未仅依据标题准入：

- Nunes，arXiv:1602.00311v1，Theorem 1.1 要求 q≤Y^(13/19−ε)，Theorem 1.2 则对特定完成核 K_2(mn²) 给界，并有 M≤N²、MN²<q²、一个系数序列与一个完整区间等前提。这里的 Y 是外部论文计数上限，与本项目高行切点 Y 不同。当前 n 长度 M_i 满足 p=M_i^(13/10)>M_i，逐 d,h 的单剩余类渐近不能套用。本文没有完成到其特殊 K_2 核的原权变换，不登记为尾已付。
- Mangerel，Forum of Mathematics, Sigma 9 (2021), e72，Theorem 1.1 要求模数平方自由且 Y^η-smooth，η<1/522，并有 q≤Y^(196/261−ε)。当前模数本身是 p，既无所需光滑分解，单 n 长度也不在范围内。其平方除数 Poisson 和 cohomology 机制提供研究方向，不能自动供应当前统一 r 的结论。
- 谱稿另外核读 Nunes arXiv:1605.03347v1，勿与前一个论文版本或指数混用。其单剩余类盒上界在逐 h 绝对求和后仍不过本轮幂次门，详见谱线来源卡。

原始链接：
https://arxiv.org/pdf/1602.00311
https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/squarefree-integers-in-arithmetic-progressions-to-smooth-moduli/775AB0CC7F91196125280810A63F0FD1

该补稿新算术输入只含普通除数界、字符正交、Hölder 和原固定 Schwartz 包络。外部定理仅用于核查进一步接入条件，没有据它们宣布任何新全局误差为零。

