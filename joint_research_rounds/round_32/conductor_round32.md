# R32 导子线：重标定频率采样、谱稀疏化与真实方向的准确费用

2026-12-08，Asia/Shanghai。继承 R31；不修改原权、坏盒、已支付来源或逐偶数量词。

**强哥德巴赫仍未证明。** 本轮继续处理 R31 的全频率支撑障碍，实际尝试随机数值线性代数、重要性采样、无放回采样和正半定谱稀疏化。新结论是原算术矩阵的精确方差公式及按原误差门校准的成本；没有把算法保真当成相位抵消。

## 1. 原矩阵与真正需要的误差尺度

保留 \(x=2N/3\)、\(u\in(.28,.285]\)、\(v\in(.29,.295]\)、\(\Gamma\in(.51,.55]\)。在原共同完整真素数矩形中，记
\[
a=|A|\le b=|B|,\qquad K(s,t)=e_c(\nu\bar s\bar t).
\tag{32.C1}
\]
一般有限恒等式只要求 \(A,B\subset U_c\) 非空且标签模 c 不重复。原子的 c=qf；本轮指数校准先取真实子分支 f=1、q=pr，p,r 位于原两素数窗且不整除 N、h=1，故 \(\nu=-N\) 为单位。固定浅因子与其它 h 不能从这个子分支自动支付。

R31 已给
\[
K=UV,\qquad U=c^{-1/2}P_AJ\mathcal S_\nu,\quad V=F^*P_B.
\tag{32.C2}
\]
这里将 \(P_A,P_B\) 视为到原坐标空间的选择/嵌入，故 U 为 \(a\times c\)、V 为 \(c\times b\)。F 是归一化 Fourier 矩阵，J 在单位坐标逆置，\(\mathcal S_\nu(m,n)=S(\nu m,n;c)\)。令 \(u_j=Ue_j\)、\(v_j=e_j^*V\)，则 \(K=\sum_{j\bmod c}u_jv_j\)。

原外层有约 \(x^{\Gamma+o(1)}\) 个模数，任意模长不超过1的两列权范数积为 \(x^{(u+v)/2+o(1)}\)。若另记待支付重组费用为 \(\omega\ge0\)，均匀算子误差 \(\sigma=x^\zeta\) 的总价为
\[
x^{\Gamma+(u+v)/2+\zeta+\omega+o(1)}.
\tag{32.C3}
\]
为了留下严格幂节省，需 \(\zeta<1-\Gamma-(u+v)/2-\omega\)。上角是
\[
\zeta<4/25-\omega=.16-\omega.
\tag{32.C4}
\]
本轮按这个实际较宽的误差门定价，不强求更高的随机矩阵噪声尺度 \(\sqrt b=x^{.1475+o(1)}\)。
实际留出严格余量时取 \(\zeta=.16-\omega-\delta\)，其中 \(\delta>0\) 固定；下文 .525 与 .23 都是 \(\delta\downarrow0\) 的边界指数，实际样本指数另加 \(2\delta\)。

## 2. 原频率分解的三个准确质量

### 引理 32.C1

对所有 j，
\[
\|v_j\|_2^2=b/c,\qquad
\sum_j\|u_j\|_2^2=a\varphi(c),\qquad
\|K\|_F^2=ab.
\tag{32.C5}
\]
这些等式不要求 \(\nu\) 为单位。

证明：V 每个元素模为 \(c^{-1/2}\)，给第一式。对任意单位行 m，
\[
\sum_{n\bmod c}|S(\nu m,n;c)|^2
=\sum_{z,z'\in U_c}e_c(\nu m(z-z'))
\sum_n e_c(n(\bar z-\bar z'))
=c\varphi(c).
\]
只保留 z=z'，再乘 U 的归一化 \(c^{-1}\) 并求 a 行，得第二式。K 的 ab 项均为单位模，得第三式。

若 \((\nu,c)=1\)，由 \(\mathcal S_\nu=cF_\nu JF\) 且 \(F_\nu\) 酉，
\[
\|U\|_{2\to2}\le\sqrt c,\qquad V^*V=I_b.
\tag{32.C6}
\]

## 3. 重标定随机采样确实绕开硬截断，但方差不能省略

R31 的 \(\|(I-P_R)V\|\ge\sqrt{1-|R|/c}\) 只针对不重标定的硬截断。数值线性代数采用另一种合法构造：独立均匀抽取 \(\xi_1,\ldots,\xi_m\in\mathbb Z/c\mathbb Z\)，定义
\[
\widehat K_m=\frac c m\sum_{\ell=1}^m u_{\xi_\ell}v_{\xi_\ell}.
\tag{32.C7}
\]
它是原 K 的无偏估计；原算术矩阵没有被假设为随机矩阵。

### 定理 32.C2：准确的乘积采样费用

\[
\boxed{\mathbb E\|\widehat K_m-K\|_F^2
=\frac{ab(\varphi(c)-1)}m.}
\tag{32.C8}
\]
因此
\[
\boxed{\mathbb E\|\widehat K_m-K\|_{2\to2}^2
\ge\frac{b(\varphi(c)-1)}m.}
\tag{32.C9}
\]

证明：对任意独立同分布的 Hilbert 空间值 X，m 个样本均值的均方误差为 \((\mathbb E\|X\|^2-\|\mathbb EX\|^2)/m\)。取 \(X=c\,u_\xi v_\xi\)，其二阶矩是
\[
c\sum_j\|u_j\|^2\|v_j\|^2
=b\sum_j\|u_j\|^2=ab\varphi(c).
\]
减去 \(\|K\|_F^2=ab\) 即得第一式。每个误差矩阵秩至多 a，所以 \(\|E\|_F^2\le a\|E\|^2\)，给第二式。

这属于经典矩阵乘积采样机制 [1]；本轮新增的是把原 Kloosterman 完成矩阵代入后得到准确算术常数 \(\varphi(c)-1\)，并按原来源尺度定价。

### 输入子空间保真不能代替输出乘积保真

用相同抽样构造
\[
\widehat G_m=\frac c m\sum_{\ell=1}^m v_{\xi_\ell}^*v_{\xi_\ell}.
\]
同一计算给
\[
\mathbb E\widehat G_m=I_b,\qquad
\mathbb E\|\widehat G_m-I_b\|_F^2=\frac{b(b-1)}m.
\tag{32.C10}
\]
矩阵 Chernoff [2] 可在 \(m\gg \epsilon^{-2}b\log(b/\delta)\) 时以高概率保留 V 的全部输入范数。其单次 PSD 矩阵是 \(c\,v_j^*v_j\)，范数准确为 b、均值为 \(I_b\)。但 \(\widehat G_m\approx I_b\) 不推出 \(UDV\approx UV\) 具有同样绝对误差；(32.C8) 中控制的是规模 c 而非 b。若用 \(I=\widehat G_m^{-1}V^*DV\) 重构 V，则 \(UV\) 又出现在完整重构算子内，没有取得新的原和估计。

## 4. 重要性采样和无放回采样也实际继续计算过

### 4.1 任意独立重要性分布

取 \(p_j>0\) 于全部非零 \(u_jv_j\)，\(\sum p_j=1\)，按 p 独立采样并用 \(1/p_j\) 重标定。准确公式为
\[
\mathbb E\|\widehat K_{p,m}-K\|_F^2
=\frac1m\left(\sum_j\frac{\|u_j\|^2\|v_j\|^2}{p_j}-ab\right).
\tag{32.C11}
\]
零项可给零概率。Cauchy–Schwarz 给全部 p 中的最优值
\[
\boxed{\frac1m
\left(\frac bc\left(\sum_j\|u_j\|\right)^2-ab\right),}
\tag{32.C12}
\]
由 \(p_j\propto\|u_j\|\) 达到；这没有把均匀抽样的失败扩大为任意概率的失败。

单位分子时，经典 Weil 界 \(|S(\nu\bar s,j;c)|\le\tau(c)\sqrt c\) 给 \(\max_j\|u_j\|\le\tau(c)\sqrt a\)。结合 (32.C5)，
\[
\sum_j\|u_j\|\ge \frac{a\varphi(c)}{\tau(c)\sqrt a}.
\]
所以每个这种独立重要性采样都满足
\[
\boxed{
\mathbb E\|\widehat K_{p,m}-K\|^2
\ge\frac bm\left(\frac{\varphi(c)^2}{c\,\tau(c)^2}-1\right).
}
\tag{32.C13}
\]
若右侧为负仅取零下界。对原 q=pr 子分支，\(\tau(c)=4\)、\(\varphi(c)=c^{1+o(1)}\)，因此改变概率不能改善这个必要费用的主幂。Weil 界的单位分子条件没有被删除。

### 4.2 均匀无放回抽样

均匀选择恰 m 个不同频率，仍用 c/m 重标定，则
\[
\boxed{
\mathbb E\|\widehat K_m^{\rm nr}-K\|_F^2
=\frac{ab(\varphi(c)-1)}m\frac{c-m}{c-1}.
}
\tag{32.C14}
\]
证明：每个频率的入选概率为 m/c，两不同频率同时入选概率为 \(m(m-1)/(c(c-1))\)；展开平方并分别合并对角、交叉项。m=c 时费用准确为0，m=o(c) 时主幂与 (32.C8) 相同。

算子均方误差要不超过 \(\sigma^2\)，一个必要条件是
\[
m\ge
\frac{cb(\varphi(c)-1)}
{(c-1)\sigma^2+b(\varphi(c)-1)}.
\tag{32.C15}
\]
这不是无放回非均匀、自适应或特制确定性求积的普遍下界。

## 5. 按原坏盒结账：不是所有压缩都被否定

对完整真素数窗 \(a=x^{u-o(1)},b=x^{v-o(1)}\) 和原 q=pr，
若要用有放回独立采样（含任意重要性分布）的均方误差控制来保证算子误差 \(\sigma=x^\zeta\)，则
\[
m\ge x^{\Gamma+v-2\zeta-o(1)}.
\tag{32.C16}
\]
结合 (32.C3)，在上角至少需要
\[
\boxed{m\ge x^{21/40+2\omega-o(1)}
=x^{.525+2\omega-o(1)}.}
\tag{32.C17}
\]
严格幂节省还要求相应严格余量。一般角点的门为 \(3\Gamma+u+2v-2+2\omega\)。
均匀无放回时，若 \(m=o(c)\)，同一主幂下界成立；一般情形只使用准确式 (32.C15)。在 \(\omega+\delta<1/80\) 的本轮小费用范围，\(\zeta>v/2\)，其必要样本量也有 .525+2ω+2δ 的主幂。若误差要求更严，不能从有放回下界推断无放回需要超过 c 个点；m=c 始终准确。

| 抽样规模 | 上角指数 |
|---|---:|
| 一个 \(\sqrt c\) 短频率块 | .275 |
| 原列维数乘对数 | .295+o(1) |
| 原误差门所需的独立采样规模 | 至少 .525+2ω−o(1) |
| 完整频率数 c | .55 |

因此，“嵌入只需约 b 个样本，所以原和也可压成约 b 个频率”的接法停止。这里仍允许比 c 节省一个小幂；没有证明必须保留全部 c 个频率。

以上下界只约束所声明估计器的均方误差。它既不排除某个幸运样本，也不证明任何确定性频率选择都失败。若希望推出更强的高概率失败，需要另一个分布论证，本轮没有声称得到。

## 6. 确定性 PSD 稀疏化：给了保真定理，尚未给短窗抵消

本节另试 Batson–Spielman–Srivastava 的谱稀疏化 [3]，不沿用随机采样下界来否定它。设 \((\nu,c)=1\)，令
\[
z_j=\begin{pmatrix}u_j/\sqrt c\\v_j^*\end{pmatrix},\qquad
M=\sum_jz_jz_j^*
=\begin{pmatrix}UU^*/c&K/\sqrt c\\K^*/\sqrt c&I_b\end{pmatrix}.
\tag{32.C18}
\]
由 (32.C6)，\(M\succeq0,\|M\|\le2\)，且 \(b\le\operatorname{rank}M\le a+b\)。

外部实向量定理对 \(\epsilon\in(0,1)\) 给至多 \(\lceil r/\epsilon^2\rceil\) 个非负加权原子，使协方差落在 \((1\pm\epsilon)^2M\) 之间。复值扩展如下：把 Hermitian M 实化成维数2(a+b)的矩阵；每个 \(z_jz_j^*\) 对应两个实秩一原子。稀疏化后，与复结构 J 共轭的结果取平均，同一频率的两个权变成其平均。原子仍是原来的复 \(z_jz_j^*\)，非零频率数至多原实原子数，因此至多 \(\lceil2r/\epsilon^2\rceil\)。Loewner 界因共轭和平均保留。

从而存在非负 \(\lambda_j\)，支持数 \(O((a+b)/\epsilon^2)\)，使
\[
\left\|\sum_j\lambda_j u_jv_j-K\right\|
\le6\epsilon\sqrt c.
\tag{32.C19}
\]
最后一步只需取 (32.C18) 的非对角块；全矩阵差范数至多 \((2\epsilon+\epsilon^2)\|M\|\le6\epsilon\)。

取 \(\epsilon=\sigma/(6\sqrt c)\)，外部定理给出的充分支持保证为
\[
O((a+b)c/\sigma^2).
\tag{32.C20}
\]
上角边界主幂同样是 .525，实际严格余量另加 \(2\omega+2\delta\)。**这是通用定理的保证规模，不是最优确定性支持数的必要下界。** 同时它不保证频率落在一个短区间，也不提供适配原短块 Kloosterman 定理的权范数。

更根本地，稀疏化保留的是包含未知 \(K/\sqrt c\) 的完整 M。它保证 \(\widetilde K\) 接近 K，不保证 \(\widetilde K\) 小。把“保真”直接当作“消去”仍然缺一个独立带符号估计。

## 7. 再转到固定真实方向：样本更少，但均值问题仍在

为了避免把任意方向算子条件当成唯一入口，本节固定原方向 \(\alpha,\beta\)，暂归一化 \(\|\alpha\|=\|\beta\|=1\)。令
\[
z_j=(\alpha^*u_j)(v_j\beta),\quad
S=\sum_jz_j=\alpha^*K\beta,\quad L=\sum_j|z_j|.
\]
若 L=0，则 S=0；否则按 \(p_j=|z_j|/L\) 独立抽样，复标量估计的准确方差为
\[
\boxed{\mathbb E|\widehat S_m-S|^2=(L^2-|S|^2)/m.}
\tag{32.C21}
\]
由 Cauchy–Schwarz，
\[
L\le\|U^*\alpha\|\,\|V\beta\|\le\sqrt c.
\tag{32.C22}
\]
因此均方精度 \(\sigma=x^\zeta\) 的充分样本量 \(m\gg c/\sigma^2\)，上角为 \(x^{.23+2\omega+2\delta}\)。在 \(\omega+\delta<9/400\) 时，这确实小于一个 \(\sqrt c\) 短窗的基数，表明算子版费用不能排除真实方向压缩。

但是 \(\mathbb E\widehat S_m=S\)，并非0；集中不等式只控制围绕原未知 S 的波动。原相位已完整保留在 \(z_j/|z_j|\) 中。三角估计只给 L，仍可达到 \(\sqrt c\)。所选频率也未被保证形成短区间。当前没有独立估计 \(\widehat S_m\) 的有符号均值；若直接要求它小，就只是原 S 小的近似改写。

重启需要：对实际 \(\alpha,\beta\) 的采样相位或选择后带权频率族，给出独立、非循环且付清费用的抵消估计；不是再调集中概率。

## 8. 停止信号与证据边界

| 节点 | 本轮结果 | 停止/重启条件 |
|---|---|---|
| C32-FRAME | 输入子空间可以被重标定嵌入，质量 (32.C10) 准确 | 输入保真不能替代乘积误差 |
| C32-VARIANCE | 原矩阵均匀、任意独立重要性和均匀无放回的费用已精确化 | .525 门排除约 b 或单短块规模的所述均方方法 |
| C32-BSS | 复 PSD 保真可由实定理合法迁移 | 不保证短窗、合格权范数或带符号小均值 |
| C32-DIRECTION | 固定方向可用 .23 级抽样近似 | 仍需独立估计原均值；不能把集中当抵消 |

本轮有限证书验证准确圆分多项式中的矩阵质量、全部样本枚举的方差、无放回校正、实化复结构及有理指数。外部 Chernoff、Weil、BSS 没有在本项目重新形式化；一般局部结论由本文证明及明确外部输入支持。未运行 Lean。

十阶中心矩 \(\sum_q\operatorname{tr}(E_q^{10})\ll x^{\Gamma+6u+5v+\varepsilon}\)、原谱源桥、全部导子误差和每个偶数正性保持开放。R25 .00000401 Q_N 仍只扣一次，.000191335 Q_N 仍是未证目标；本轮新增完整数值价格为0。

## 原始来源

1. Drineas–Kannan，FOCS 2001 论文原稿 §§2–3、Lemmas 1–4、7；及 Drineas–Kannan–Mahoney，SIAM J. Comput. 36 (2006), 132–157，DOI 10.1137/S0097539704442684。https://www.cs.princeton.edu/courses/archive/spr04/cos598B/bib/DrineasK-montecarlo.pdf ；https://perso.ens-lyon.fr/loris.marchal/docs-data-aware/papers/paper9.pdf
2. Tropp，User-Friendly Tail Bounds for Sums of Random Matrices，Found. Comput. Math. 12 (2012), 389–434；Theorem 5.1 / Corollary 5.2 的矩阵 Chernoff。https://doi.org/10.1007/s10208-011-9099-z
3. Batson–Spielman–Srivastava，Twice-Ramanujan Sparsifiers，SIAM Review 56 (2014), 315–334，Theorem 1.2 及其从 Theorem 3.1 的归约。https://cs-www.cs.yale.edu/homes/spielman/PAPERS/sirev56-2_315.pdf ；arXiv:0808.0163v3 的 Theorem 3.1 是等价缩放版本，版本编号不混用。
4. R31 conductor_round31.md 的准确完成恒等式；经典 Kloosterman Weil 界的 gcd 与 divisor 因子沿用其中已核读的 Pascadi 原文。
