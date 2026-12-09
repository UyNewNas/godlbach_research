# R36 Ratios：原 core 的确定包络、下亏损二阶量与四全异剩余域

日期：2026-12-09（Asia/Shanghai）。基线：`UyNewNas/godlbach_research@9802c0750a999fc4865bd2b3ed5a9f4c0fe0cbed`，联合 R35 后继续；R35 及远端均不修改。

**本轮没有证明原 ABS、带符号纤维能量或强哥德巴赫。** 新增内容是实际原源上的一个可核验缩减：给所有 `c≤N^(2/3)` 建立不含未知供应量的上筛包络；用它保留原标签地控制坏 core；再把一个充分的未选择二阶供应量中全部粗素因子重合项付为小量。剩下的是同一固定 N 下，四个互异粗素数与两个真实反射素数的中心化相关组合。这个组合尚无无条件算术估计。

与 R35 的区别：不再分析一般矩阵掩码或其分离范数。这里的包络及重合项估计直接作用于原 `N-crs` 支集，整个 core 域保留；没有未知 `A_c` 分母，没有由 `B_c<ηA_c` 决定的误差测试权。代价是充分条件可能比原 ABS 强，不能将换接口本身记作 ABS 已支付。

## 1. 不变的源、标签和目标

固定充分大的偶数 N，写
\[
\alpha=8/27,\quad\beta=19/27,\quad a_0=\beta-\alpha=11/27,
\quad L=\log N,
\]
\[
t=16\log L,\quad\delta=t/L,\quad v=4\log t,
\quad y=e^{v/\delta},\quad u=t/v,
\quad\ell=\log u,\quad\eta=\ell^{-A_0},\quad A_0>0.
\]
定义
\[
f_\delta(n)=\prod_{p\mid n}(1-p^{-\delta}),
\qquad
\Omega_N=\{m:N-m\in[\alpha N,\beta N]\cap\mathbb P,
\ \mu^2(m)=1,\ (m,N)=1\},
\]
\[
\omega_m=\log(N-m)f_\delta(m),\qquad Z_N=\sum_{m\in\Omega_N}\omega_m.
\]
本轮仅在归一化费用时引用 R29 的冻结上游结论
\[
Z_N=h_N\delta N\mathfrak S(N),\quad h_N\to11/27,
\qquad Z_N\gg tN/L.\tag{36.1}
\]
这不是本轮重新证明的结论。下文有限恒等式和未归一化上界不依赖它。

令
\[
\mathcal C_N=\{1<c\le D:\mu^2(c)=1,\ (c,N)=1\},
\qquad 1<D\le N^{2/3}.
\]
若原切口还排除某些 core，其原标签置零；取这个更大确定集合只使正上界更强。对每个 c 保留
\[
A_c=\sum_{q>y\ {\mathrm{prime}}:\ cq\in\Omega_N}\omega_{cq},
\quad
B_c=\sum_{y<r<s\ {\mathrm{prime}}:\ crs\in\Omega_N}\omega_{crs},
\]
\[
A_c^\kappa=\sum_{q>y\ {\mathrm{prime}}:\ cq\in\Omega_N}
\omega_{cq}w_N(N-cq)\frac{\log q}{\log(cq)}\chi_N(N-cq,c,q).
\]
沿用原 `0≤w_N,χ_N≤1`，以及
\[
k_c=\#\{p>y:p\mid c\},\qquad J_c=(k_c+2)(k_c+3)/2,
\]
\[
\rho_c=1-\frac{\log c}{\log(\beta N)},
\qquad 0\le A_c^\kappa\le\rho_c A_c\le A_c.
\]
原目标为
\[
G_{\rm bad}:=\sum_{B_c<\eta A_c}\frac{A_c^\kappa}{J_c}
=o(Z_N/\ell^2).\tag{36.ABS}
\]
原完整小因子历史 X、中央窗、互素、平方自由、所有标签重数均没有改动。N 在所有以下求和中固定；没有对 N 再取平均。

## 2. 全部可变 core 上的显式正包络

写
\[
x_c=N/c,\quad h_c=\log x_c,\quad u_c=h_c/\log y,
\quad \sigma_c=\log(u_c-1).
\]
由于 `N^(1/3)≤x_c<N`，充分大 N 时一致有
\[
u/3\le u_c\le u,\qquad
\sigma_c=\ell+O(1)>0.\tag{36.2}
\]
在本轮参考量中使用变化的 `σ_c`，不把全部余因子尺度默认为 N。设
\[
\mathfrak S_2(cN)=2C_2\prod_{\substack{p\mid cN\\p>2}}\frac{p-1}{p-2},
\qquad C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)>0,
\]
\[
\boxed{m_c=a_0 f_\delta(c)\mathfrak S_2(cN)\frac{x_c}{h_c}>0.}\tag{36.3}
\]
`m_c` 是显式参考量，不声称等于 `A_c` 的期望或渐近；同样，`σ_c m_c` 不是已经证明的 B 主项。`a_0` 保留窗口长度，`σ_c` 反映裸恰二粗素因子计数的自然尺度；下文充分条件不依赖这一启发的正确性。

### 定理36.1：包络对全部 c 一致

存在绝对常数 `C_E≥1`，使充分大偶数 N 和全部 `c∈C_N` 满足
\[
\boxed{A_c\le C_E m_c.}\tag{36.4}
\]

**证明。** 先上界区间 `q∈[αx_c,βx_c]` 中 q 与 `N-cq` 同为素数的个数 `a_c`；删除原额外限制只会增加这个非负计数。

对 `F(q)=q(N-cq)`，令 `ν(p)` 为模 p 根数。由 `(c,N)=1` 及 N 偶，逐素数准确有
\[
\nu(p)=\begin{cases}1,&p\mid cN,\\2,&p\nmid cN.\end{cases}\tag{36.5}
\]
特别地 `ν(2)=1<2`。对平方自由 d，CRT 给 `ν(d)=∏_{p|d}ν(p)`；每个模 d 根类在一个整数区间中的计数误差至多1，完全独立于 c、N 的系数大小。

这里可使用 Green–Tao [S1] §7 Lemmas 7.7–7.8 的有限 Selberg 权，但为避免把固定多项式参数偷换成增长参数，直接给出所需有限计算。对平方自由 d 记
\[
a(d)=\nu(d)/d,\quad g(d)=\prod_{p\mid d}\frac{a(p)}{1-a(p)},
\quad G(z)=\sum_{d\le z}\mu^2(d)g(d).
\]
所有和仅在平方自由数上。取 `z=floor(x_c^(1/8))`，
\[
\lambda_d=\frac{\mu(d)}{G(z)}
\prod_{p\mid d}(1-a(p))^{-1}
\sum_{\substack{b\le z/d\\(b,d)=1}}\mu^2(b)g(b).
\tag{36.6}
\]
则 `λ_1=1`、`|λ_d|≤1`，且
\[
\sum_{d,e\le z}\lambda_d\lambda_e a([d,e])=G(z)^{-1}.\tag{36.7}
\]
简要自足核对如下：令 `Y_r=Σ_{r|d}a(d)λ_d`，利用
`1/a((d,e))=Σ_{r|(d,e)}1/g(r)`，左边化为 `Σ_r Y_r²/g(r)`。
约束 `λ_1=Σ_r μ(r)Y_r=1` 的最小值由 Cauchy 给 `1/G(z)`，取 `Y_r=μ(r)g(r)/G(z)` 后反演即为 (36.6)。又
\[
G(z)=\sum_{b\mid d}g(b)G_d(z/b)
\ge G_d(z/d)\prod_{p\mid d}(1-a(p))^{-1}
\]
证明 `|λ_d|≤1`。这里 `G_d(w)=Σ_{n≤w,(n,d)=1}μ²(n)g(n)`。

对上述两枚均大于 z 的素数，`Σ_{d|F(q),d≤z}λ_d=1`。平方上筛及 (36.7) 因而给
\[
a_c\le\frac{a_0x_c}{G(z)}
 +O\!\left(\sum_{d,e\le z}\nu([d,e])\right)
\le\frac{a_0x_c}{G(z)}+O(z^4).\tag{36.8}
\]
最后一个粗误差界只用了 `ν([d,e])≤[d,e]≤de`，故无隐藏判别式或移动 a 常数。

还需一致的 `G(z)≫(log z)²/S_2(cN)`。这里也可直接证明。取小的绝对常数 κ，令 `w=z^κ`，在有限乘积 `P=∏_{p≤w}(1+g(p))` 的展开中，以概率 `a(p)` 独立选取 p。所选除数 d 的平均 `log d` 至多
`2Σ_{p≤w}log p/p≪log w`。所用粗 Chebyshev 界可由中间二项式系数给 `θ(w)≪w` 后分部求和得到。κ 取足够小后，Markov 给至少一半乘积质量落在 `d≤z`，从而 `G(z)≥P/2`。
另一方面，若 `S_{2,w}` 是 (36.5) 对应的局部奇异乘积，则
\[
P=S_{2,w}^{-1}\prod_{p\le w}(1-1/p)^{-2}
\gg \mathfrak S_2(cN)^{-1}(\log w)^2.
\]
这是因为尾部 `S_2/S_{2,w}` 有绝对正下界，且有限 Euler 乘积 `∏_{p≤w}(1-1/p)^{-1}` 至少为 `Σ_{n≤w}1/n`。全部常数与 c,N 无关。

(36.8) 于是给
\[
a_c\ll \mathfrak S_2(cN)x_c/h_c^2+x_c^{1/2}
\ll\mathfrak S_2(cN)x_c/h_c^2.
\]
对有效 q，原权准确满足 `ω_cq≤L f_δ(c)`。再用 `L/h_c≤3` 即得 (36.4)。证毕。

**素数幂口径。** (36.5) 只声明模 p 根数。若 `p|N`，F 在模 p 有重根，模 `p^j` 根数不能继续写成1；证明没有这样做。Selberg 的 d、e 及其最小公倍数均平方自由，因而所有使用的局部根数恰好已列全。原 `A,B` 始终使用真素数指示函数，没有用 Λ 混入高次素数幂。

## 3. 原选择器的一个确定、可付费用的替代接口

定义原 B 的下亏损量与完整平方量
\[
V_N^-:=\sum_{c\in\mathcal C_N}\frac{\rho_c}{J_cm_c}
 (\sigma_cm_c-B_c)_+^2,
\]
\[
V_N:=\sum_{c\in\mathcal C_N}\frac{\rho_c}{J_cm_c}
 (B_c-\sigma_cm_c)^2.\tag{36.9}
\]
这两个量只含确定 core 权和真实供应 B。对 `A_c=0` 无需除零，也没有按未知坏集合再选误差测试系数。

### 定理36.2：保留全部原标签的下亏损界

令
\[
d_N=\min_{c\in\mathcal C_N}\sigma_c-C_E\eta\sim\ell;
\]
空 core 集合的结论直接为零。充分大 N 有 `d_N>0`，并且
\[
\boxed{G_{\rm bad}\le\frac{C_E}{d_N^2}V_N^-\le
\frac{C_E}{d_N^2}V_N.}\tag{36.10}
\]

**证明。** 在坏 c 上，`B_c<ηA_c≤C_Eηm_c`，所以
`σ_cm_c−B_c>d_Nm_c`。由 `A_c^κ≤C_Eρ_cm_c`，逐项比较即得
\[
\frac{A_c^\kappa}{J_c}\le
\frac{C_E}{d_N^2}\frac{\rho_c}{J_cm_c}
(\sigma_cm_c-B_c)_+^2.
\]
把坏集合外的非负项加回完成证明。原 w、χ、`log q/log(cq)` 的全部作用保留在不等式左边；只是使用已证明的正上界，并未把目标改成无标签量。

因此 `V_N^-=o(Z_N)` 是 (36.ABS) 的充分条件。它不是已得结论，也不是与 ABS 等价的重命名；完整 `V_N=o(Z_N)` 更强，下面只针对这个可展开供应接口支付一部分。

**速率不能放松。** 若后续步骤要求额外 `1/t` 余量，则必须另证 `V_N^-=o(Z_N/t)` 才能从本式得到 `G_bad=o(Z_N/(tℓ²))`。从 `o(Z_N)` 不能自动得到该更强速率。即使证明了后者，也还没有证明原符号纤维能量。

## 4. 真正支付二阶量中的全部重合粗素因子

对每个 c 定义实际无序对集合
\[
\mathcal E_c=\{e=\{r,s\}:y<r<s\text{ prime},\ crs\in\Omega_N\},
\quad b_{c,e}=\omega_{crs},\quad a_c^*=\rho_c/(J_cm_c).
\]
`B_c=Σ_{e∈E_c}b_{c,e}`。其平方中是**有序**对 `(e,e')`，准确分成
\[
D_0=\sum_c a_c^*\sum_{e\in\mathcal E_c}b_{c,e}^2,
\]
\[
D_1=\sum_c a_c^*\sum_{\substack{e,e'\in\mathcal E_c\\e\ne e',\ |e\cap e'|=1}}
b_{c,e}b_{c,e'},
\]
\[
T_4=\sum_c a_c^*\sum_{\substack{e,e'\in\mathcal E_c\\e\cap e'=\varnothing}}
b_{c,e}b_{c,e'}.\tag{36.11}
\]
同一对只能是 D0；两个不同平方自由二素数对只能交于一枚素数或不相交，所以没有第四种情况，也没有漏掉一个交换因子2。

### 定理36.3：重合项在原权下为可忽略量

一致于全部 `D≤N^(2/3)`，
\[
\boxed{D_0\ll N^{2/3}L^3,\qquad D_1\ll NL^4/y.}\tag{36.12}
\]
特别地，由冻结 (36.1)，对每个固定 `B>0`，
\[
\boxed{D_0+D_1=o(Z_N/t^B).}\tag{36.13}
\]

**证明 D0。** 唯一分解使不同 e 产生不同整数 `rs≤βx_c`，故 `#E_c≤βx_c`。原权满足 `0≤b_{c,e}≤L f_δ(c)`，而
\[
m_c\ge a_0(2C_2)f_\delta(c)x_c/h_c.
\]
因此
\[
a_c^*\sum_e b_{c,e}^2
\ll \frac{L^2 f_\delta(c)^2x_c}{m_c}
\ll L^2h_cf_\delta(c)\le L^3.
\]
求和至 D 即得第一式。这个证明甚至不需裸 P2 计数渐近。

**证明 D1。** 两个不同对如共享 r，可唯一写成 `{r,s},{r,s'}`、`s≠s'`；有序 s,s' 正好对应平方展开中的有序边。删除素性、反射条件和互素条件后，s 与 s' 各至多 `βx_c/r` 个。于是
\[
\sum_{\substack{e\ne e'\\|e\cap e'|=1}}b_{c,e}b_{c,e'}
\le L^2f_\delta(c)^2(\beta x_c)^2
\sum_{n>y}\frac1{n^2}
\ll L^2f_\delta(c)^2x_c^2/y.
\]
除以 m，并用 `ρ/J≤1`，得每个 c 的贡献 `≪L³N/(cy)`。再用 `Σ_{c≤D}1/c≤1+log D` 得第二式。

最后
\[
\frac{D_0}{Z_N}\ll N^{-1/3}L^4/t,
\qquad \frac{D_1}{Z_N}\ll L^5/(ty).
\]
由于 `log y=(v/t)L` 且 `(log y)/(log L)→∞`，y 比 L 的任意固定幂增长更快；t 只是 `16log L`。两比值即使再乘任意固定次 t 仍趋零。这证明 (36.13)。证毕。

以上仅在非负上界中丢条件。T4、下面的中心化项及最终目标仍保留所有真实反射素数；不能把这种合法上界删除误用为供应下界。

## 5. 剩余开放门：四全异项必须与一阶项准确中心化

定义
\[
T_1=\sum_c\frac{\rho_c\sigma_c}{J_c}B_c,
\qquad T_0=\sum_c\frac{\rho_c\sigma_c^2}{J_c}m_c,
\]
\[
\boxed{\mathcal R_N=T_4-2T_1+T_0.}\tag{36.14}
\]
由有限展开准确有
\[
\boxed{V_N=D_0+D_1+\mathcal R_N.}\tag{36.15}
\]
因此，对于 `r_N=1`，也对于任意固定 `r_N=t^{-B}`，
\[
V_N=o(r_NZ_N)\quad\Longleftrightarrow\quad
\mathcal R_N=o(r_NZ_N).\tag{36.16}
\]
且自动有 `R_N≥−D0−D1=−o(r_NZ_N)`；供应者实际只需建立它的相应上界。

这是本轮严格缩小的剩余域。其 T4 中完整保留
\[
r,s,r',s'\in\mathbb P,\quad y<r<s,\ y<r'<s',
\quad\{r,s\}\cap\{r',s'\}=\varnothing,
\]
\[
N-crs\in I_N\cap\mathbb P,\qquad N-cr's'\in I_N\cap\mathbb P,
\]
\[
\mu^2(crs)=\mu^2(cr's')=1,\quad
(crs,N)=(cr's',N)=1,
\]
以及两份原 `log(N-cn) f_δ(cn)`。两枚反射素数互异，由唯一分解可知；充分大 y 时它们也大于四枚粗素数。故这是六个实际素数槽位的相关，而不是一个已知单素数 AP 误差。

相较 R32 直接算真实比值二阶矩的未知 `A_c^{-j}` 以及额外素数槽位，这个充分门的权完全显式、没有自适应选择器。**没有证明它更弱或更容易。** 它的实质新增是 (36.4) 的全域合法上界和 (36.12) 对重合域的原权支付；(36.14) 的四全异中心化相关仍然是硬算术供应。只上界 T4 为某个常数倍自然尺度，或者仅知道 T1 的上界，均不能保证三项相消到 `o(Z_N)`。

## 6. 跨领域与分布定理的实际迁移检查

### 6.1 小球方法：有用的是下尾问题的定位，独立采样结论不能制造供应

核读 Mendelson [S2] Definition 2.1、Assumption 2.1、Theorem 2.2。该定理针对闭凸函数类的平方损失经验风险，要求独立样本，以及函数差的定量小球条件；其误差还含两个局部经验过程复杂度参数。这里与 (36.9) 的实际联系是：坏 core 只要求控制非负供应的下亏损，未必需要上尾集中。

但原 B 是固定 N 的确定算术数列。即使人为按质量 `ρ_cm_c/J_c` 独立抽取 core，随机样本也只是估计这个固定数列的总体下亏损；它不会使总体下亏损变小，更不能产生每个充分大 N 的结论。因此本轮只移植“保留单侧平方费用”的确定不等式 (36.10)，没有调用概率定理来支付 V−。原函数族的小球常数及局部复杂度亦未验证。

### 6.2 线性方程素数理论：四全异并不等于有限复杂度

核读 Green–Tao [S3] Lemma 1.6 的有限复杂度判据。当前 `N-crs` 在 `(c,r,s)` 上非线性；若冻结 c,r,r' 以对 s,s' 使用线性形式，则形式中出现
\[
s,\quad N-crs,\quad s',\quad N-cr's'.
\]
每一对 `(s,N-crs)` 的线性部分平行，属于该判据排除的无限复杂度情形。若只冻结四个粗素数而让 c 变化，两枚反射素数又都是 c 的一变量仿射形式，仍为平行情形。另有系数随 N 增长的问题；但即便忽略这一点，有限复杂度准入已经失败。没有将互异素数的组合条件误作线性形式不平行。

### 6.3 真实移动剩余类仍需供应，单素数 AP 定理不足以估计 R

复核 Pascadi [S4] Theorem 1.3 与 Lichtman [S5] Theorem 1.7(1.7)。前者所读版本的 `5/8−ε` 声明允许常数依赖固定 a；后者明确在 `|a|<x^(1+ε)` 一致，所读谱参数给移动水平 `153/256−ε`，权须三重 well-factorable。

原反射条件的共同剩余类仍是 `a=N`。本轮包络证明通过逐类整数计数避免了对固定 a 定理的不当调用；但这没有证明剩余相关。当 `c=N^γ` 时，单素数 AP 输入的形式余因子范围仍只有 `d≤N^(153/256−γ−ε)`。`γ≥153/256` 的父 core 不能由这条来源直接覆盖；本轮没有删去它们。更关键的是，一条关于单个素数在 AP 中的误差，即使移位范围足够，也没有直接给同 N 的两份 `N-crs` 与 `N-cr's'`、原权及三个中心化项的估计。

已搜索恰二素因子 Goldbach、固定中心二阶矩、dispersion、移动剩余类及原式关键词。本轮没有找到可以逐项匹配 (36.14) 的一手无条件供应定理。这是本次检索与核读的结论，不宣称对所有文献作了穷尽否定。

## 7. 精确停止、重开和未支付目标

| 标识 | 状态 | 精确范围或重开条件 |
|---|---|---|
| S36-ENV | 本轮证明 | 全 `1<c≤D≤N^(2/3)` 的 `A_c≤C_E m_c`；只上界，不是 B 下界 |
| S36-OVERLAP | 本轮证明 | 原二阶量的 D0、D1 均为 `o(Z_N/t^B)`，每个固定 B；同 N 与原权不变 |
| S36-LOWER-LOSS | 有限转移已证明，供应未付 | 原 `V_N^-=o(Z_N)` 足够；所需更强速率必须按 (36.10) 另付 |
| S36-DISTINCT | 停止 | 只有给出保留 (36.14) 全权、全 c 和同 N 的 `R_N=o(Z_N)`，或直接较弱 V− 估计，才重开本充分路线；常数倍正上界不足 |
| S36-SMALL-BALL | 停止 | 必须先验证实际算术函数类的小球及复杂度输入，并证明概率量词如何得到固定每个 N；随机重采样不是供应 |
| S36-LINEAR | 停止 | 需要新的平均化变换消除平行形式且支付全部变换费用；“四个互异”本身不满足有限复杂度 |
| S36-MOVING-AP | 停止 | 来源须明确统一于 `a=N≈x`，且处理原完整系数、两反射素数和大 c 剩余域；固定 a、平滑数或任意权替换均不准入 |
| S36-SIGNED | 未支付 | 即使 ABS 关闭，原 `U_N=w_N κ_N μ(B_y)` 的同 X 相邻纤维能量 `D_π(F_N)=o(λ)` 仍须独立控制；本文没有负参数、奇偶相消或 1/t 符号余量结论 |

## 8. 有限证书和来源核对范围

`ratios_round36_certificate.py/json` 只检查本轮新有限代数：实际反射素数关联上的有序对分割、共享因子的整数计数上界、下亏损不等式，以及有限 Selberg 权的有理数恒等式与真实区间余项。采用整数或 Fraction，绝无浮点判定。有限例中的粗阈值、非负有理权另行列明；它们不是原渐近 δ、log 权的数值验证，不用有限 N 冒充 `u→∞`。

来源卡另存 `ratios_round36_sources.json`，核对级别分为原文定理、局部证明或仅检索。具体使用：

- **[S1] Green–Tao**, *Restriction theory of the Selberg sieve, with applications*, JTNB 18(1), 147–182 (2006), DOI `10.5802/jtnb.538`。实读 §7 Lemmas 7.7–7.8、式 (7.16) 和相邻证明；本轮把需要的有限计算写出并独立处理增长系数。[期刊 PDF](https://www.numdam.org/item/JTNB_2006__18_1_147_0.pdf)。
- **[S2] Mendelson**, *Learning without concentration*, COLT/PMLR 35, 25–39 (2014)。实际版本为会议15页 PDF，Definition 2.1、Assumption 2.1、Theorem 2.2 及开篇独立采样框架；没有声称已核读不同的2015期刊版本。[会议原文](https://proceedings.mlr.press/v35/mendelson14.pdf)。
- **[S3] Green–Tao**, *Linear equations in primes*，实际返回 arXiv `math/0606088v2`，2008-04-22；核读 Lemma 1.6、Theorem 1.8 的准入条件与固定复杂度量词。这里只用其线性代数准入判据，不调用历史版本的条件渐近。[实际 PDF](https://arxiv.org/pdf/math/0606088)。
- **[S4] Pascadi**, *On the exponents of distribution of primes and smooth numbers*，`2505.00653v2`，2025-06-29，Definition 1.1、Theorem 1.3；保留权类和 a 依赖。[v2 原文](https://arxiv.org/html/2505.00653v2)。
- **[S5] Lichtman，附录与 Drappeau 合作**, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*，本次 PDF 实际返回 `2309.08522v1`、2023-08-30，Theorem 1.7(1.7)。不把所读 v1 称为最新版本。[实际 PDF](https://arxiv.org/pdf/2309.08522)。

对上述题名/编号作了 correction、erratum 查询。检索中的 Green 2024 erratum 属于 Gowers 逆定理，2014 erratum 属于多项式轨道分布，作者目录并未把它们附在本轮使用的两篇论文上；不能把搜索摘要中的相邻条目误读为本文勘误。对本轮所用有限引理未检出官方修正；这不等于证明不存在修正。未采用第三方证明声称、机器评分或未审预印本作为供应者。

**本轮记账：两个全域正上界及一个严格剩余域缩减已付；四全异中心化算术供应、原 ABS、原符号能量和强哥德巴赫均未付。**
