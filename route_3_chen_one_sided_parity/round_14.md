# Round 14 — 高奇数缺损吸收的单侧改进

> 归档类型：会话研究记录（根据本次会话逐轮整理，非逐字转录）。本轮的“已推导/已核验”指会话中给出的推导与核验声明，**尚未独立审稿或形式化验证**；不能视为强哥德巴赫猜想已证。

## 点态吸收
在六个高奇数缺损层 \(\mathcal O\) 上，检验实际 \(q_X\) 系数得到
\[
0\le g_a(n):=q_X(n)^+1_{\mathcal O}(n)\le d_N(n).
\]
定义
\[
\mathscr R_a=-(q_X*F_N)(N)-(1_{\mathbb P}*g_a)(N),
\quad
\mathscr A_a=(1_{\mathbb P}*(d_N-g_a))(N)\ge0.
\]
故 \(\mathscr R_a\le-(q_X*F_N)(N)\)，原 Chen 链改写为
\[
2G(N)\ge(1.666+o(1))H_N-\mathscr R_a
+\mathscr A_a+R_{\rm small}.
\]
仍以 \(\mathscr R_a\le1.66H_N\) 为充分未证目标。

## 实际作用
“素数端 × 高奇数因子缺损层”中 \(q_X>0\) 的不利贡献可以逐项由 \(d_N\) 支付。修正后 \(\widetilde F=F_N-g_a\) 满足 \(|\widetilde F|\le|F_N|\)，但一变量主项的平移会抵消表面的常数收益。剩余“合数×合数”正项仍存在，不能宣布全核非正。
