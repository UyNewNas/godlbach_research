# Round 3 — 四次根截断及四类合数余项

> 归档类型：会话研究记录（根据本次会话逐轮整理，非逐字转录）。本轮的“已推导/已核验”指会话中给出的推导与核验声明，**尚未独立审稿或形式化验证**；不能视为强哥德巴赫猜想已证。

## 结构调整
借 Motohashi 有限卷积 BV 闭包，讨论把 \(F_N\) 的模数分布延伸到 \(N^{1/2}/\log^B N\)，选择 \(X=N^{1/4}/\log^C N\) 重新拆 Vaughan。保留平方自由与互素修正，按 \(n=s_X(n)t_X(n)\)（小于 \(X\) 的素因子部分与大素因子部分）定义
\[
D_X(s)=\sum_{\substack{d\mid s\\d\le X}}\mu(d).
\]
在排除高次素数幂例外后，余项合数系数为
\[
h_X(n)/\log n=-D_X(s_X(n))\log t_X(n)/\log n.
\]
当 \(1<\mathrm{rad}(s_X(n))\le X\)，\(D_X(s_X(n))=0\)。

## 四类剩余
\[
\mathcal{II}_X=-\mathcal R_2-\mathcal R_3-\mathcal M_1-\mathcal M_2+o(H_N).
\]
\(\mathcal R_j\) 为 \(j\) 个大素因子乘积，\(\mathcal M_j\) 为光滑 \(s>X\) 乘 \(j\) 个大素因子，权 \(\log t/\log(st)\) 与 \(D_X(s)\) 全部保留。四大素因子与部分混合边缘按绝对值可压小。

## 未证目标
\[
\mathcal Q_N:=\mathcal R_2+\mathcal R_3+\mathcal M_1+\mathcal M_2\ge-1.63H_N.
\]
不能因核可分解就把四个符号相关逐项宣称为零。
