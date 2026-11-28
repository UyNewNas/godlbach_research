# Round 19 — 强异常奇零条件检验与行二阶自然尺度

> 归档类型：会话研究记录（根据本次会话逐轮整理，非逐字转录）。本轮的“已推导/已核验”指会话中给出的推导与核验声明，**尚未独立审稿或形式化验证**；不能视为强哥德巴赫猜想已证。

## 条件性障碍
沿用 \(\alpha_\epsilon\) 为三个不同素因子的实际权，\(V_\epsilon=\alpha_\epsilon*1_{\mathbb P_{\ge y}}\)。检验 Friedlander–Iwaniec 异常实字符相关公式：若一族奇实特征有
\(\Delta_j=(1-\beta_j)\log q_j\to0\)，会在某些 \(q_j\mid N_j\) 的实际偶数上使 \(V_\epsilon(N_j)=o(H(N_j))\)。
而局部充分目标 \(\mathcal J_a\le H/5\) 会强迫 \(V_a\gtrsim0.064H\)，因此它隐含排除该异常零族。

## 截断与误差
小 \(\ell<N^\epsilon\) 尾部按旧上筛估为 \(V_a-V_\epsilon\le(52\epsilon+o(1))H\)。这是条件性推导，不证明异常字符存在。后续 Round 20 使用更新文献将此分支从当前未决列表撤下。

## 行二阶估计
固定 \((\ell,s)\)，在剩余素数 \(r\) 的区间内对 \(N-\ell sr\) 作线性上筛，得到行稀疏度 \(O(C(N)/L)\)。因此
\[
Q:=\sum_sY_s^2/b_s\ll_{a,\epsilon}C(N)^2N/L^3.
\]
这改善了自然尺度，但不给出 \(\mathcal J_\epsilon\) 的负向均值。
