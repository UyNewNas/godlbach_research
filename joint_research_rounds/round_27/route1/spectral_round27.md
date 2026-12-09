# R27 谱线：先作真实 Fourier 平移平均，支付原尺度四列软窗

日期：2026-12-08，Asia/Shanghai。R26 冻结不改。**强哥德巴赫猜想仍未证明。**

## 0. 新结论与边界

本轮保留四列软窗的实际 Fourier 参数分布，不再先对每一个调制参数取一致上界。对每一个预先固定的物理 Fourier 模式，真实 Poisson 输出区间只覆盖总频率的一个固定宽度条带；Fourier 参数尺度为 `R` 时，该条带质量为 `O(1/R)`。将这项平均放在乘积频率 `ℓ=jh` 的大筛之前，可以保留这个因子。

本稿证明的完整平均母界为

\[
\boxed{\int W_R(t)\|S_{\gamma,\xi(t)}\|_{H^1\ell^2}^{2}\,dt
\ll_\varepsilon (XR)^\varepsilon(1+R\lambda)^{16}
\left(\frac{X^2\Delta^2}{RT^2}
+\frac{X^3\Delta^2}{B^2T}\right).}
\tag{27.1}
\]

这里 `γ` 必须在积分之前固定，`W_R` 是下文明确的 Schwartz 主控，且至少有一个 Fourier 参数。没有把 `sup_γ` 移进积分，也没有断言完整调制母序列逐点具有改进界。

原尺度 `S=X^(3/20)L^(−5)` 对应 `R=P/S=X^(1/5)L^5`、`Rλ=L^11`，故 (27.1) 的主幂为 `71/40`。回到**同一** `F,Q,w`，每个非空带窗项的行能量至多 `X^(123/80+ε)`。空项仍由 R24 的 `X^(127/80+ε)` 支付。因此本轮得到

\[
\boxed{\left|\sum_{\alpha,\beta\in\mathcal A_\square}
M_S^{\rm soft}(\alpha,\beta)\langle v_\alpha,v_\beta\rangle\right|
\ll_\varepsilon X^{127/80+\varepsilon}.}
\tag{27.2}
\]

这是 **R24 已明示同源接口内的尾—尾软窗结论**。与 `X^(128/80)/L` 相比有 `1/80` 幂余量。进一步的一维 Mellin 分离将渐缩过渡费用降到 `θ^(−5/2−ε)`：相对过渡宽度 `θ=X^(−κ), κ<1/40` 仍可付，具体 `κ=1/50` 仍保持 `127/80` 主幂。原硬窗差、尾—主项、完整历史 `W_alpha` 的回接和其余中心化来源仍须分别支付；本稿没有完成这些步骤。

## 1. 冻结公式的怀疑检查

实际读取 R26 最终谱稿、固定 h 独立审计以及 R23 的真实平方尾支持、逆元类聚合和全部内容层费用。R26 谱稿 SHA256 为

`b34efaec94609b791da68cfae9b27c2de29afd549268a348e0a647a294b9df1a`。

复核结果如下。

- R26 固定 h 同态的核确为 `(n,n') gcd(h,[n,n'])`，h 平均的约数界合法；不要求乘 h 后仍保持原分数间距。
- 其单层首项 `X²Δ²/T²·(1+a/b)²/(a⁶b²q⁴)`、次项 `X³Δ²/(B²T)·(1+a/b)²/(a⁴b²q³)` 的代入准确，平方根后的内容求和只有固定对数损失。
- `qA_0=X` 使所有内容层输出支持都平移同一个 `−sX`。采样区间长度保持 `O(X)`，不能把中心位置额外计作区间长度。
- R26 的真实零模反例仍有效。本轮不要求零模逐点消失，也不擅自更换 Q；零模按 Fourier 共振条带的实际质量计费。

未发现需修改冻结 R26 的失效步骤。本轮新的操作次序是：固定模式 → 平均支持覆盖 → 合并乘积频率，而非固定 h 后逐点估计。

### 1.1 记号与实际来源

\[
T=X^{7/40},\quad B=X^{27/40},\quad Q=X^{13/20},\quad
P=B^2/X=X^{7/20},\quad
\Delta=X^{3/20}L^6,\quad \lambda=X\Delta/B^2=\Delta/P.
\]

`N=τX, 1≤τ≤2`。真实原子具有 `D_i=d_i n_i∈[B,2B]`、`d_i∼T` 为素数、Möbius 系数 `μ(n_1)μ(n_2)`、`h_i≡rD_i (mod p)`、`h_1D_2−h_2D_1=pδ`、`0<|δ|≤Δ`。

仍将尾原子精确分成 `ρ_1α_2^sf`、`α_1^sfρ_2`、`ρ_1ρ_2` 三个互斥类别。指定平方尾分母集合 `𝒮⊂[V,2V]` 有 `|𝒮|≪V/T`；真重复素数标签唯一，且指定尾的 `d²|n` 不因下面的单位模 Fourier 因子改变。联合物理系数不要求乘法分离；其逐项界仍是 `X^ε`。真实内容选择 `σ(δ,z_1,z_2)` 保留，不放进允许依赖物理变量的 γ。

在内容层 `abq≤Δ`，

\[
U=B/(bq),\quad V=B/(aq),\quad A_0=X/q,
\quad A=τA_0,\quad H=\Delta/(abq).
\tag{27.3}
\]

层外原系数是 `1/(ab)`，共同输出为 `k=qj`。此 q 是内容变量，绝非采样素数 p。

## 2. 一个带衰减的平移覆盖引理

令 `1≤k≤4`，`t∈R^k`，`R≥1`，并置

\[
W_{R,M}(t)=R^{-k}\prod_{e=1}^k(1+|t_e|/R)^{-M},
\quad s(t)=-\sum_{e=1}^k t_e.
\tag{27.4}
\]

`W` 的总质量是仅依赖 `k,M` 的常数。只为简写省略下标 M；M 是可任意预先选大的固定整数。

### 引理 27.1（平均覆盖）

给定 `J_*>0` 和固定有界区间 I，对任意整数 j、`A_0≥1`、`λ≥0`，若原 M 足够大，则

\[
\int W_{R,M}(t)(1+\lambda\sum_e|t_e|)^{16}
\mathbf1_{j/A_0+s(t)\in I}\,dt
\ll_{I,J_*,k}\frac{(1+R\lambda)^{16}}{R}
\left(1+\frac{|j|}{RA_0}\right)^{-J_*}.
\tag{27.5}
\]

**证明。** 用

\[
1+\lambda\sum_e|t_e|
\le (1+R\lambda)(1+\sum_e|t_e|/R)
\le C_k(1+R\lambda)\prod_e(1+|t_e|/R)
\]

吸收十六次幂。独立尺度 R 的可积多项式衰减密度，其 k 重卷积满足

\[
(w_R*\cdots*w_R)(s)\ll R^{-1}(1+|s|/R)^{-J_*},
\]

只需先将各密度衰减阶数取足够大。这可直接把积分区域按一个 `|t_e|≥|s|/k` 的坐标分成 k 份证明，其余因子积分有界。再在长度 `|I|` 的区间 `I−j/A_0` 上积分。因为 `R≥1` 且 I 固定，得到 (27.5)。证毕。

注意 `k=0` 不满足结论；它没有平均变量，将在最后单列为空项。大 Fourier 尾已包含在 (27.5) 的衰减中，并未把 `|t|≲R` 当作硬截断。

## 3. 第二层固定模式：Poisson 核必须先分离，不能先取 sup

对任意固定联合物理乘子 γ 和固定内容选择，R26 的准确核是

\[
\begin{aligned}
T_{j,\xi}^{(h)}
={}&\sum_{(m,n)=1}\Gamma_{m,n}
 e(-jh\bar m/n)\frac A{mn}
 e(-\xi_1A_0h/(mn))\\
&\qquad\times\int f(v)
g((j+sA_0)/A-v)e(Ahv/(mn))\,dv,
\qquad s=\xi_1+\xi_2.
\end{aligned}
\tag{27.6}
\]

在四窗分解中，`ξ_1,ξ_2` 是 t 坐标的固定系数为 0 或 −1 的线性和，且 `s(t)=−Σt_e`。实际支持满足

\[
w:=j/A_0+s(t)\in(0,4).
\tag{27.7}
\]

### 引理 27.2（逐模式冻结）

在固定规范盒的变量 `(m/U,n/V,w,h/H)` 上分离 (27.6) 的平滑核。存在一组**与 t,j,τ 无关的 Fourier 基底**，模式记为 `ν∈Z^4`，使每个模式的系数满足

\[
|c_\nu(t,τ)|\le C\frac{A_0}{UV}
(1+\lambda\sum_e|t_e|)^8
\prod_{i=1}^4(1+|\nu_i|)^{-2}.
\tag{27.8}
\]

其中 `m,n` 的 Fourier 因子进入固定的 `Γ_{m,n}^{(ν)}`；h 的因子进入固定的 `β_h^{(ν)}`；w 的因子分成 `e(cν_w j/A_0)` 和单位模标量 `e(cν_w s(t))`。因此每个模式需要估计的数列始终是同一个

\[
Z_\ell^{(\nu)}
=\sum_{(m,n)=1}\Gamma_{m,n}^{(\nu)}e(-\ell\bar m/n),
\qquad\ell=jh.
\tag{27.9}
\]

`Z_ℓ^(ν)` 不依赖 t,j,τ；仅其下标依赖 `jh`。各模式的逐项界和指定尾支持与原式相同。

**证明。** 在稍大的固定盒上用固定光滑截断作周期 Fourier 展开，每个变量积分分部两次。规范相位的混合导数一般由 `(1+λ+λΣ|t_e|)^8` 控制，因为 `A_0H/(UV)=λ`；本参数中 `λ=o(1)`，故原相位的 `1+λ` 可由固定常数吸收，得到 (27.8)。测试函数及其固定支撑只付常数。对交换指定尾列时的 reciprocity 实相位，先用 `j/A_0=w−s(t)` 写入同一规范核，其导数也由同一量控制。m,n、h、w 的 Fourier 基底均固定；τ、t 只进入标量 c。外面保留 (27.7) 的指示函数，防止周期延拓在盒外产生虚假支持。证毕。

这里 `β_h` 中的内容系数分离准确沿用 R23 对 `σ(δ,z_1,z_2)` 的反演；本稿只再乘固定 h Fourier 字符。没有允许任意 h 相关的 `Γ_{m,n,h}`，后者会破坏 (27.9) 的共同 `Z_ℓ`。

设 `d_ν=∏(1+|ν_i|)^(−2)`，则 `Σd_ν<∞`。加权 Cauchy 由 (27.8) 给

\[
\begin{aligned}
\left|\sum_{h}T_{j,\xi(t)}^{(h)}\right|^2
\ll {}&\left(\frac{A_0}{UV}\right)^2
(1+\lambda\sum_e|t_e|)^{16}
\mathbf1_{j/A_0+s(t)\in(0,4)}\\
&\times\sum_\nu d_\nu
\left|\sum_{0<|h|\le H}\beta_h^{(\nu)}Z_{jh}^{(\nu)}\right|^2.
\end{aligned}
\tag{27.10}
\]

若允许 Γ 随 t 任意选择，(27.10) 中的固定数列就不存在，本轮平均增益不再由此证明。所有换序发生在上述可求和的非负主控之后。

## 4. 平均后再作乘积频率大筛

固定一个模式 ν，暂略去其标号。由引理 27.1，非零 j 部分至多

\[
\frac{(1+R\lambda)^{16}}R
\sum_{j\ne0}
\left(1+\frac{|j|}{RA_0}\right)^{-J_*}
\left|\sum_{0<|h|\le H}\beta_hZ_{jh}\right|^2.
\tag{27.11}
\]

先 Cauchy 于 h，再令 `ℓ=jh`。对 `ℓ≠0` 的表示重数至多固定倍数的约数函数；并且 `|h|≤H` 给

\[
\left(1+\frac{|j|}{RA_0}\right)^{-J_*}
\le \left(1+\frac{|\ell|}{RA_0H}\right)^{-J_*}.
\]

故

\[
\begin{aligned}
&\sum_{j\ne0}(1+|j|/(RA_0))^{-J_*}
\left|\sum_h\beta_h Z_{jh}\right|^2\\
&\qquad\ll_\varepsilon H(XR)^\varepsilon
\sum_{\ell\ne0}(1+|\ell|/(RA_0H))^{-J_*+\varepsilon}|Z_\ell|^2.
\end{aligned}
\tag{27.12}
\]

对右侧按 `|ℓ|≤2^m RA_0H` 作二进层划分，R23 的总近邻大筛 (23.18) 给

\[
\sum_{\ell\ne0}(1+|\ell|/(RA_0H))^{-J_*+\varepsilon}|Z_\ell|^2
\ll_\varepsilon X^\varepsilon(1+U/V)^2
\left(\frac{V^4}{T^2}+\frac{RA_0HV^2}{T}\right).
\tag{27.13}
\]

只需固定 `J_*>3` 并重新命名 ε。这里 R23 先聚合同一逆元类，再对非负近邻数放大全剩余类；不要求 Γ 可分离，不把真素数标签换成任意整数后取消符号。

### 4.1 全部内容层，非零输出

乘回原 `a^(−2)b^(−2)(A_0/(UV))²` 和 (27.11) 的 `1/R`，单层非零能量是

\[
\begin{aligned}
E_{abq}^{\ne0}\ll{}&(XR)^\varepsilon(1+R\lambda)^{16}\left[
\frac{X^2\Delta}{RT^2}
\frac{(1+a/b)^2}{a^5bq^3}
+\frac{X^3\Delta^2}{B^2T}
\frac{(1+a/b)^2}{a^4b^2q^3}
\right].
\end{aligned}
\tag{27.14}
\]

不同内容层不假设正交，采用 Minkowski。首项平方根层权的总和满足

\[
\sum_{abq\le\Delta}
\frac{1+a/b}{a^{5/2}b^{1/2}q^{3/2}}
\ll \sqrt\Delta;
\tag{27.15}
\]

证明分别使用 `Σ_{b≤Δ/(aq)}b^(−1/2)≪√(Δ/(aq))` 与 `Σb^(−3/2)≪1`，其余 a,q 级数收敛。次项平方根层权为

\[
\frac{1+a/b}{a^2bq^{3/2}}
=a^{-2}b^{-1}q^{-3/2}+a^{-1}b^{-2}q^{-3/2},
\]

总和 `O(log Δ)`。真实内容反演和标签的固定对数／约数费用仍并入 `X^ε`。故非零平均母能量满足 (27.1)。

### 4.2 零输出与普通时间导数

对于 `j=0`，直接取真实积分绝对值，R26 的单层准确界为

\[
\frac1{ab}|T_{0,\xi}|
\ll X^\varepsilon\frac{X\Delta}{Ta^2b^2q^2}
\mathbf1_{s(t)\in\mathcal R_{f,g}},
\tag{27.16}
\]

其中 `𝓡_fg⊂(0,4)` 固定。由引理 27.1 条带质量 `O(1/R)`，再对收敛的 `a,b,q` 权用 Minkowski，零输出平均能量至多

\[
X^\varepsilon\frac{X^2\Delta^2}{RT^2}.
\tag{27.17}
\]

这与 R26 逐点 `X^(39/20−o(1))` 反例相容：大的零模只出现在参数总和的固定宽度条带，当前 Fourier 分布对此条带仅给 `O(1/R)` 质量。

普通 τ 导数仍先在原幅度使用

\[
τ\partial_τT_\xi(f,g)=-T_\xi(uf',g)-T_\xi(f,ug').
\tag{27.18}
\]

对这三个固定测试函数对分别重复上述逐 τ 一致的零阶估计，再在 `[1,2]` 积分。没有求导于随 τ 改变的 Fourier 系数。结合 (27.14)–(27.18) 得完整 (27.1)。

## 5. 第一层固定模式：真实四窗的物理变量分离

固定 `ψ∈C_c^∞(R)` 实偶、`0≤ψ≤1`、`ψ=1` 于 `[-1,1]`、在 `|x|≥2` 为零。原软排除窗仍为

\[
M_S^{\rm soft}(\alpha,\beta)
=\prod_{i,j=1}^2\left[1-\psi\left(
\frac{h_iD_j'-h_j'D_i}{pS}\right)\right].
\tag{27.19}
\]

同一 p 的内积块内允许 `r≠r'`；不同 p 原来就正交。置 `s_i=Xh_i/(pD_i)`，`δ_0=XS/B²=S/P=1/R`，则一个带窗精确是

\[
\int_{\mathbb R}\delta_{ij}\widehat\psi(\delta_{ij}t)
e(ts_i)e(-ts'_j)\,dt,
\qquad\delta_{ij}=\delta_0\frac{B^2}{D_iD'_j}.
\tag{27.20}
\]

展开 (27.19) 为 16 项。对任一非空边集合 `E⊂{1,2}²`，`k=|E|≥1`，令四个规范物理坐标为 `d=(D_1/B,D_2/B,D_1'/B,D_2'/B)`。用固定盒 Fourier 展开系数

\[
A_E(d,t)=\prod_{(i,j)\in E}\delta_{ij}\widehat\psi(\delta_{ij}t_{ij}).
\]

### 引理 27.3（物理模式独立于 t）

存在固定单位模单侧物理乘子 `γ_ν(D_1,D_2)`、`γ'_ν(D'_1,D'_2)`，满足

\[
A_E(d,t)=\sum_{\nu\in\mathbb Z^4}
c_\nu(t)\gamma_\nu(D_1,D_2)\overline{\gamma'_\nu(D'_1,D'_2)},
\tag{27.21}
\]

且任给固定 M，

\[
|c_\nu(t)|\le C_{M,\psi}
\prod_{i=1}^4(1+|\nu_i|)^{-2}
R^{-k}\prod_{e\in E}(1+|t_e|/R)^{-M}.
\tag{27.22}
\]

**证明。** 以四个物理坐标作固定 Fourier 基底并各积分分部两次。`d_i∈[1,2]` 有界离零；对 `δ_0/(d_id'_j)` 求任意固定阶导数，仅引入有限个 `(δ_0t_e)` 多项式因子，均由 `ψhat` 的 Schwartz 衰减吸收。固定物理截断也只付常数。因此逐 ν 得 (27.22)，而非仅有一个不能冻结模式的总变差界。两个单侧基底不依赖 p,r,τ,h,δ 或 t，属于 R24 已准入的同一联合物理乘子类。证毕。

频率因子形成

\[
\xi_i(t)=-\sum_{j:(i,j)\in E}t_{ij},\qquad
\zeta_j(t)=-\sum_{i:(i,j)\in E}t_{ij},
\quad\sum_i\xi_i=\sum_j\zeta_j=-\sum_{e\in E}t_e.
\tag{27.23}
\]

所以两侧都准确满足引理 27.1 的非退化总频率条件。这里的四窗只产生一次固定维数的 Fourier 积分；不会把四份母能量费用相乘。

## 6. 保持原 F、Q、w 的平均转移

令

\[
V_{\gamma,\xi}
=\left\|\sum_{\alpha\in\mathcal A_\square}
\gamma(\lambda_\alpha)M_\xi(\alpha)v_\alpha\right\|_{\mathscr H}^{2}.
\]

R24 原包络 Cauchy 和平移区间采样对每个**固定** γ 给

\[
V_{\gamma,\xi}\ll QX^\varepsilon
\|S_{\gamma,\xi}\|_{H^1\ell^2}.
\tag{27.24}
\]

该式使用完整调制行的原包络：`|Mξ|=1` 且 `∂τMξ=0`。因此 `F,Q,w` 均未重建，零模也没有先减去后错误地继承包络。以 `W_R` 积分并 Cauchy，得

\[
\int W_R V_{\gamma,\xi(t)}\,dt
\ll QX^\varepsilon
\left(\int W_R\|S_{\gamma,\xi(t)}\|_{H^1\ell^2}^2dt\right)^{1/2}.
\tag{27.25}
\]

对 (27.21) 中固定 ν，两侧 Hilbert Cauchy 后再在 t 上 Cauchy，使用 (27.25) 和 (27.1)。逐 ν 权可绝对求和，故每个非空 E 项至多

\[
Q(XR)^\varepsilon(1+R\lambda)^8
\left(\frac{X\Delta}{T\sqrt R}
+\frac{X^{3/2}\Delta}{B\sqrt T}\right).
\tag{27.26}
\]

对于原 `S=X^(3/20)L^(−5)`，两项的母平方指数依次为

\[
2+\frac3{10}-\frac7{20}-\frac15=\frac74,
\qquad
3+\frac3{10}-\frac{27}{20}-\frac7{40}=\frac{71}{40}.
\]

故非空项行指数为

\[
\frac{13}{20}+\frac12\cdot\frac{71}{40}
=\frac{123}{80}.
\tag{27.27}
\]

空项 `E=∅` 直接是原 R24 的未掩码尾—尾平方，其同源界为 `X^(127/80+ε)`。16 项只有固定个数，故证明 (27.2)。取固定 `ε<1/80`，全部固定对数因子均可由这段余量支付，给 `o(X^(8/5)/L)`。

### 6.1 真正向硬边界推进：可支付的渐缩过渡宽度

固定实偶非负 `ρ∈C_c^∞((−1,1))`，`∫ρ=1`。令

\[
\psi_\theta=\mathbf1_{[-1,1]}*\rho_\theta,
\qquad \rho_\theta(x)=\theta^{-1}\rho(x/\theta),
\qquad0<\theta\le1/4.
\tag{27.28}
\]

它在 `|u|≤1−θ` 等于 1，在 `|u|≥1+θ` 等于 0。下列结论保留 θ 的全部费用，因而可允许 θ 随 X 改变。

**推论 27.4（有限分辨率四窗）。** 用 `ψ_θ` 替换 (27.19) 的 ψ，有

\[
\begin{aligned}
|\mathcal G_{\theta,S}|
\ll_\varepsilon{}&X^{127/80+\varepsilon}\\
&+Q(XR)^\varepsilon(1+R\lambda)^8
\theta^{-16-\varepsilon}
\left(\frac{X\Delta}{T\sqrt R}
+\frac{X^{3/2}\Delta}{B\sqrt T}\right),
\end{aligned}
\tag{27.29}
\]

常数仅依赖固定 ρ、原测试函数和 ε，不隐藏 θ 依赖。因此原 S 下，若 `θ=X^(−κ)`、固定 `0<κ<1/256`，则

\[
|\mathcal G_{\theta,S}|
\ll X^{\max\{127/80,\;123/80+16\kappa\}+\varepsilon}
=o(X^{8/5}/L)
\tag{27.30}
\]

（重取足够小的固定 ε）。例如 `κ=1/320` 时仍保持 `127/80` 主幂。

**证明。** 单带 Fourier 系数准确为

\[
\delta_{ij}\widehat\psi_\theta(\delta_{ij}t)
=\frac{\sin(2\pi\delta_{ij}t)}{\pi t}
\widehat\rho(\theta\delta_{ij}t).
\tag{27.31}
\]

把每个 t 变量划为低频 `|t|≤2R` 和尺度 `R_e=2^{j_e}R, j_e≥1` 的二进壳。对一个 k 变量壳，置 `J=max j_e`，`R_*=2^JR`。对四个物理坐标各求至多二阶导数，(27.31) 给逐固定模式主控

\[
|c_\nu(t)|\ll_{M,\rho}d_\nu\,2^{8J}
\prod_{e=1}^k R_e^{-1}\mathbf1_{|t_e|\le2R_e}
\prod_{e=1}^k(1+\theta2^{j_e})^{-M}.
\tag{27.32}
\]

低频令 `j_e=0,R_e=R`。因 `δ_ij/δ_0` 及其固定阶物理导数一致有界，正弦的导数至多提供 `2^(8J)`；ρhat 导数产生的额外固定阶多项式由降低 M 吸收。这里没有把 θ 相关的导数藏进 O 常数。

引理 27.1 的覆盖论证也适用于这个各坐标尺度不同的盒密度：固定其余变量，对最大尺度坐标积分，覆盖质量至多 `C/R_*`；此外 `|j|≪R_*A_0`。故以 `R_*` 代替 R 重复 §§3–4，得到相同的平均母界。两侧 Hilbert 转移之后，这一壳的费用至多

\[
2^{8J}Q(XR_*)^\varepsilon(1+\lambda R_*)^8
\left(\frac{X\Delta}{T\sqrt{R_*}}
+\frac{X^{3/2}\Delta}{B\sqrt T}\right)
\prod_e(1+\theta2^{j_e})^{-M}.
\tag{27.33}
\]

用 `1+λR_*≤2^J(1+λR)`，忽略有利的 `2^(−J/2)`，壳费用至多基础式乘 `2^((16+ε)J)`。最大指标等于 J 的 k 元组数 `O((J+1)^(k−1))`；至少一个尾因子为 `(1+θ2^J)^(−M)`。取 `M>20` 后，全部壳绝对求和由 `θ^(−16−ε)` 控制（重新命名 ε 以吸收固定对数）。各模式仍预先固定，未让 Γ 任意随壳中的 t 改变。证毕。

**这仍未达到硬网格。** 差值现在只在至少一个

\[
\big||h_iD'_j-h'_jD_i|/(pS)-1\big|\le\theta
\tag{27.34}
\]

中。跨行的整数行列式在此规范坐标中的间距是 `1/(pS)∼X^(−4/5)L^5`；同一行可利用 p 整除，间距是 `1/S∼X^(−3/20)L^5`。当前 `κ<1/256` 的可支付宽度远大于这两种分辨率。即使调整每个 p 的阈值到半整数以避开边界，也会引入 p 相关系数，不能不经证明保留共同母源。故 (27.29) 是渐缩软过渡的实际准入，未支付有符号硬边界差。

### 6.2 一维 Mellin 分离：把过渡费用改进至 θ^(−5/2−ε)

前节的 `θ^(−16)` 界保留为已经证明的中间结果。父代理提出利用两个分母只以乘积出现的结构；以下给出能冻结模式的严格实现。

#### 引理 27.5（参数一致的一维振荡系数包络）

固定紧区间 J，取 `b_a∈C_c^∞(J)`，其所需固定阶导数范数均不超过 B。定义

\[
c_\omega(a)=\int b_a(y)e(ae^y-\omega y)\,dy,
\qquad |a|\le A.
\tag{27.35}
\]

存在只依赖 J 的 `C_0`，以及只依赖固定阶导数界的常数，使

\[
|c_\omega(a)|\ll B\,E_A(\omega),
\quad\int_{\mathbb R}E_A(\omega)d\omega\ll\sqrt{1+A},
\tag{27.36}
\]

其中可取

\[
E_A(\omega)=(1+|\omega|)^{-1/2}
\mathbf1_{|\omega|\le C_0(1+A)}
+(1+|\omega|)^{-3}\mathbf1_{|\omega|>C_0(1+A)}.
\tag{27.37}
\]

**证明。** 若 `|ω|≥C_0(1+|a|)`，相位一阶导数 `ae^y−ω` 一致有大小 `≍|ω|`，重复积分分部给任意固定负幂。如果 `|a|` 与 `|ω|` 可比且同号，二阶导数 `ae^y` 的绝对值 `≍|ω|`；把一阶导数绝对值小于 `√|ω|` 的区间与补集分开，前者长度 `O(|ω|^(−1/2))`，后者一次分部也为该量级。其余比例／符号情形一阶导数不消失，可直接分部。`|ω|≤1` 用绝对值界。由此得统一的 `(1+|ω|)^(−1/2)` 界及 `C_0(1+A)` 外快速尾；积分即 (27.36)。证毕。

该包络是**同一个** E_A，适用于所有 `|a|≤A`；仅知道每个 a 的 Fourier L¹ 范数而不能提供这种逐 ω 主控，不足以交换本轮平均。

#### 6.2.1 Poisson 核的冻结 Mellin 模式

先将正、负 h 分开，再按 `|h|∼H_b` 作二进分层。置

\[
u=m/U,\quad v=n/V,\quad r_h=|h|/H_b,
\qquad y=\log r_h-\log u-\log v.
\]

因为 `u,v∈[1,2]`、`r_h∈(1/2,1]`，y 位于固定紧区间。把 (27.6) 的积分变量改记为 z；其全部实相位为

\[
e\!\left(\lambda\frac hH\frac{\tau z-\xi_1}{uv}\right)
=e(a_b e^y),\qquad
a_b=\operatorname{sgn}(h)\lambda\frac{H_b}H(\tau z-\xi_1).
\tag{27.38}
\]

在 t 的任意盒 `|t_e|≤2R_e`、`R_*=max R_e≥1` 内，有 `|a_b|≪λR_* H_b/H`。对指定尾换列时的 reciprocity 实相位，利用真实支持上的 `j/A_0=w−s(t)`；只改变括号为一个大小 `O(1+R_*)` 的表达式，以下包络不变。

取固定 χ(y)=1 覆盖上述紧区间，以 (27.35)–(27.37) 分离。每个 Mellin 基底准确为

\[
e(\omega y)=r_h^{2\pi i\omega}
u^{-2\pi i\omega}v^{-2\pi i\omega}.
\tag{27.39}
\]

两个物理因子进入固定 Γ，h 因子进入固定 β。原 `A/(mn)` 中的 `1/(uv)` 也可直接并入固定有界物理 Γ，其余为 `A/(UV)`；因 `u,v∈[1,2]` 且 Mellin 字符模长为一，Γ 的逐项界对 ω 仍一致。没有对 w 或 h 作额外 Fourier 展开；`f(z)g(w/τ−z)` 保持在 z 积分内。c_ω 可以依赖 t、τ、z，换列时也可以依赖 j；但在每一个固定 h 符号／二进层中，它不依赖单独的 h，所有 h 依赖由 (27.39) 的固定字符承担。其 E_A 主控统一，而 `Z_ℓ^(ω)` 始终固定。

先对 ω、z 用加权 Cauchy，可具体写成（常数吸收固定 f、g 的范数）

\[
\begin{aligned}
\left|\sum_{|h|\sim H_b}T_{j,\xi}^{(h)}\right|^2
\ll{}&\left(\frac{A_0}{UV}\right)^2
\mathbf1_{w\in(0,4)}
\left(\int E_A\right)\\
&\times\int E_A(\omega)
\left|\sum_{|h|\sim H_b}\beta_h
r_h^{2\pi i\omega}Z_{jh}^{(\omega)}\right|^2d\omega,
\qquad A=C\lambda R_*H_b/H.
\end{aligned}
\tag{27.39a}
\]

这是因为 z 的范围固定，而其全部 c_ω 系数由同一个 E_A 控制。右侧的 `Z_ℓ^(ω)` 与 t、j、τ、z 无关。随后才按 h Cauchy、平均覆盖并用乘积频率大筛。核平方费用现在为

\[
\left(\int E_{C\lambda R_*H_b/H}(\omega)d\omega\right)^2
\ll1+\lambda R_*H_b/H\le1+\lambda R_*.
\tag{27.40}
\]

整个计算仍保留 `1_{w∈(0,4)}`。h 分层后，近邻首项含 `H_b`、次项含 `H_b²`；由 `Σ_b√H_b≪√H`、`Σ_bH_b≪H`，Minkowski 求回全部 h 不增加幂或额外 H。

对各坐标尺度不同的盒密度，沿最大坐标积分依旧给 `1/R_*` 覆盖质量；所以 (27.1) 在这些盒上成立，并将核因子十六次幂改为一次幂。一般 Schwartz `W_R` 则按 `max|t_e|∼2^jR` 分壳，以充分高阶衰减支付壳和。因此得到增强式

\[
\boxed{\int W_R(t)\|S_{\gamma,\xi(t)}\|_{H^1\ell^2}^2dt
\ll_\varepsilon (XR)^\varepsilon(1+R\lambda)
\left(\frac{X^2\Delta^2}{RT^2}
+\frac{X^3\Delta^2}{B^2T}\right).}
\tag{27.41}
\]

零输出仍按 (27.17) 单独支付；普通导数仍用 (27.18)，不对 Mellin 系数求导。这个增强不会改变原固定 ψ 软窗已经取得的 `127/80` 主幂，但显著减少渐缩过渡的费用。

#### 6.2.2 每个交叉边只付一维 Mellin 费用

在 (27.31) 的非低频壳 `|t_e|∼R_e=2^{j_e}R`，置 `a=δ_0t_e`、`y=−log d_i−log d_j'`。两项正弦指数恰为 `e(±ae^y)`，而 `1/t_e` 不依赖物理变量。幅度 `χ(y)ρhat(θae^y)` 的任意所需固定阶导数是

\[
\ll_{M,\rho}(1+\theta2^{j_e})^{-M}.
\]

用引理 27.5 后，物理基底 `d_i^(−2πiω_e)d_j'^(−2πiω_e)` 已单侧分离。更准确地，标量系数有与壳内 t 无关的逐模式主控

\[
|c_{\omega_e}(t_e)|\ll
R_e^{-1}(1+\theta2^{j_e})^{-M}
E_{C2^{j_e}}(\omega_e).
\tag{27.41a}
\]

所以模式总变差为

\[
\ll R_e^{-1}\,2^{j_e/2}
(1+\theta2^{j_e})^{-M}.
\tag{27.42}
\]

低频 `|t_e|≤2R` 直接使用固定平滑振幅的 Mellin 展开，费用 `O(R^(−1))`；正弦在 t=0 的表面奇点由连续延拓消除。因此 k 个边共同只付 `2^(Σj_e/2)≤2^(kJ/2)`，且全部物理模式在 t 积分前固定。这里没有逐点选择物理乘子。

以 (27.41) 回传到行空间后，核费用为 `(1+λR_*)^(1/2)`。由 `R_*=2^JR`，一个最大壳 J 的总额外费用至多

\[
2^{kJ/2}(1+\lambda2^JR)^{1/2}
\le 2^{(k+1)J/2}(1+\lambda R)^{1/2}.
\tag{27.43}
\]

原 h 范围、真标签、σ 和原 F/Q 均保持不变。壳数的固定对数以及 `(XR_*)^ε` 可并入任意小的 θ 负幂。全部非空 `k≤4` 绝对求和，得到最终渐缩过渡界

\[
\boxed{
|\mathcal G_{\theta,S}|
\ll_\varepsilon X^{127/80+\varepsilon}
+Q(XR)^\varepsilon(1+R\lambda)^{1/2}
\theta^{-5/2-\varepsilon}
\left(\frac{X\Delta}{T\sqrt R}
+\frac{X^{3/2}\Delta}{B\sqrt T}\right).}
\tag{27.44}
\]

对原 S，任何固定 `0<κ<1/40` 的 `θ=X^(−κ)` 都给

\[
|\mathcal G_{\theta,S}|
\ll X^{\max\{127/80,\;123/80+(5/2)\kappa\}+\varepsilon}
=o(X^{8/5}/L).
\tag{27.45}
\]

具体 `κ=1/50` 时仍为 `127/80` 主幂，比前节可保留这一主幂的 `1/320` 宽度指数明显改善。该结论依然只达到渐缩光滑过渡；`1/40` 小于同一行 `3/20` 及跨行 `4/5` 的整数分辨率指数，硬窗差并未因此消失。

## 7. 停止与重开条件

1. **不再重开逐点完整母能量 `19/10` 目标。** R26 真实零模反例排除了当前统一类中这样的断言。本轮支付的是指定 Fourier 分布的平均。
2. **固定光滑四窗的同源尾—尾门已达到。** 后续若还优化此项，必须说明它对剩余预算的必要性；不能把已完成的软窗门反复列作障碍。
3. **硬过渡层仍停止，但渐缩软过渡已推进。** 最终 Mellin 界 (27.44) 支付 `θ=X^(−κ), κ<1/40`，包括固定 `κ=1/50` 的原 `127/80` 级别；前节的 `1/256` 门是被增强的中间界。硬指示函数的 Fourier 尾仅有 `1/t` 级衰减，不能令 θ=0；当前门也未达到整数网格分辨率。重开条件是实际薄层计数，或进一步减少 Mellin 壳费用并保持冻结模式与母源。
4. **来源接口仍停止。** 本稿只接续 R23/R24 已写清的基本母式、原 `F,Q,w` 接口和指定平方尾。完整历史 `W_alpha`、其它中心化分量、尾—主项等若不等于此来源，不能因本轮软窗可付而自动准入。
5. **系数随 Fourier 参数选择的扩张停止。** 若某一后续分解只能给 `γ_t`，却没有类似 (27.21)–(27.22) 的固定模式主控，必须先补这种分离，再使用平均覆盖。

### 7.1 不会因连续平均而自动消掉 h≠h′

当前增益来自输出支持覆盖，而非 h 方向的精确正交。即使只保留一个真实允许的 `(m,n)=1`、`d²|n` 物理点，取非零 `j=n`，就有 `e(−jh mbar/n)=1` 对所有整数 h 成立。若调制仅进入第二列，`ξ_1=0`，平移参数没有提供 `(h−h')` 的新振荡字符；它只移动平滑重叠窗口。在 `λ=o(1)` 层内，原积分中的 h 相位也可以同时很小。因此不能将 (27.12) 的 Cauchy 费用 H 自动删除。

同样，系数先固定是实质条件：有限模型 `t,j∈{1,…,R}`、支持 `j=t` 中，对固定单位向量 a 有 `R^(−1)Σ_t|a_t|²=1/R`；若每个 t 自行选择 `a^(t)=e_t`，平均变为 1。该模型明确否定把参数相关的 sup 移过平均的抽象推理；它不声称真实来源具有这种任意自由度。

## 8. 外部一手原文准入

本轮先刷新 OpenAI `README.md`、`CONTENTS.md`、`history.md`；工具返回修改时间 `2026-12-05T00:56:16Z`，目录仍为 736 稿件／376 族，history 最新节为 2026-12-04。按 README 指出的真实根目录路径读取 history；一次误试 `updates/history.md` 返回 404，未把它当成缺失历史。本子代理的文件 fetch 不返回提交号；父代理本轮独立刷新已实际取得并提供提交 `231fff3d84657fd4e36282e32c099d048bbe6b68`，此处明确按其来源记录。目录筛查 Fourier restriction／local smoothing 家族 077、079 仅作发现线索，未读正文、未作为本轮定理输入。README 自己将材料定位为不同验证阶段的研究数据。

本轮精读的外部原文及准入如下。新增证明只用稿内覆盖引理和冻结 R23/R24 接口；未借下表任何重型定理略过尚缺的算术匹配。

| 一手来源与实际阅读处 | 原定理量词／结构 | 对实际源的结论 |
|---|---|---|
| [Montgomery–Vaughan, *The large sieve*](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf), Mathematika 20 (1973), Theorem 1、(1.1)–(1.6) | 任意固定复系数；整数频率位于任意平移长度 N 的区间；采样点模 1 的最小间距 δ；框架 N+δ⁻¹。 | 确认区间中心不增加框架。它不能凭平方尾的稀疏基数直接缩小最坏分离框架；本稿继续使用 R23 真实逐项界的总近邻证明。 |
| [Bourgain–Demeter, *The proof of the l² Decoupling Conjecture*](https://annals.math.princeton.edu/wp-content/uploads/annals-v182-n1-p09-p.pdf), Annals 182 (2015), Theorem 1.1、其后次临界说明 | 主定理要求紧致 C² 超曲面的第二基本形式正定，控制连续 Lᵖ 范数和曲率帽分解。 | 将 `jh` 形式嵌入 `φ(x,y)=xy` 得 Hessian 行列式 −1，不满足正定条件。也未建立原模逆元点与连续体积范数之间的必要离散化费用；不准入免费 H 节省。 |
| [Bennett–Carbery–Tao, arXiv:math/0509262v1](https://arxiv.org/pdf/math/0509262), (1)、(2)、Theorem 1.16 | 全部参数点上法向量行列式下界 ν>0，C² 大小上界 A；常数依赖 A、ν、ε 等；连续多线性 restriction。 | 原源没有已付的统一横截性；乘积曲面固定 h／固定 j 的直线族允许退化。不能忽略 ν 的费用后引用定理。 |
| [Guth–Maldague–Oh, arXiv:2403.18431v2](https://arxiv.org/html/2403.18431v2), 2025-01-22；Theorems 1.2、1.8，Corollary 1.3，Appendix 5 Theorem 5.1 | 一般光滑曲面可作 O(δ⁻ε) 重叠的平坦平行四边形解耦；双曲抛物面须组合多种长宽比。其离散 Corollary 1.3 另要求多项式曲面不含线段。 | 修正“正曲率不符，所以所有解耦都不可用”的过宽否决。新版主定理确覆盖 xy，但当前离散源含固定 h／j 的线族，不满足该离散推论的无线段条件；多尺度平坦片的真实系数、同源回接与原范数费用尚未建立。 |

### 8.1 反向／修正查询

实际查询包括 `"On the Multilinear Restriction and Kakeya conjectures" correction erratum`、`"The proof of the l2 Decoupling Conjecture" erratum correction`、`"decoupling" "hyperbolic paraboloid" "line" obstruction l2`。

- [arXiv 官方记录](https://arxiv.org/abs/1403.5335) 明示 2015-07-26 v3 对 Proposition 5.5 证明作小修正。本轮阅读 Annals 主定理的假设，未借旧 Proposition 5.5 证明绕过本源条件。
- [Tao 本人勘误页](https://www.math.ucla.edu/~tao/preprints/kakeya.html) 更正若干较早双线性文章中的参数条件；所列是 Vargas–Vega 等旧文，不能误称其撤销 BCT Theorem 1.16。
- Guth–Maldague–Oh Appendix 5 明确给出：双曲抛物面不能以一套内部互不相交的平坦矩形获得所述几乎无损 L⁴ 解耦。其多重覆盖正是修补机制。本稿据此保留更广多尺度路线，停止的只是未付费的直接移植。

搜索结果中二手摘要只作定位；本表只依赖作者站、arXiv 原文和正式期刊原文。外部论文没有替换真实 Möbius 权、真素数标签、内容选择或原 Q。

## 9. 独立核验与状态

父代理已独立逐式检查 §§2–6.2，未发现阻塞，并要求补明 `λ=o(1)`、`β_h` 内容分离边界、每个 h 符号／层中的系数冻结，均已落实。Ratios 代理也独立核准 §§2–6.2 的平均覆盖、Mellin 包络、h 层几何求和及全部最终指数；独立审稿由该路线另存。

`verify_spectral_round27.py` 以有理数作 20 个有限平均覆盖／Fubini／非零乘积重数检验，64 个原层幅度代入，128 个 Mellin 相位尺度代入，并核对全部有理指数门、参数相关系数反模型与非零 j 的 h 相干例。结果为 PASS；输出 `spectral_round27_certificate.json` 记录受检稿件及冻结 R26 哈希。此有限证书用于捕捉换序、零项和单位错误；无限层、渐近大筛及冻结模式的合法性仍由正文解析证明承担，不认证历史来源等式或强哥德巴赫。
