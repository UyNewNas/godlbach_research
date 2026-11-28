# Round 12 — Davenport Fourier 消去与几乎所有偶数

> 归档类型：会话研究记录（根据本次会话逐轮整理，非逐字转录）。本轮的“已推导/已核验”指会话中给出的推导与核验声明，**尚未独立审稿或形式化验证**；不能视为强哥德巴赫猜想已证。

## 精确长 Möbius 核
令 \(B_X(t)=\sum_{p>X}\nu_p(t)\log p\)，则
\[
q_X(n)=-\frac1{\log n}\!\!
\sum_{\substack{dt=n\\d>X,t>X}}\mu(d)B_X(t)
+r_X(n),
\]
\(r_X\) 仅为大素数幂修正。保留全部素数幂与端点，不能直接删掉平方数。

## Fourier 与均方
Davenport 对 \(\mu\) 的全实频率指数和给任意对数节省。逐 \(t\) 求和、Abel 加入 \(1/\log n\) 后，会话得到
\[
\sup_\alpha|\widehat q_X(\alpha)|\ll_A N/\log^A N.
\]
Parseval 对冻结权 \(F\) 给
\(\sum_h|(q_X*F)(h)|^2\ll_A N^3/\log^A N\)。
用多对数网格处理 \(X,z,y\) 随 \(N\) 移动，记录同样的实际均方。因此 \(Q_a(N)=o(H_N)\) 除任意对数稀疏例外集外成立。

## 逐点缺口
一个孤立 \(H_N\) 级峰只贡献 \(H_N^2\ll N^3/\log^A N\)，均方无法排除它。充分目标仍是 \(\mathcal M_a(N)\le1.66H_N\) 对每个大偶数成立。
