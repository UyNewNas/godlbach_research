# 53.2 Ratios：原粗素因子提取与 Kátai 型正交的直接尝试

日期 2026-12-09。基线 b6c66c6e77f8f2c94ac5353d69b055a2a9c68fb6。固定每个充分大偶数 N，原 Omega_N, omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^(2/3)、完整小因子历史、原 ABS 和 signed fiber energy 全部保持。其它三线冻结。NEW_PAID_ABS=0, NOT_PROVED。

R52 已说明原倾斜权下 exp((log N)^beta) 以下素因子提取覆盖 o(1) 质量。本轮改用真实粗区间 (y,z], z=floor(N^(1/8))。检索 Kátai–Bourgain–Sarnak–Ziegler 乘法正交的公开讲义摘要以及 Lichtman–Teravainen, On the Hardy-Littlewood-Chowla conjecture on average, arXiv:2111.08912 / DOI 10.1017/fms.2022.54 的期刊摘要与定理检索片段。未完整复核其证明，也不直接调用作为新输入；下面为自足的有限提取与 Cauchy 分析。

## 1. 原纤维中的真实 Ramaré 提取

R29 (29.R8–11) 在原正测度 P_N 下给 R(m)=#prime r|m, y<r<=z 满足 R/ell->1 in probability, ell=log u；其固定正参数矩上界给一致可积性，故 E|R/ell-1|=o(1)（例如用固定 s>1 Chernoff 积分尾）。令 U=w_N(N-m)kappa_N(m)mu(B_y(m)), |U|<=1，原 F(x)=E[U|X=x]。定义 F_ext=E[(R/ell)U|X=x]。Jensen 给 E_pi|F_ext-F|<=E|R/ell-1|=o(1)。F_ext 未必有界；如需原 R29 的有界能量连续性消费者，先将 F_ext 截到 [-1,1]，得到有界逼近，仍有 L1=o(1)，原能量差 o(lambda) 由 R28–29 的连续性与边测度比较成立。不能直接对未截的 F_ext 套有界消费者。此步骤是已有集中与连续性的应用，不登记为原 ABS 或符号能量小量。

固定完整小因子历史 x，其平方自由乘积记 A_x。原归一化 Z_x=sum_{m in fiber} omega_m（Z_x=0 时 F=0）。用 R(m)=sum_r 1_{r|m} 精确换序 m=A_x r b，b 为 y-粗平方自由，(b,A_x r N)=1，r 真素数 y<r<=z，P=N-A_x r b 真素数且在原窗。原符号 mu(B_y)=-mu(b)。设
H_{x,r}(b)=f_delta(r) log P w_N(P) kappa_N(A_x r b) times 原合法条件指标；
不把 kappa 中的 chi 或原大标签约束改成自由权。因原 f_delta 乘法性，
\[
F_{\rm ext}(x)=-\frac{f_\delta(A_x)}{\ell Z_x}
\sum_b\mu(b) f_\delta(b)\sum_{y<r\le z,\ r\in\mathbb P} H_{x,r}(b).
\tag{53.2.1}
\]
这里每项 b 的范围可取所有原可行 b 的并集，H 在其它处置零。没有把真实素数条件变成参考分布。

## 2. 实际正交尝试及失败

尝试 Kátai 型 Cauchy 消去 mu(b)。在固定纤维（省略 x）准确有
\[
|\sum_b\mu(b) f_\delta(b)\sum_r H_r(b)|^2
\le (\sum_b f_\delta(b))\sum_{r,s}\sum_b f_\delta(b) H_r(b)H_s(b).
\]
展开的非对角项真实包含 N-A_x r b 和 N-A_x s b 同时为素数以及两份原 w,kappa。它们的差为 A_x(s-r)b，随被求和的 b 变化，不是固定平移。若改用共同变量 n=N-A_x r b，另一端点为 N+(s/r)(n-N)，仍是斜率 s/r、固定中心 N 的非平移关系，且有原整除、平方自由条件。平均 shift 的 Hardy-Littlewood-Chowla 定理不能免费供应这一移动相关。

更直接的障碍：H>=0，Cauchy 右边有正均值贡献。设 W=sum_b f_delta(b)>0，L_b=sum_r H_r(b)，则精确
\[
W\sum_b f_\delta(b)L_b^2=(\sum_b f_\delta(b)L_b)^2+W\sum_b f_\delta(b)(L_b-\bar L)^2,
\quad \bar L=W^{-1}\sum_b f_\delta(b)L_b.
\]
即使只给 correct-order 上筛或匹配的正相关主项，不能由这个未中心化预算推出原 signed 小量；它本身至少有正均值平方。此处是上界方法的障碍，不是实际 signed 和的下界。尝试先减去参考均值再应用 Cauchy 需要控制实际条件乘法平均及 centered correlations；原任意固定 w,chi 未恢复足够正则性，不能免费认定这些均值可扣除，也不能直接调用 KBSZ 的零相关假设。未取得新 T4^sep/V^- 或 B_c/A_c 下界。

## 停止

原 R42–52 停止/重启不变。停止直接用未中心化的 Kátai Cauchy 或平均移位相关替代固定中心纤维的真实 signed 估计。只接受原逐 N 权、真实算术相关能够支付 ABS/deficit/correlation 或原 signed energy 的输入。不增加替代目标/必要门、不把提取恒等式或已有集中应用计作新付款。无独立数值替身实验（不能检验原渐近权），无 Lean、独立审查或同行评审。
