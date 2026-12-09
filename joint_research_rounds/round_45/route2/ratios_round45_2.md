# 45.2 Ratios：Friedlander–Iwaniec 渐近筛的原恰二因子准入审查

日期 2026-12-09。数学/Git 基线 c35c6e23a27dd0cb7e25fd23d559981c6c6745cf。固定每个充分大偶数 N；原 Omega_N, omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c, D<=N^(2/3)、完整小因子历史、ABS 与 signed fiber energy 全保留。三条冻结路线不动。NOT_PROVED。

本轮尝试真正能够分辨素数与几乎素数的渐近筛，而非继续调用仅有 at-most-P_k 结论的筛。目标仍为原 G_bad=o(Z_N/ell²)，不增加一阶矩、尺度截断或新的必要条件，不把假设中的算术供应算作进展。

## 1. 固定真实 c,r 的候选序列

对原短因子 r∈(y,R]，令 x=N/(cr)，以 s 为序列变量，a_s 为真实原权 omega_crs 乘原 s 的中央窗、s>r、squarefree(crs)、(crs,N)=1、N-crs 为真素数的指标（这里还不限制 s 自身素性）。保留原 c 坏标签选择器，在最后汇总时乘原权；不把它换成独立参考模型。若可合法证明 sum_{s prime} a_s log s 的足够一致的渐近式/下界，则可能经实际 s 尺度与短 r 求和接回原 B_c。仅构造候选序列没有获得下界。

实读 Friedlander–Iwaniec, Asymptotic sieve for primes, Annals of Mathematics 148 (1998), 1041–1065, §1 (R),(R1),(B),(B1–3), Theorem 1, §2 (R'),(B')。来源 https://www2.math.ethz.ch/EMIS/journals/Annals/148_3/fried2.pdf 。截图工具访问失败；依据可读正文核对，未完整复审全证明。该定理通过额外双线性带符号条件突破传统奇偶性，直接输出真素数而非至多几因子；因此是比 R43 switching 更接近原目标的实际工具。

## 2. Type I 原实际筛模数没有准入

对候选 a_s 的 d|s，反射素数 p'=N-crs 落在 N mod crd。该渐近筛原 (R1) 需要序列尺度 x^(2/3)<D_s<x，(R) 为加权/平方自由 d 的强小量余项，并非只需单独主项。取 c=N^gamma,r=N^sigma，x=N^(1-gamma-sigma)，在 d≈x^(2/3) 时，真实模数 crd 指数为
gamma+sigma+(2/3)(1-gamma-sigma)=2/3+(gamma+sigma)/3.
即使暂忽略原复杂 f_delta 权与 squarefree(crs) 等条件的进一步模数费用，该范围也至少 N^(2/3)，普通 BV 不够；R44 检查的固定剩余类多线性 5/8 分布定理也不覆盖。原 c 大域到 2/3，此处指数可达 8/9+o(1)。并非证明 (R) 本身不成立，只是没有合法供应。对原 c,r 集中加权不能免费把 max remainder 去掉，实际坏标签选择器仍在 c 上。

## 3. 真正奇偶敏感的 Type II 条件也没有供应

原 (B) 是对外变量 m 求绝对值、内变量 n 在相应乘积窗口的带 mu(mn) 双线性和；包含截断 Möbius 除数权 gamma(n,C)=sum_{d|n,d<=C}mu(d)，并要求指定范围的强对数节省。代入原候选序列，内和实际含
\[
\sum_{V<n\le2V,\ mn\le x}
\gamma(n,C)\mu(mn)\omega_{crmn}
1_{\{N-crmn\in\mathbb P,\ crmn\ {\rm satisfies\ original\ filters}\}}.
\]
这里 V 是渐近筛的内变量尺度，不是偶数 N；原固定 c,r 以及原权均保留。不能把普通 Mertens 的光滑权估计（例如谱线长倍数里可用的那种）转给真实反射素数指标，因为这个指标不是慢变光滑函数。也不能把原符号和换成只含 divisibility 的 Type I 误差。原 (B1) 要求从 Delta^-1 sqrt(D_s) 到 delta^-1 sqrt(x) 的实际范围，(B3) 要求所有 C≤x/D_s；本轮没有验证这些条件的任何足够范围。即使免费授予 Type I，也不能免费授予此条件。Friedlander–Iwaniec 原文在 §1 已明确说明 twin prime 例中的 (B) 障碍；本轮不将其经验判断提升为本题不可能性定理。

进一步检查 Chen/P_2 接入、短区间恰 E_2 的结果：https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.12592 的公开导言区分 P_k 与 E_k，并讨论几乎所有短区间；它不是含同一固定 N-crs 真素数的序列分布，不能直接供应原 B_c。仅作对象/量词审查。无新黑箱可用。

## 4. 停止与重启

此次渐近筛接法未通过原 (R),(B) 及一致实际权审查；没有新的 B_c/A_c 下界、真实条件奇偶质量、T4^sep 匹配上界、ABS 或 signed fiber energy。NEW_PAID_ABS=0。R42–44 原停止及重启条件不变。只有真实固定 N 的原加权覆盖、实际双线性符号供应且能付原 ABS，或者原真实下亏损/相关直接估计，才计核心正进展。未增加辅助必要条件，没有做与本轮渐近下界无关的有限替身枚举。无 Lean、独立第二审查或同行评审。NOT_PROVED。
