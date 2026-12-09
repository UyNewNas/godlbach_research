# R24 来源卡与输入准入记录

日期：2026-12-08，Asia/Shanghai。此文件记录实际读取范围与迁移结论，不把检索命中、预印本声明或有限计算列为强哥德巴赫证明。

## 1. Alpöge：实际上传归档与声明准入

- 作者主页：<https://alpo.ge/>；公告所链归档：<https://alpo.ge/statements_only.tar.gz>。
- 本轮早期网页核查还读到 Waterloo 的 *Alpöge's 41 Lean files described*，Draft 0.5，2026-12-07：<https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/>。当时归档网页读取失败，说明页的相关内容由定向检索返回；该阶段没有新下载证据。
- **随后用户实际上传归档，已直接读取、解包并计算内容哈希。** 实测为 69,913 字节、41 份 Lean 文件、7,424 行，SHA-256 为 8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796。此为本次字节证据，不再只是说明页所报版本。
- 全部 41 个主定理为 theorem statement : Statement := sorry；未发现其他顶层 lemma/theorem。三组十文件共 4,367 行全文核读；余十一文件两份全文、九份核查 Statement 及相关对象定义。未编译，未认证全部自定义对象与标准理论的语义等价性。
- 归档未固定 Lean／Mathlib 版本；四十文件 import Mathlib，ArtinHolomorphy 使用若干 Mathlib public import。没有本包内已证明的重大定理依赖链。
- 实际迁移：对原 J23 贡献点约分后，已由平方自由和 pr 整除得到 rad(abc)>2c，因此直接 ABC 不增加约束；原不交素数窗口有 |AC|=|A||C|，和积析取的乘积集分支自动满足；几何、ERH 和有效判定接口也逐对象核查，未获得原联合计数或带符号谱估计。
- 准入决定：这份归档提供声明，不提供重大结论证明；未将其中 ABC、ERH、Vojta、有效 Mordell 等加入任何本轮无条件依赖。不评价作者另有而未取得的证明。
- 完整直接证据见 abc_audit/Alpoge_Archive_Direct_Audit_20261208.md、四份专题报告及两个逐文件 JSON；原归档与源文件保留于完整包。

## 2. 官方数学稿库刷新与去重

本轮只读刷新 `openai/math` 的 HEAD、README、history、CONTENTS：

<https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68>

HEAD 仍为 `231fff3d84657fd4e36282e32c099d048bbe6b68`（2026-12-05），与 R23 相同。目录列 736 篇稿、376 个 family。README 将其定位为研究原始资料，不能把收录当作定理认证。本轮做目录关键词刷新及目标性追引，**未声称重新精读全库**。Family 011 的 Poisson–Dirichlet／prime-predecessor 材料与 R9 同稿，没有新版本，不重复登记为成果。

## 3. Ratios：概率模型与新的移位素数稿

### 3.1 Gorodetsky：已沿用的实际输入

*A Kubilius model for sieve-theoretic sequences*：<https://arxiv.org/pdf/2608.14190>。

R23 已核读 Theorem 2.3、Lemma 5.1、Corollary 5.2，并给出增长反射中心的独立接口核算，包括 BV 最大剩余类、BT、维数常数及原归一化精度。R24 重新核对该推论，未把它重新命名为新成果。新工作从该总变差估计出发，支付罕见正权倾斜、粗糙平方因子及互素条件，得实际正基测度比较。

### 3.2 Lü–Wang–Wu：读取了方法，没有准入整篇新主定理

*On the Hardy–Littlewood–Chowla conjecture*：<https://arxiv.org/pdf/2610.20242v2>，2026-11-19 修订，PDF 标注 11-20，共 75 页。

实际阅读位置：Theorem 1、Remarks 1–3、§2.3、Proposition 4.2、(4.54)、(4.62)–(4.66)、(4.110)–(4.116)、Lemma 5.2、Proposition 5.3。

陈述核查：Theorem 1 针对固定平移的 Möbius 和；Remark 3 对与主尺度同阶的平移另外提及 Quasi-RH，并留待补细节。本轮原对象是增长的反射中心，且含 `w_N κ_N f_δ` 联合权，需要更细的归一化精度，不能直接调用。

具体迁移测试：原稿所用 `log p ≍ (log N)^a`、`a<1/5` 的辅助素数块，在本轮原正权下只覆盖趋零质量。R24 证明该辅助权的原 L² 重构误差不趋零，随后自行构造 `δ log p` 尺度上的替代权。扩大块后，原模数范围和高矩转换费用不再自动可用。全文未完整审定，未作为本轮无条件主定理输入。

### 3.3 其他跨域候选与去重

- O'Donnell，*Analysis of Boolean Functions*，作者全文：<https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf>。核读 Definitions 8.26–8.27、Proposition 8.28。产品噪声机制可写出，但没有得到真实条件均值的噪声稳定性，未声称符号相消；类似入口已在 R9 出现。
- Aquila，*Conditional results at N-p*：<https://hexagonmath.org/pdf/2611.00959v1>。本轮再核摘要和显式反射假设；R1 已读，条件估计未转成无条件供应。

## 4. 谱路线：三类原文与准确使用范围

### 4.1 Wolke 的素数模数大筛

Iwaniec，*The large sieve with prime moduli*，Rev. Mat. Iberoam. 38 (2022)，2337–2354，DOI 10.4171/RMI/1381。

原文：<https://ems.press/content/serial-article-files/39116?nt=1>。

本轮由分支与主代理分别读取，主代理还截图核对第 1 页 Theorem 1 (D. Wolke)、(1.3)：任意复系数，长度 `M≤Q²(log Q)^−8`，费用 `Q² log log Q / log(Q/√M)`。在本题 `Q=X^(13/20), M≈X` 时，分母为固定正倍数的 `log X`。不使用需要额外系数条件的 Theorems 2–3。

### 4.2 协变 Sobolev

Van Schaftingen–Winter，*Trace theory for gauge-covariant Sobolev spaces*：<https://arxiv.org/pdf/2501.17254>。

读取式 (2.4)、Lemma 2.1 及相关定义。R24 实际使用的是自行证明的一维平坦规范恒等式和秩一投影交换子，未用高维迹定理替代当前原投影的能量估计。

### 4.3 Schur 选择核的几何

Parcet–de la Salle–Tablate，*The local geometry of idempotent Schur multipliers*：<https://arxiv.org/pdf/2312.02895>。

读取 Theorem A 与零曲率／局部三角条件。正阈值行列式域的纤维法向不平行，因而不能期待维数无关的通用连续 Schur 界。该定理**没有**否定实际有限算术网格的 `X^ε` 或对数费用，更没有给 Goldbach 相关的下界。R24 只据此停止无条件套用通用乘子常数的尝试。

### 4.4 历史来源恢复

固定历史仓库：`UyNewNas/godlbach_research@64c7cca1269290bbaaf85ddaa6a3ddeda4a31952`。

定向只读核对原 `round_29.md`、`round_30.md`、`STATUS.md`；原 R30 与本地 1519 字节重建摘要相同，Git blob 为 `f1fc4271c0849f5ffe8032291f1566cbceb3eb56`。STATUS 明确记录 R02–R34 为重建要点，并列出原逐变量权、Fourier 尺度／测度、dyadic 分解等未闭合义务。另查持久文件候选，未取得更完整 R30 式。

这项结论仅限实际检索及原档案自述，不宣称所有可能历史记录都不存在。R39 的基本 Poisson 块只作为局部归一化来源；不把它自动等同完整旧 Wα。

## 5. 导子：最大化与算术分布分开支付

- Lewko–Lewko，*A Variational Barban–Davenport–Halberstam Theorem*：<https://arxiv.org/pdf/1111.6190>，Theorems 11–12、Lemmas 23–24。
- Mehlhop，*Vector-Valued Maximal Inequalities and Multiparameter Oscillation Inequalities for the Polynomial Ergodic Averages Along Multi-dimensional Subsets of Primes*，J. Fourier Anal. Appl. 30, 61 (2024)：<https://link.springer.com/article/10.1007/s00041-024-10119-6>，§2.2 Proposition 6、§2.6 Proposition 11。
- Meaney，*Remarks on the Rademacher–Menshov Theorem*：<https://maths.anu.edu.au/files/CMAProc42-meaney.pdf>，Proposition 2.1、§4.1。

R24 给出自己的固定有限特征矩形最大大筛证明，精确支付两次 dyadic 对数费用。SW 始终用于未作 Fourier 调制的实际长素数区间。没有将 BDH 均方、遍历平均或单纯区间形状视为逐中心联合计数的证据。

## 6. P5/P7：几何群论及符号支配

Belk–Bleak–Matucci，*Embedding Right-Angled Artin Groups into Brin–Thompson Groups*：<https://arxiv.org/pdf/1602.08635>，Theorem 2.1。

该入口要求为动作构造实际 ping-pong 区域；R24 自行验证当前矩阵的两个斜率区域及左右作用。没有根据交换图宣称九流群就是某个 RAAG，也没有把几何返回当作素数供应。

七步以内的额外结论依赖一般参数的主单项式支配引理与精确整数指数覆盖。其证书不是抽样若干参数值；交叉审查必须另外检查归约、对称轨道覆盖和解析引理。最终审查状态见本轮 review 文件。

## 7. 准入清单

| 类别 | 可用范围 |
|---|---|
| 经典大筛、SW、PNT、有限域字符恒等式 | 在正文逐项核实参数后使用；SW 不自动给有效阈值 |
| R23 增长中心 Kubilius 推论 | 本轮作为已写出的沿用输入；罕见权归一化另证 |
| 本轮自主局部推导 | 以各分支正文、交叉审查及范围说明为准 |
| Alpöge 的声明型材料 | 不作为已证明 ABC／GRH 输入 |
| LWW 新主定理 | 未审完整证明；仅阅读和测试具体方法接口 |
| 条件反射论文、通用 Schur／扩张性类比 | 没有满足实际量词前，不作为目标估计 |
| Python 有限证书 | 核有限代数、类型覆盖及严格常数；不验证无限渐近或全局哥德巴赫 |
