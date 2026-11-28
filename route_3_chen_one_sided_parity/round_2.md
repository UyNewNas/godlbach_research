# Round 2 — Type I 主项与 Type II 单侧目标

> 归档类型：会话研究记录（根据本次会话逐轮整理，非逐字转录）。本轮的“已推导/已核验”指会话中给出的推导与核验声明，**尚未独立审稿或形式化验证**；不能视为强哥德巴赫猜想已证。

## 推进
将合并权写为 \(F_N(m)=\rho_N(m)[\lambda(m)(1-k_N(m)/2)+t_N(m)-u_N(m)]\)，
\(K_N=\sum_pF_N(N-p)=B_N+T_N-U_N\)。
用 \(\Lambda\) 及 Vaughan 恒等式分解，得到
\[
K_N=\mathcal I_N+\mathcal{II}_N+o(H_N).
\]
对有限素因子层使用普通 BV，短模数可至 \(N^{1/20-\epsilon}\)；配合带互素条件的 Möbius–Euler 系数计算，记录
\[
\mathcal I_N=(2\kappa_F+o(1))H_N,\qquad \kappa_F<0.495.
\]
其 \(\kappa_F\) 写作 Dickman 函数 \(\mathcal D\) 的积分与一小两大密度 \(I_1\)：
\[
\kappa_F=I_1-\mathcal D(9)-\tfrac12\int_{1/10}^{1/3}\frac{\mathcal D(9-10t)}{t(1-t)}dt,
\quad I_1=\int_{1/10}^{1/3}\frac{\log(2-3t)}{t(1-t)}dt.
\]
因此提出新的充分条件 \(\mathcal{II}_N\le1.63H_N\)。

## 注意
该 Type II 真实和含 \(\mu(a)\beta_V(b)F_N(N-ab)/\log(ab)\)，不能把它当作 BV 已控制的等差数列误差。会话还记录一小两大三素因子上界改进到 \(T_N\le3.347H_N\)。这些数字与常数需复核。

## 状态
Type I 的求值属于会话中的已推导声明；Type II 单侧数值界：**未证**。
