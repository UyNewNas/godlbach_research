# R28 一手来源与准入卡

本表记录实际阅读与用于当前论证的范围。检索日期：2026-12-08（Asia/Shanghai）。外部论文或网站的声明不等于本项目已完成证明，也不等于已运行其形式化内核。核心新引理在各路线主稿中自证。

## 1. 新修订与原核

### Dong–Robles–Zeindler

- 原文：[arXiv:2601.00292v3](https://arxiv.org/html/2601.00292v3)，2026-11-20；[版本记录](https://arxiv.org/abs/2601.00292)。
- 根代理实际读取：Theorem 1.1、Corollary 1.1、Theorem 1.3 的 (1.6)–(1.8)、§6.1–6.3 及修订说明。
- 状态纠正：v2 曾撤回，v3 是修订后的现行稿；不能沿用旧搜索摘要的撤回状态，也不能沿用旧指数。
- 范围：主分子 \(a\le \max(M,N)^{1/10}\)；§6.3 的分子平均另到 \(A\le X^{1/4-\eta}\)。原导子的 \(Nh\) 共同分子和谱母式的全部 \(jh\) 范围未通过。
- 行列式应用：两轴固定光滑权，两轴任意系数，四轴同阶；原 P5/P7 的四轴真素数与非平衡尺度未通过。
- 准入：更新版本状态并核对条件；不替代原算术缺口。
- 根代理检索标识：turn344521421view0、turn471840414view2、turn837687645view1。

### Pascadi

- [正式 GAFA 论文](https://link.springer.com/article/10.1007/s00039-026-00746-0)，2026-08-21。
- 实际读取：正式正文，特别是 Theorem 7.1 的普通 Kloosterman 核、长度及因子依赖；根代理复查正式版，未再声称为全新方法。
- 准入：原 \(e_c(\nu\bar s\bar t)\) 的完备化不同，不能直接套。R28 conductor (28.C12)–(28.C13) 给出精确变换及费用接口。
- 根代理检索标识：turn846421372view1。

## 2. 谱线的 Schur 与半代数方法

- Parcet–de la Salle–Tablate，[正式全文](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/local-geometry-of-idempotent-schur-multipliers/8A68B1A1D919C7C2E4C3525BD56EE549)，Forum of Mathematics, Pi 13 (2025), e14；[arXiv](https://arxiv.org/pdf/2312.02895)。
  - 路线读正式 Theorem A；根代理打开正式原文并定位 Theorem A。
  - 一般 Schur 乘子需要其横截几何等条件。本轮自证的是实际薄层正邻接矩阵的 \(\ell^2\) 范数，没有宣称任意矩阵输入上的统一乘子范数。
  - 根代理标识：turn349378283view3、turn482276165view4。
- Fox–Pach–Sheffer–Suk–Zahl，[原论文](https://arxiv.org/pdf/1407.5705)，v2，2015-11-22。
  - 路线读 Theorems 1.1–1.2 的固定复杂度、维数及禁完全二部图条件。
  - 原薄图没有已证统一禁图条件；本轮用整数内容积替代该未付条件。
- 反向查询：两篇题名配 correction、erratum。未检得改变此处接口的正式修正，不据此宣称全文已认证。

## 3. Ratios 的概率、信息与算法

详见 route2/ratios_round28_sources.json。

- Raginsky，[Strong Data Processing Inequalities and Φ-Sobolev Inequalities for Discrete Channels](https://arxiv.org/pdf/1411.3575)，v4，2016-03-30。
  - Definition 3.1、Proposition 3.1、Theorem 3.2；根代理亦打开原文并定位 Definition 3.1。
  - 本题完整 Bayes 纤维核的散度比自证为1，不满足严格收缩。
  - 根代理标识：turn349378283view0、turn482276165view3。
- Anari–Liu–Oveis Gharan，[Spectral Independence in High-Dimensional Expanders and Applications to the Hardcore Model](https://arxiv.org/pdf/2001.00303)，v3。
  - 路线读 Definitions 1.1–1.2、Theorem 1.3 的全部条件钉住量词；不从边际 TV 推这些条件。
- Mossel–O’Donnell–Oleszkiewicz，[Annals 正式全文](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n1-p05-p.pdf)，2010。
  - 路线读 Hypotheses 2–3、Theorems 3.18–3.20 的最小原子、平滑及低阶条件。
  - 活跃偏置趋零；单坐标影响自动小，仍不能忽略原总谱尾。
- O’Donnell–Saks–Schramm–Servedio，[作者原文](https://www.cs.columbia.edu/~rocco/Public/focs05osss.pdf)，FOCS 2005。
  - 路线核读 revealment 定义与主不等式。R28 的加权查询上界另行自证，不倒置 OSSS 的方差方向；真实条件采样算法预算仍未知。
- 四篇均实际反查版本/勘误；没有从跨领域一般定理推出原符号二次和已经小。

## 4. 导子的压缩感知

- Bandeira–Fickus–Mixon–Wong，[The road to deterministic matrices with the restricted isometry property](https://arxiv.org/pdf/1202.1234)，v2；[正式刊物记录](https://scholar.afit.edu/facpub/627/)，2013。
- 根代理与独审者均读取 Definition 12、Theorem 13、Lemma 11；根代理进一步读附录的集合指示凸化、系数分层、复系数扩展。
- 准入：从真实所有不交行子集上的 flat correlation 输入推 \(\|E\|\ll\kappa\log a\) 可用；原输入尚未证明。
- 不消费 Paley RIP 猜想或 Gaussian 独立条目定理作为原核结论。
- 根代理标识：turn471840414view0、turn760412073view1、turn760412073view2、turn837687645view0。
- 反向搜索包括 restricted isometry flat correction、centered Gram coherence high moments deterministic；一般双中心 \(HGH\) 与本题减对角 \(KK^*-bI\) 的区别已保留。

## 5. P5/P7 的轨道与素数供应

- Bourgain–Gamburd–Sarnak，[Affine linear sieve, expanders, and sum-product](https://www.ias.edu/sites/default/files/math/Bourgain_Gamburd_Sarnak_Affine.pdf)，Inventiones 179 (2010)。
  - 路线读 Theorems 1.1–1.2 与素数饱和猜想；扩张及有界素因子数不替代原六素数。
- Nevo–Sarnak，[Prime and Almost Prime Integral Points on Principal Homogeneous Spaces](https://arxiv.org/pdf/0902.0692)。
  - 路线与根代理核读 Theorem 1.4、Remarks 1.5；全素数矩阵结果要求阶数至少3。
  - 二阶、随 N 变化的闸门、原不等尺度窗和原联合权未由该结果供应。
  - 根代理标识：turn349378283view2、turn482276165view0。
- 新 determinant 稿见第一节。三篇均反查 correction/erratum，未发现可改变本次范围核对的官方修正。

## 6. 四元数的矩问题

- Lasserre，[A new look at nonnegativity on closed sets and polynomial optimization](https://arxiv.org/pdf/1009.0125)，v3，2011-05-12。
- 路线读 Theorem 3.2、(3.3)–(3.4)，根代理亦打开原文并定位该定理与其后说明。
- 本题有限 CRT 集满足紧支撑条件。真实公共因子子源的负平方测试是稿内算术，不是对 Lasserre 定理的反例。
- 根代理标识：turn349378283view1、turn482276165view2。
- 不把有限阶 PSD 误作全层级，不把未知原权系数视作已知矩。

## 7. OpenAI 与其他前沿记录刷新

- [OpenAI 数学库](https://github.com/openai/math)，本轮主分支固定到 231fff3d84657fd4e36282e32c099d048bbe6b68，与 R27 相同。
- README 与 history 全读；CONTENTS 作机制关键词扫描并读匹配条目，不声称全库736篇逐篇阅读。
- 本轮新增实际读稿：[Conditional coordinate sweeps and analytic transfer](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Conditional-coordinate-sweeps-and-analytic-transfer-September-26-2026) 的 introduction、paths、analytic 三节。
- 未读并未认证该稿的全部稀疏估计、张量密度和归纳主体。本文只保留明确的独立条件线律与复圆盘收缩机制；它们未接到原逆素数核。原源文本仅作研究缓存，不附整篇外部论文。
- [RH/GRH 项目原始记录](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)：核对页面记录与版本，未重跑外部内核，也未当作 Goldbach 输入。
- [Goldbach 谱桥 Issue 16](https://shoal.club/shoal/goldbach-spectral-bridge/issues/16)：检查仍开放及相关逆判据边界，未认领解析主缺口已解决。
- 机器记录：openai_refresh_round28.json。

