# R34 谱线独立审查：极大平方坏输出与全坏行数

日期：2026-12-09，Asia/Shanghai。独立审查：Ratios 路线代理。

**结论：PASS，限于正文明确的 canonical matching 基本块、共同非退化窗口 ND、固定 \(\tau_*\)、近 \(\delta\) 真素数硬来源与原 \(F,Q,Z,\nu\)。新增一部分坏尾输出已付；全部坏尾输出、历史 SOURCE、上游 \(F^2\) 费用和强哥德巴赫仍 OPEN。**

## 1. 版本与实际审查范围

受审最终主稿：
\(\texttt{../route1/spectral\_round34.md}\)，
SHA256：
\(\texttt{91438c7afaee7c57f679d91b45b6b5c122d54c1da2c29c573b358b5068f90db9}\)。

逐式核读 §§1–8，重点独立推导：

- 真素数平方加权四矩与完整正负 Schwartz h 四矩。
- 原正包络、乘法 Parseval 的主字符归一化、异常行计数。
- 真实尾原子与辅助去 \(\mu^2\) 平方删量的支集区别。
- 同一 Z 的四硬窗低模绝对估计及原恒等项接口。
- 新 §6.2 非主区间四矩的 Gauss completion 自足证明，以及原全坏行数 \(19/40\)。
- 自归一化条件对原固定行平均所提出的中心化门。

回读冻结 R32 §§1、3、5–7，特别 (32.29)–(32.37) 原好坏行定义、共同 ND、完整 \(\Lambda\) 保留和准确 F；R30 的 \(Q=I\) 一侧/硬窗接口以及 R33 的原方向和未付边界。没有修改任何作者文件或旧轮。

## 2. 正包络没有替换真实支集

原 \(z_{i,d,n,h}\) 仍带 \(\Lambda(d)\mu(n)\)。被估计的近 \(\delta\) 硬配对子源只使用正文声明的真素数 d 和原互斥尾类型；canonical F 的完整预匹配集合没有预加近 \(\delta\) 删除。

另一方面，\(R_{K,i}\) 是 R32 的**辅助正删量**：先去掉 \(\mu^2(n)\)，再以重数加上真素数 \(\ell^2\mid n\)。因此其中 \(n=\ell^2m\) 完全合法。它只决定原行是否被选择，并未给真实带 \(\mu(n)\) 的尾原子添加该条件。若将平方条件放到后者，就会得到零源；主稿没有这样做。

固定窗口的统一 Schwartz 上界先给
\[
R_{K,i}(r)\le C\,\mathcal R_{K,i}(r),
\]
其中
\[
\mathcal R_{K,i}(r)
=H_i\sum_{d\asymp T_i\ {\rm prime}}\log d
\sum_{\ell\sim K\ {\rm prime}}\sum_{m\le CM_i/K^2}
\sum_{\substack{p\nmid h\\h\equiv rd\ell^2m\pmod p}}
(1+|h|/L_i)^{-A}.
\]
这是先逐项上界，再扩大正支撑；没有把原 \(|\widehat F_i|\) 假装成可分离权。对大 X，d、\(\ell\)、m 均小于 p 并为单位；无有效标签的 dyadic 层略去。所有常数依赖固定窗口和固定 A，不依赖选择的 r。

原共同 ND 保证在固定 \(\tau_*\) 上 \(U_i(\tau_*)\asymp B_i\)；主稿最终版本已把这一条件写入开头。下述相对阈值不适用于任意退化 cutoff。

## 3. 两个四矩与正确的均值/方差

### 3.1 真素数平方标签

\(8K^2<p\) 时，若 \(\ell_j\le2K\)，则
\[
(\ell_1\ell_2)^2\equiv(\ell_3\ell_4)^2\pmod p
\]
只能给两个正整数积相等：两个积 A、B 的和至多 \(8K^2<p\)。唯一分解只留下两种无序配对，完全重复项计一次。因此对任意复权准确有
\[
\frac1{p-1}\sum_\chi\left|\sum_\ell a_\ell\chi(\ell^2)\right|^4
=2\left(\sum_\ell|a_\ell|^2\right)^2-\sum_\ell|a_\ell|^4.
\]
本轮全部有效 \(\ell\ll\sqrt M\)，而 \(M\ll p\)，所以大小条件最终一致成立。它使用大乘积集对应的少碰撞，而不是再次假设小倍增。

### 3.2 完整 Schwartz h

对初区间长度 U，乘法碰撞数由整数积 \(a,b\le U^2\) 分组，并用除子数上界得到
\[
J_p(U)\ll_\epsilon U^{2+\epsilon}+U^{4+\epsilon}/p.
\]
这一证明允许 \(U>p\)，并排除 p 倍 h；任意有界系数或子区间由绝对值上界控制。

正负 h 分开，再对 \(|h|\asymp2^jL_i\) 在归一化字符 \(L^4\) 中使用 Minkowski。每层的衰减 \(2^{-Aj}\) 同时支付两种能量项。因 \(L_i\asymp\sqrt p\)，得到
\[
\frac1{p-1}\sum_\chi|B_h(\chi)|^4\ll_\epsilon L_i^2X^\epsilon.
\]
远至 \(2^jL_i\ge p\) 的所有层都仍在该可和主控中。没有有限频率截断，也没有漏去主字符。

### 3.3 原行 Parseval

每组单位 d、\(\ell\)、m、h 唯一确定 \(r=h/(d\ell^2m)\)。故
\[
\overline{\mathcal R}_{K,i}
=\frac{H_i}{p-1}\left(\sum_d\log d\right)
\#\{\ell\sim K\}\,m_K\sum_{p\nmid h}\beta_i(h)
\ll B_i/K.
\]

准确减去该主字符后，Parseval 给
\[
\sum_r|\mathcal R_{K,i}-\overline{\mathcal R}_{K,i}|^2
=\frac{H_i^2}{p-1}\sum_{\chi\ne\chi_0}
|D(\chi)P_K(\chi)M_K(\chi)B_h(\chi)|^2.
\]
只先用 \(|D|\ll T_i\)、\(|M_K|\ll M_i/K^2\)，随后对 \(P_K,B_h\) 用字符 Cauchy。其两个四矩包含主字符只是合法正上界；前面的中心化已经准确完成。结果是
\[
\sum_r|\mathcal R_{K,i}-\overline{\mathcal R}_{K,i}|^2
\ll_\epsilon H_i^2T_i^2(M_i/K^2)^2\,K L_iX^\epsilon
=\frac{H_ipB_i^2}{K^3}X^\epsilon.
\]
最后使用的是 \(H_iL_i=p\)，并没有混淆物理 H 与 Poisson 频率 L。

## 4. 从原事件到真正可付的坏尾输出

按 \(K=2^jZ_1\) 求正包络和，其均值总和 \(O(B_i/Z_1)=o(B_i)\)；中心 \(L^2\) Minkowski 的 \(K^{-3/2}\) 几何和收敛。原事件
\[
R_{>Z_1,i}(r,\tau_*)>U_i(\tau_*)/8
\]
蕴含包络偏离均值至少固定倍数 \(B_i\)。因此对**每个**原素数模数 p：
\[
|\mathcal B_{{\rm hi},i}(p)|\ll_\epsilon H_ipZ_1^{-3}X^\epsilon.
\]
这是剩余行 r 的计数结论；没有改成平均 p，也没有把扩大包络定义的集合充当原 G。

原秩一 Gram 部分为
\[
-\frac1{Z_pF_rF_s}.
\]
任意 \(|\text{mask}|\le1\) 的实际原子配对，包括四硬窗，在两侧各付原 C¹ 包络后，有
\[
|\text{低模硬配对}|
\le2\mathcal K^2\sum_p|\varpi_p|^2\frac{|I_p||J_p|}{Z_p}.
\]
这里确实付 \(\mathcal K^2\)，不能写成一侧能量接口的线性 \(\mathcal K\)。它保留完整的原 Z 和原模数权，未删行重归一化。该估计直接在硬窗原子上成立，不新增 Fourier 逐壳费用。

取 \(I=E_{\rm hi}\)、\(J=I_Y\)，以 \(Z_p\gg p^2/W_p\) 和 \(W_p\asymp B_1B_2\) 得低模总价
\[
V_\nu^2X^{93/40-3\beta+\epsilon}.
\]
原恒等部分只支持同一行。因 \(J\supset I\)，它正是 \(Q=I\)、两端都选 I 的原尾—主硬配对；选择器固定于 \(\tau_*\)，仍在旧母界之外删行。原软转移和薄边图的正主控保留，费用 \(763/480\)。

令 \(\beta=49/200\)，则
\[
39/40-3\beta=6/25,\qquad
93/40-3\beta=159/100,
\]
\[
763/480<159/100<8/5.
\]
故新扇区及与旧好尾输出的合并价为
\(V_\nu^2X^{159/100+\epsilon}\)。原 \(\nu\) 未知时仍必须保留 \(V_\nu^2\)。

同一个坏行剩余集准确满足
\[
E_{\rm rem}\subseteq
\bigcup_i\{R_{Z_0<\ell\le Z_1,i}>U_i/8\}.
\]
理由是在发生原坏事件的同一侧，\(R_{>Z_0,i}>U_i/4\)，而 \(R_{>Z_1,i}\le U_i/8\)。阈值没有跨两侧错配，也没有把此条件解释成真实尾 n 含平方。

## 5. 新 §6.2 的非主四矩改进

### 5.1 两个先行分配

把 D 与 \(P_K\) 一起做四矩，在 \(T_i^2K^4\ll p\)、\(\beta<3/40\) 时可按整数唯一分解分开两种真素数窗，给归一化能量 \(O_\epsilon(T_i^2K^2X^\epsilon)\)。代入后行数价格为 \(4/5-3\beta>23/40\)，所述停止正确。

把 m 与 h 做全字符四矩，得到
\[
H_ip/M_i+H_i\sqrt p/K^2.
\]
两项相等的阈值是 \(\beta=7/80\)。原最小 \(Z_0=X^{1/400}\) 给第二项指数 \(129/200\)。这些费用均未被主稿写成最终足够价格。

### 5.2 Gauss completion 确实只用于非主字符

对于 \(1\le U<p\)，U≤√p 的情形由原除子界直接处理。U>√p 时，主稿的符号约定
\[
\widehat I_U(v)=\sum_{m\le U}e_p(-mv)
\]
与
\[
\sum_{m\le U}\chi(m)
=\frac{\tau(\chi)}p
\sum_{0<|v|\le(p-1)/2}\overline{\chi(v)}\widehat I_U(v)
\]
相容；例如展开右边，使用
\(\tau(\chi)\tau(\overline\chi)=\chi(-1)p\) 即验证。此式只对非主 \(\chi\) 使用，\(|\tau(\chi)|=\sqrt p\)。

\(\widehat I_U(v)\) 的系数不依赖 \(\chi\)。从 \(p/U\) 起分层并用有界系数除子四矩，每层的归一化 \(L^4\) 范数至多
\[
\left(U^{1/2}2^{-j/2}+p^{1/4}\right)p^\epsilon.
\]
第一项几何可和，第二项只有 \(O(\log p)\) 层；\(p^{1/4}\le U^{1/2}\)。调整任意小幂后确得
\[
\frac1{p-1}\sum_{\chi\ne\chi_0}
\left|\sum_{m\le U}\chi(m)\right|^4
\ll_\epsilon U^2p^\epsilon.
\]
没有把主字符的 \(U^4/p\) 藏进误差。

本题的正包络 m 和恰好是完整初区间，所以能合法使用该结果；若回到任意原多变量权，不能未经处理直接沿用这个非主四矩。h 端仍使用已经证明的完整 Schwartz 四矩。

### 5.3 全原坏行数与未闭合的价格

回到准确的非主 Parseval，d 和 \(\ell\) 保留一致界，对 m、h 作 Cauchy，得到
\[
\sum_r|\mathcal R_{K,i}-\overline{\mathcal R}_{K,i}|^2
\ll_\epsilon \frac{H_ipB_i^2}{M_i}X^\epsilon,
\]
对整个 \(Z_0\le K\ll\sqrt M_i\) 有效。dyadic 层数仅对数；原均值和仍为 \(o(B_i)\)。因此**同一个原坏行事件**
\[
|\mathcal B(p)|\ll_\epsilon X^{19/40+\epsilon}
\]
成立，G、F、Q、Z 和 \(\tau_*\) 没有变。

它带回原低模绝对界时只给
\[
V_\nu^2X^{27/20+19/40+\epsilon}
=V_\nu^2X^{73/40+\epsilon},
\]
仍大于 \(X^{8/5}\)。R33 的 \(X^{3/8}\) 抽象坏支撑也未被这条行数界排除。作者没有把全坏行数的改进误记为全坏输出已付。

## 6. 外部原文和自归一化边界

独立打开 Ayyad–Cochrane–Zheng 作者原文 PDF；页面无可提取文字，实际查看第2页截图的 Theorem 2(i)。它确为非主字符四矩，并允许任意整数平移区间；归一化后给 \(B^2\log^2p\) 的上界，与主稿一致。本审查未重读其全部证明；本轮实际使用的小幂版本已由上节的自足 completion 审过。

独立读取 de la Peña–Klass–Lai 原文的 (1.4)、Lemma1.4 和 Theorem2.1。正文使用的两侧 \(\lambda\) 指数假设与条件对称性前提正确。对原有限行随机变量，若
\(\mathbb E e^{\lambda A-\lambda^2B^2/2}\le1\) 在零附近两侧成立，则左边在0取最大值，求导给 \(EA=0\)。对所有相位 \(\phi\) 使用，即要求原坏行复逆权和均值为零。原 μ 符号及正包络没有供应此中心化。加人工独立符号或减未知条件均值会改变对象/留下未付漂移，因而正文的停止准确。

直接来源：

- [ACZ 原始论文](https://www.math.k-state.edu/~cochrane/research/xyuvmodp.pdf)，Theorem2(i)，原 PDF 第2页。
- [Self-normalized processes 原始论文](https://sites.stat.columbia.edu/vp/selfnormalized.pdf)，(1.4)、Lemma1.4、Theorem2.1。

## 7. 独立有限证书与保留的门

同目录 \(\texttt{review\_spectral\_round34\_certificate.py/.json}\) 为 PASS，绑定上述最终 SHA；只使用 Python 标准库和精确整数/有理数。

- 12 个带复有理权的真素数平方四矩恒等式。
- 5 个区间乘法能量/整数除子包络，包括 U>p 的情形。
- 3 个直接原行求和的准确均值、中心方差与乘积能量不等式。其有限 h 截断只测试代数；无限 Schwartz 尾由正文解析证明承担。
- 109 个非主字符的 Gauss completion：在整数分圆多项式商环中核验，无浮点复数近似。
- 9 个带非可分离掩码的低模 cap 验证，保留 \(\mathcal K^2\) 与完整 Z。
- 全部本轮新指数的有理数核算。

有限测试使用明确声明的有理诊断权，不冒充实际 \(\log d\)、平滑窗口或 Möbius 相消。旧真来源对应、统一渐近与概率量词由解析审查承担。

继续 OPEN：中等平方对应的剩余坏尾输出、原有符号逆权和、历史完整 SOURCE、原 \(\nu\) 规模、其它 \(\delta\)、完整素数幂硬来源、上游 \(\sum F^2\) 费用，以及逐偶数强哥德巴赫。

