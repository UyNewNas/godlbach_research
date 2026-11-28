# Route 3 — Chen 单侧奇偶缺口 / One-sided parity gap

**研究归档：2026-11-26 至 2026-11-28，会话中 28 个连续研究回合。**

这些 `round_x.md` 是根据本次 ChatGPT 会话逐轮整理的**研究纪要（不是逐字转录）**。每轮按原始顺序记录关键定义、公式、常数、误差预算、后续修正及未解决步骤。较早回合提出的充分条件可能在后续回合被修改、削弱或撤换，不能把所有回合的结论不加核验地同时视为已证。外部数学论文中的定理仅作为引用输入；本仓库**没有**独立复现实验、计算证书或 Lean 形式化验证。

## 总体目标及最重要的未解问题

对固定大偶数 $N$，研究 Chen 型粗糙支持上的符号缺口，设 $G(N)=\#\{p+q=N:p,q\in\mathbb P\}$、$H(N)=C(N)N/(\log N)^2$。起始归约利用 $z=N^{1/10},y=N^{1/3}$，建立 $2G(N)\ge A_N-K_N$，其中 $K_N$ 含实际 Liouville/Möbius 反射相关。

随着推导推进，目标经历了 $B_N+T_N-U_N\le2.63H$、Vaughan Type II、四类 $R_2,R_3,M_1,M_2$、吸收后的 $\mathscr R\le1.66H$、局部 $J_a\le H/5$，以及最终在固定素数盒中精确的 $\mu(h)B_E(k)$ 双线性余项。**没有证明对每一个充分大偶数的所需单侧相关界，更没有完成强哥德巴赫猜想。**

## 逐轮索引

- [round_15.md](round_15.md) — 
- [round_16.md](round_16.md) — 
- [round_17.md](round_17.md) — 
- [round_18.md](round_18.md) — 
- [round_19.md](round_19.md) — 
- [round_20.md](round_20.md) — 
- [round_21.md](round_21.md) — 
- [round_22.md](round_22.md) — 
- [round_23.md](round_23.md) — 
- [round_24.md](round_24.md) — 
- [round_25.md](round_25.md) — 
- [round_26.md](round_26.md) — 
- [round_27.md](round_27.md) — 
- [round_28.md](round_28.md) — 

前半段：[round_1.md](round_1.md) · [round_2.md](round_2.md) · [round_3.md](round_3.md) · [round_4.md](round_4.md) · [round_5.md](round_5.md) · [round_6.md](round_6.md) · [round_7.md](round_7.md) · [round_8.md](round_8.md) · [round_9.md](round_9.md) · [round_10.md](round_10.md) · [round_11.md](round_11.md) · [round_12.md](round_12.md) · [round_13.md](round_13.md) · [round_14.md](round_14.md)。

## 复核原则

1. 先核验原始算术权、支持、归一化、互素条件及端点，再处理渐近与常数；所有数值证书需要重新提供可运行计算或严格证明。
2. 分清“文献给定”“会话中的代数归约”“按已有定理推得的条件上界”“未经独立验收的证明声明”“明确未证”，尤其不将几乎所有偶数结果当成逐个偶数结果。
3. 任一后续研究应从最近未闭合的 $\mu(h)B_E(k)$ 中间区、实际反射相关与全局数值预算开始，避免重做已经记录的尝试。

## 来源与版本

- 来源：当前会话中“主攻 3：Chen 单侧奇偶缺口”及其 27 次继续（按出现顺序编号为 Round 1–28）。
- 原始会话并未作为附件导出。此归档为**有损重构版**；若需逐字记录，须另提供会话导出以便校对。
- 外部文献链接与具体适用条件需独立复核，不能仅凭会话中的引用认定定理可靠或已满足全部假设。
