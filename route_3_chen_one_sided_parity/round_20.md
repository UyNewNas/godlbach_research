# Round 20 — 异常零文献更新与实际 W_alpha 正下界

> 归档类型：会话研究记录（根据本次会话逐轮整理，非逐字转录）。本轮的“已推导/已核验”指会话中给出的推导与核验声明，**尚未独立审稿或形式化验证**；不能视为强哥德巴赫猜想已证。

## 文献修正
会话查到 2026 年 10 月的新稿陈述一致排除 Landau–Siegel 零：非主实本原特征的实零满足 \((1-\beta)\log q\ge c_0>0\)。因此 Round 19 的 \(\Delta_j\to0\) 分支应保留为条件性压力测试，不再当作现有已知理论下的活跃反例；论文地位、证明独立验证应另核实。

## Chen 权下界迁移
令
\(\alpha_\epsilon(n)=\sum_{n=\ell rs,\;\ell>N^\epsilon,\;z\le r\le X,\;s>X}\log s/\log n\)，并保留 \(\ell r>X\)。在对应实数权
\(W(m)=\rho(m)(1-k(m)/2)\) 上，用完整的 BV 与标记素因子筛，重新评价
\[
W_\alpha=(\alpha_\epsilon*W)(N)
\ge(c_W\kappa_\epsilon+o(1))H_N,
\quad c_W>53/20,\quad \kappa_\epsilon>119/265.
\]
故 \(W_\alpha\ge(1.19+o(1))H_N\)。

## 精确身份
对原实际 \(F\)，有
\[
F=W-2P_{\ge y}-P_{[z,y)}+d.
\]
因此
\[
R_\alpha=\alpha_\epsilon*F
=W_\alpha-2V_\epsilon+D_\alpha+o(H_N),
\quad D_\alpha=\alpha_\epsilon*d\ge0.
\]
注意正下界 \(W_\alpha\) 不能反向作为 \(R_\alpha\) 的上界；仍需联合控制素数端和缺损。
