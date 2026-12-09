# 48.2 Ratios：非负模型转移与原固定反射、实际坏 core 权的准入审查

日期 2026-12-09。基线 14efc8c63d1405315583864cd34ef9b54b69b5a4。固定每个充分大偶数 N；继承 R36–47 的 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^(2/3)、完整小因子历史、原 ABS 与 signed fiber energy。其它三线冻结。NOT_PROVED。

本轮尝试 Fourier 转移而非再次调用固定移位 E2、渐近筛或高秩圆法。实读 Grimmelt, Goldbach Numbers in Short Intervals — A Nonnegative Model Approach, arXiv:1910.05187 的 Introduction (2),(4),(8)–(13), Proposition 2.1 (15)–(18) 及其证明开端的可读正文。另读 Grimmelt–Teravainen, The Exceptional Set in Goldbach's Problem with Almost Twin Primes, arXiv:2207.08805 的 Introduction/Theorem 1.1 与部分 dispersion 条件。未复审全部证明，不将后者的 at-most factor 或 exceptional-set 结论换成原逐 N exact-two 供应。目标仍为原 G_bad=o(Z_N/ell²)，不增加必要条件作为进度。

## 1. 实际原固定 c,r 的卷积接口

固定 c、真短因子 r，(cr,N)=1，保留原平方自由和中央窗。设
u_{c,r}(m)=1_{m=crs,\ s>r,\ s>y,\ s\text{ prime},\,m\text{ squarefree},\,(m,N)=1,\,m\text{ in original window}} f_delta(m)。
v_N(p)=log p 乘真实素数及原反射中央窗指示。则原按短 r 分解的 B_c 精确由 sum_r (u_{c,r}*v_N)(N) 给出（r<s，原 r,s 条件不变）。这里 v_N 依赖 N 的窗口保持固定，N 是该次计算的实际中心，不把它作为自由平均变量。原坏 core 与实际 w,chi 标签最后仍须在对应原 A/B 比例中支付。

试图令 u^-_{c,r}<=u_{c,r}，构造非负模型 u^0_{c,r}>=0；因 v_N>=0，原卷积 >=u^-*v_N。若实际误差 E=(u^--u^0)*v_N 在原固定 N 小且模型真实正，则有机会供应 B。Grimmelt 的非负模型方法确实允许带负值 minorant 经中间非负模型转移；这比直接把两个 signed minorants 相乘更贴近真实问题。但原 Proposition 2.1 的 Fourier closeness 输入给的是一族中心上的例外集估计，而不是每个中心的点值保证。没有找到针对本题的逐 N 消费者。

## 2. 实际稀疏格与点值预算

原 u 的支撑严格在 cr 的倍数上，所以其 Fourier 变换满足
\[
\widehat u(\alpha+j/(cr))=\widehat u(\alpha)
\]
对每个整数 j。这些是实际周期峰，不能由不保留此格结构的普通正模型直接获得原 Fourier closeness。原 p=N-crs 真素数的模 cr 条件必须保留；cr 可达 N^(2/3+o(1))。即使构造同格的正模型，也没有证明原 minorant/model 的真实 major/minor arcs 条件。

尝试以全 Fourier sup closeness 的较强形式直接付固定中心：假设有 ||hat(u^--u^0)||_infty<=epsilon M_0（M_0 为所选模型质量尺度），则仅由 Fourier 反演及 Cauchy，
\[
|E(N)|\le\epsilon M_0\int_0^1|\widehat v_N(\alpha)|d\alpha
\le\epsilon M_0\|v_N\|_2
\ll\epsilon M_0\sqrt{N\log N}.
\]
最后为素数 log 权的标准 Chebyshev cap（窗口内 sum log² p<=log N sum log p）。对于典型模型正主项量级 M_0 乘固定或对数局部因子的尝试，仅有任意固定 log^-A closeness 不能由该式推出足够逐点误差；需真正更强的 signed correlation 或特别频段估计。这里是本次应用的上界预算，不是实际误差下界或所有转移方法的不可能性。Grimmelt 原用局部频率 L² closeness 和 Bessel 等付例外集，不能将平均小量直接解释为本式的逐点支付。

尝试进一步把 c,r 作为平均变量，若对每个 c,r 得一小例外集 E_{c,r}，没有从 |E_{c,r}| 小推得本题固定 N 在原带权 c,r 上的覆盖；同一个 N 可落入全部例外集。需要真正加权的交换量词估计，原坏 core 权依赖固定 N 的真实 A,B，不能假设独立于这些例外集。后者 Grimmelt–Teravainen 的 exceptional set 和 sieve transference 仍使用其自身 almost-twin 条件及固定移位，不能免费输入本题的恰二素因子和完整条件权。没有实际足够模型、minorant、误差或 B_c/A_c 下界，停止该直接接入。只作算术对象和消费者准入审查，不引新定理作为已付款。

## 3. 停止与重启

NEW_PAID_ABS=0。原真实 B coverage、T4^sep/V^-、条件联合奇偶性和 signed fiber energy 均 OPEN。不增加替代必要门或新的目标，不重复已付一阶矩/尺度截断。原 R42–47 的停止、重启保持：仅实际逐固定 N 原加权供给能够支付原 ABS 或真实下亏损/相关时才计进展。若出现保持原 cr 格、真实权及逐 N 消费者的非负模型/转移估计，可重开此调用。没有进行与渐近下界无关的有限替身枚举；未运行 Lean、未获独立审查或同行评审。NOT_PROVED。
