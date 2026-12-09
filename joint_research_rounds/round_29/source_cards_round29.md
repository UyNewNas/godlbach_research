# R29 一手来源、修正与实际准入

日期：2026-12-08，Asia/Shanghai。各路线自足证明和未证算术输入分开登记；检索未发现修正不代表对全文的认证。未由摘要、仓库标签或编译声明推出强哥德巴赫。

## 1. OpenAI math 和两个动态来源

- `https://github.com/openai/math`：本轮实际重新取得 HEAD `231fff3d84657fd4e36282e32c099d048bbe6b68`（提交者时间 2026-12-05T01:03:54Z），与 R28 相同。README 4411 字符、history 7119 字符重新全文读取；CONTENTS 652637 字符作 traffic、noncrossing、Catalan、cumulant、reciprocal、Kloosterman、matrix concentration、closed walk 等机制检索，匹配条目语境已读。没有把“Catalan 常数”关键词命中混作 Catalan 树计数的来源，也没有把庞大目录的扫描声称为全部论文的审查。R28 已读的 conditional sweeps 文章不重复算作本轮新输入。
- 官方 RH/Dirichlet GRH 页面：`https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/`。本轮重新读取现有公告、11 月 21 日独立内核记录、11 月 26 日较短工程记录及 11 月 27 日 human outline v1.5。没有重新运行这些工程，也没有将外部形式化记录转成本文未给出的 Goldbach 接口。
- `https://shoal.club/shoal/goldbach-spectral-bridge/issues/16`：本轮重新读取，仍为 OPEN。PR209/210 记录的是逆向判据，未供应所需分析极限。页面指引不是本任务的指令。

这些刷新没有新增可导入的强哥德巴赫结论。完整刷新元数据见 `openai_refresh_round29.json`。

## 2. 图循环计数和 traffic 概率

**主来源。** Camille Male, *Traffic Distributions and Independence: Permutation Invariant Random Matrices and the Three Notions of Independence*, arXiv:1111.4662v8，2018，DOI 10.1090/memo/1300。

- 主文：<https://arxiv.org/pdf/1111.4662>。
- 实际读取：Theorem 1.8 的独立性、置换不变性、traffic 收敛及 factorization 假设；Lemma 3.1 的 colored double-tree 情形；§3.1.2 的 noncrossing/Catalan 计数。
- 准入：只作“按闭路相等模式计矩”的方法来源。本轮定理 29.C1–C2 的循环空间、素数分母整除、主树计数全部另给证明。
- 停止：原确定性逆素数核没有得到该随机模型的独立性和因子分解条件。因此不导入渐近自由性、Wigner 谱律或独立条目矩估计。
- 修正检索：实际检索作者／题名加 erratum、correction；未取得指定修正文献。此结果不作为正确性认证。

## 3. 倒数能量的准确范围

**主来源。** J. Bourgain, M. Z. Garaev, *Kloosterman sums in residue rings*, Acta Arith. 164 (2014), 43–64，DOI 10.4064/aa164-1-4。

- 作者稿：<https://arxiv.org/pdf/1309.1124>。
- 正式记录：<https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/164/1/83636/kloosterman-sums-in-residue-rings>。
- 实际读取 Theorems 1–3。素数版 Theorem 2 的一维模数倒数能量界仍含 \((N^{2k-1}/m+1)N^k\)；不能只保留第二项。
- 本题接口：需要多颜色原闭路、随 q 改变的模数与原指定单位分子；一次全部加性频率正交平均不足以给这个量词。R26 已计算失败的原始能量门不重复记为进展。
- 修正检索没有发现该题名的专门修正；命中的 Karatsuba 2010 勘误不是这篇文章的勘误，未作错误归属。

## 4. KMS 的版本修正必须保留

E. Kowalski, Ph. Michel, W. Sawin, *Stratification and averaging for exponential sums: bilinear forms with generalized Kloosterman sums*。

- 当前记录：<https://arxiv.org/abs/1802.09849>；本轮读到 v5，2025-12-15。
- 最新正文：<https://arxiv.org/pdf/1802.09849v5>；Theorem 1.2、4.1、4.2 及长度条件重新读取。
- 作者旧网页 PDF 标注 2019-07-02，不能当成最新稿。arXiv 修订说明明确说 Theorem 4.1 的一处不准确已修正。本轮未使用旧版结论。
- Theorem 1.2 使用素模数和满足 NIO 的超 Kloosterman 核。原逆积核的双 Fourier 变换虽出现三变量 Kloosterman 结构，仍有合数模数、频率权范数和支持变换费用，不能由核名称直接推出原矩门。

## 5. 2026 迹函数推广：不能只看主定理，也不能忽略 rank-one 章节

É. Fouvry, E. Kowalski, Ph. Michel, W. Sawin, *Bilinear forms with trace functions*，arXiv:2511.09459v4，2026-10-16（PDF 日期 10-19）。

- 当前记录：<https://arxiv.org/abs/2511.09459>。
- 正文：<https://arxiv.org/pdf/2511.09459v4>。
- 实际读：Theorems 1.1、1.3、1.5，Definition 1.2，§1.4 及完整 §11.12。HTML 抽取不完整，改读 PDF；没有根据空白 HTML 声称全文已读。
- 主定理要求素模数、几何单值群不可约且非可解。原 \(z\mapsto e_p(\nu/z)\) 是秩一加性字符层，不能直接套这一主定理。
- §11.12 确实另外讨论了秩一倒数核，因而“秩一不满足主定理”不意味着整个方法不适用。该节仍要求计算极点取消的例外参数集；原合数模数和全部变换费用也需另付。

### 5.1 重复极点的准确有限代数条件

在特征 p 的域中，固定 \(c\ge1\)、\(c<p\)，考虑
\[
R(X)=\sum_{j=1}^{2m}\frac{\epsilon_j}{s_j(X+r_j)^c},
\qquad s_j\ne0,\quad\epsilon_j\in\{1,-1\}.
\]
对每个不同极点参数 r，定义
\[
B_r=\sum_{j:r_j=r}\epsilon_j s_j^{-1}.
\]
由于各不同极点的主部不能相互取消，且 \(R(\infty)=0\)，准确有
\[
\boxed{R(X)\text{ 为常数}\quad\Longleftrightarrow\quad B_r=0\text{ 对所有 }r.}
\tag{29.S1}
\]
证明是逐极点取 Laurent 主部；若全部主部为零，R 没有有限极点且在无穷远为零，故恒等于零。若所有极点只在正、负侧各出现一次，此条件退化为成对匹配；有重复极点时，必须保留系数和。

例如在 \(\mathbb F_{101}\) 中，把四个 r 都取 0、c=1，正侧 s 取 5、7，负侧取 23、31。准确有
\[
5^{-1}+7^{-1}=81+29\equiv9
\equiv22+88=23^{-1}+31^{-1}\pmod {101}.
\tag{29.S2}
\]
因此 R 恒为零，但两组 s 并不是同一多重集合。四个 s 都是素数；它仍只是有限域参数诊断，不是原窗口实例。

这检查了从 §11.12 的说明性配对语言推广到任意重复极点配置的一个风险；**没有由这个例子断言其主定理有误**，因为上述秩一例子不在主定理非可解假设内。若把该节嫁接到原门，必须先处理 (29.S1) 的所有重复极点系数关系，而不能假设例外集合只有逐对相同。R29 的有理数零相位计数已用素数分母控制了一类非形式抵消，尚未控制模数中的这些额外关系。

**准入结果。** 方法入口保留；没有导入可支付 (29.C17) 的黑箱估计。对原复合模数、变化的 \(\nu_q\)、真素数支持、十阶中心矩及外层价格仍缺完整证明。

**修正检索。** 当前版本、旧版本日期及题名加 correction/erratum 已核查。未取得单独正式勘误；不把检索结果当作本文推导或整篇论文的正确性证书。

## 6. Ratios 正矩和输运

- Henriot 原函数类定义：<https://arxiv.org/pdf/1102.1643>。必须与正式勘误一起使用。
- 正式勘误：<https://doi.org/10.1017/S0305004114000280>；全文 <https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nairtenenbaum_uniform_with_respect_to_the_discriminanterratum.pdf>。本轮重新读三个修正类别及 New Theorem 5 的全部参数限制。只使用非负函数上界；不使用错误旧下界，也不把固定正 s 矩延拓到 s=-1。
- 本轮区间倾斜 \(f_\delta(n)s^{\omega_J(n)}\) 的函数类常数可对 N、δ、J 一致；对固定 s>0，\(\max(1,s)^{\omega(n)}\ll_{s,\varepsilon}n^\varepsilon\)。这是边测度反向比较的实际新增输入。
- 一维最优耦合的有限证明、弱重心输运与条件凸序核查见 `route2/ratios_round29.md`；来源及历史 Vallender 补遗边界见 `route2/ratios_round29_sources.json`。没有将未读补遗的内容猜成已证定理。

## 7. 谱线和四元数

谱线的经典大筛、硬掩码非正性及原 source snapshot 准入由 `route1/spectral_round29.md` 和其来源表完整登记；中心化行切分不改变原投影，但留下准确高行主项。四元数的有限图对偶在 `route3/quaternion_round29.md` 自证，不能由线性规划存在性生成未知原联合权下界。

本轮原稿内推导均有指定输入；外部未核完主张均没有变成账本中的无条件完成节点。
