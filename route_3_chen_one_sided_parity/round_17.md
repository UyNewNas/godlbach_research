# Round 17 — Buchstab 起点 N^(1/8) 与剩余窗口

> 归档类型：会话研究记录（根据本次会话逐轮整理，非逐字转录）。本轮的“已推导/已核验”指会话中给出的推导与核验声明，**尚未独立审稿或形式化验证**；不能视为强哥德巴赫猜想已证。

## 中心化
将最小素因子 \(\ell\le N^\epsilon\) 的三素数权切掉，误差据会话估计 \(O(40\epsilon H_N)\)。对
\[
\psi_y=1_{\mathcal E_{2,0}}-1_{\mathbb P_{\ge y}}
\]
引入预筛模型 \(r_R\) 与中心化权
\(W_\epsilon(m)=\alpha_\epsilon(N-m)-\lambda_Nr_R(N-m)\)。
提出 \(\mathcal J_\epsilon=\sum_m W_\epsilon(m)\psi_y(m)+o(H_N)\)。

## Buchstab 分解
以 \(w=N^{1/8}\) 为起点，
\[
\mathcal J_\epsilon=-S_W(w)+\mathcal B_w+o(H_N),
\]
其中 \(\mathcal B_w\) 是最小素因子 \(p\ge w\) 的明确窗口和；两个素数以上的平方修正保留。标准线性筛初始项在会话中估为
\[
-S_W(w)\le(0.0886304+o(1))H_N.
\]
因此足够的局部新目标是 \(\mathcal B_w\le 0.11H_N\)，未证明。

## 限制
继续抽取最小两个因子 \(p,q\ge w\) 后，
\(pq^3\ge w^4=N^{1/2}\)，故剩余筛参数小于 \(2\)；常规线性下筛无法在这一区域直接给出素数层的正下界。
