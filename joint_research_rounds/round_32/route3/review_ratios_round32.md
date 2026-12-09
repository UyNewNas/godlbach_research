# R32 Ratios 独立审查

审查者：route3。日期：2026-12-08，Asia/Shanghai。

**结论：PASS，限于稿中明确的局部定理与充分条件。NEXT31、原坏 core 质量、原符号能量和 Goldbach 均未证明。**

审查对象：`../route2/ratios_round32.md`。

最终绑定 SHA256：`0403edfcb30dcec29e70a3fdf17f21d867ef711ef4b37b8aca78232b8057cd8d`。

本次逐式核对 §§2–7.1，独立重算原 c 全范围的裸候选渐近及随动下限余量，检查真实权、标签重数、子 core 范围和绝对／相对量词。§7.2–7.3 的外部机制仍作为未准入的研究入口；本审查没有为它们签发原算术输入。

## 1. 原权剥离与向上因子恒等式

对真实平方自由端点 m=cq 或 crs，q,r,s 与 c 不重叠，因此 \(f_\delta(m)\) 精确分解；每个新增粗素数的因子处在 \([1-t^{-4},1]\)。反射素数的对数处在 \([L+\log\alpha,L+\log\beta]\)。这直接给 (32.R5)，统一误差与 c 无关。

标签侧 \(\psi_c=1-\log c/L\ge1/3\)，故 \(\log q/\log(cq)=\psi_c+O(1/L)\) 的加性误差可转成相对误差。原 w、χ 继续乘在每一项上，非负性允许同一相对界求和；H_c=0 时双方都准确为零。没有假定 H_c 平滑或有正下界。

\(T_y\widetilde A=2\widetilde B\) 的两次出现来自对同一个 crs 先取 r 或先取 s，原反射素数与权完全相同。迭代得到 \((h+1)!\)，不是概率独立性。父 core 的标签限制 c≤D 不能传给子 core cr；以带 κ 的子质量替代裸正质量也会改变原 χ 和对数标签，主稿已正确禁止。

## 2. 统一裸供应：逐个误差均可支付

令 h=log x_c、a=log y。由 c≤N^{2/3} 得
\[
L/3\le h\le L,\qquad u/3\le h/a\le u,
\qquad a=L/u\longrightarrow\infty.
\]
小因子 r 的主求和中，另一素数参数至少为 \(\sqrt{\alpha x_c}\gg N^{1/6}\)，所以普通 PNT 的误差在全部 c 上一致。中间的 \(\pi(z)=z/\log z+O(z/\log^2z)\) 可由作者所引普通 PNT 的经典误差得到，不需要增长模数结果。

独立重写 Mertens 分部积分：若
\(F(t)=\sum_{p\le e^t}p^{-1}=\log t+C+E(t)\)，\(E(t)=O(1/t)\)，对
\(f(t)=1/(h-t)\)、\(a\le t\le b=(h+\log\alpha)/2<h/2\)，误差满足
\[
|[fE]_a^b|+\left|\int_a^bE(t)f'(t)\,dt\right|
\ll\frac1{ha}.
\]
积分主项为
\[
\frac1h\left[\log\frac{t}{h-t}\right]_a^b
=\frac1h\left(\log(h/a-1)+O(1/h)\right).
\]
这确认 (32.R14) 中需要 \(1/\log y\) 的随动下端余量；没有使用错误的统一 \(1/\log x_c\) 替代。

对 \(\ell\mid cN,\ell>y\)，数量至多 \(\log(cN)/\log y\ll u\)。一个被删除因子的另一素数至少为 y，因此其候选数至多 \(Cx_c/(\ell\log y)\)。累加得到
\[
O\!\left(\frac{x_cu^2}{yL}\right),
\]
相对 \(x_c\log u/h\) 为 \(O(u^2/(y\log u))=o(1)\)。即使两个坏素因子落在同一候选中，重复删除只增加这个上界，不影响方向。所有渐近对原 c 范围一致。

较小 r 的 π 差按一般闭区间记法可有 O(1) 端点项，作者已明确写出；在原 N 偶、c>1 且 (c,N)=1 的域中，闭下端的整性事实上会迫使奇数 c 整除8，因而不出现。加入 O(1) 不改变结果，且由已给误差吸收。

由 \(\log u_c=\log u+O(1)\) 得 M₂/M₁∼log u。这个结论只计裸候选；反射素数条件恰由 θ₁、θ₂ 接回，(32.R19) 的两个夹逼方向正确。没有在阈值附近自动删除质量。

## 3. G 的正确归一化与剩余量词

每个真实标签 m=cq 有 \(k_c=k(m)-1\)，故 \(J_c=(k+1)(k+2)/2\)。按原标签逐项换序得到 G/Z=E[a/J]；坏 core 标签同理，并非先给每个 m 选择一个标签。

令 \(q_N=\ell^2/((k+1)(k+2))\)。冻结 R29 的真实粗因子集中给 \(q_N\to1\) 于概率；低层概率的指数界使
\[
E[(q_N+1)1_{k<\ell/2}]
\le(\ell^2/2+1)O(u^{-I(1/2)})=o(1).
\]
高层 q_N≤4，故整体 \(E|q_N-1|=o(1)\)。这证明对全部 \(0\le h_N\le1\) 的统一绝对误差，允许 h_N=a 或 a_bad，且没有假设其均值不趋零。

因此 ABS 与 \(Ea_{bad}=o(1)\) 等价；NEXT31 蕴含 ABS；只在 Ea 有固定正下界的子序列上，才可反向变回相对结论。主稿保留了这些量词，没有为 G 或原 κ 供应新的正下界。小 Ea 支路使用冻结的有界回归连续性，范围一致。

## 4. 正则化熵门

τ>0 使倾斜与原 π 同支集。坏事件上 r<τ，故
\(\widehat\pi(B)\le2\tau/(\bar r+\tau)\)。二点 log-sum 与二元熵≤log2 给
\[
D(\pi\Vert\widehat\pi)
\ge\pi(B)\log\frac{\bar r+\tau}{2\tau}-\log2.
\]
当分母为正时可除，正是 (32.R25)。若 \(\bar r\ge\ell^{-b}\)、\(b<A_0+1\)，分母至少
\((A_0+1-b)\log\ell-O(1)\)，从而所列熵条件足以给坏质量 o(1)。它仍是待证原算术输入；有限二阶矩不推出该条件。

作者还将“八个真素数条件”改为“八个素数槽，重合按原标签聚合”，避免将所有非对角项误称为八枚互异素数。这不改变任何定理。

## 5. 独立有限证书与来源核对

`review_ratios_round32_certificate.py` 使用不同的有限正权：在真实中央反射素数、平方自由和互素支集上取诊断 δ=1，并保留 log(N−m) 为形式标签，独立核对一阶／二阶因子扩展。标签换序保留 log q/log m 的形式标签，使用明确的有理诊断 w、χ。另以三点概率和有理对数包络核验熵不等式。诊断 y=3、δ=1 与有理标签均不冒充原渐近参数或未知原掩码。

本审查实际打开作者的两篇讲义，核对 Notes 1 的 Theorem 15 和 Notes 2 的 Exercise 40。前者的积分中间记号确有把随动下端余量写得过强之处；主稿未使用它。普通 PNT 与 Mertens 的上述全称渐近由解析证明承担，有限证书不宣称验证极限。

- [Tao，254A Notes 1](https://terrytao.wordpress.com/2014/11/23/254a-notes-1-elementary-multiplicative-number-theory/)
- [Tao，254A Notes 2](https://terrytao.wordpress.com/2014/12/09/254a-notes-2-complex-analytic-multiplicative-number-theory/)

**可登记：三个局部结论与熵充分接口通过独立审查。不可登记：原 core 正供应、坏 core 费用已支付、原符号能量或强哥德巴赫完成。**
