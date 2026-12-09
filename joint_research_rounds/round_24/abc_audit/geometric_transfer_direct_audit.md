# 实际归档补充审查：一般型、高度与原算术对象之间的距离

日期：2026-12-08。依据用户刚上传的实际 `statements_only.tar.gz`。此为 R24 定稿后的追加直接审查，不以网站说明代替文件。

## 1. 主代理实际读取范围

对全部 41 文件检查了主声明、证明行与本地声明类别。对 ABC 三文件及 ERH 全文另行直接核读。以下 11 文件由主代理承担剩余几何接口检查；除了两份短文件全文外，长文件重点读最终 Statement、其直接命题定义及相关对象定义，不声称逐行认证全部间接数学构造。

| 文件 | 实际读取重点 | 当前可确认的对象／边界 |
|---|---|---|
| UniformBombieriLang | 全文 104 行 | 自定义一般型函数域／映射支配条件；异常超曲面、有限覆盖与点数上界 |
| SerreUniformityQuestion | 全文 113 行 | 非 CM 椭圆曲线的 Galois 大像／满像陈述，依域次数、判别式和大素数阈值 |
| VojtaConjecture | Variety、Divisor、LocalHeight；Data、Inequality、VojtaExplicitWith、VojtaBothDegrees、Statement | 光滑 proper 整簇、典范除子、正交叉边界、大除子、实际 Weil 函数、模量与异常集合条件 |
| ShafarevichVarieties | General、Hypersurfaces、Varieties、Statement；IsRigid／IsCanonicallyPolarised | 固定几何复杂度与坏素集合下的模型／同构或双有理类别上界 |
| BombieriLangHeights | GeneralWith、SpecialWith、HyperbolicWith、HyperbolicAlgorithm、最终合取 | 高度上界或异常／非一般型分支；算法只在指定双曲性条件下保证得到界 |
| BombieriLangConjecture | 对数一般型与 LangVojtaGenerated；HyperbolicFinite；最终合取 | 非稠密／有限性陈述保留一般型、有限生成基域与边界／双曲性条件 |
| BombieriLangHypersurface | GeneralOver、OneHypersurfaceOver、SizedDataExist、最终合取 | 受控复杂度一般型对象上的高度／一个真超曲面包含点集，不是正点数供应 |
| ZilberPinkConjecture | Pure／Mixed EffectiveBound、OptimalBound、Small、Index、最终合取 | 纯／混合 Shimura 数据下最优子簇的有限数和复杂度上界 |
| ZilberPinkHeights | ModelHeights、AnyModelBounds、Mixed Models.Heights、Model、HeightsAtMost、最终合取 | 构造射影模型及最优子簇的方程／高度界，附明确数据条件 |
| HeightConjecture | Semiabelian stableHeight、DegreeIsStable、SlopeSharp、最终合取 | 阿贝尔簇模型／稳定高度的自定义表达与上界、最优斜率示例 |
| BogomolovMiyaokaYau | BoundsWith、ComputableBounds、GlobalModel、最终合取 | 稳定高亏格曲线模型的 Arakelov 类不等式、若干模型恒等式与存在陈述 |

这 11 文件均只有一个名为 `statement` 的顶层 theorem，并直接使用 `sorry`。高阶定义内部的类型／实例义务与整个数学理论的语义等价性并未由此认证。归档的外部导入来自 Mathlib（Artin 文件使用 public import），没有 Lean／Mathlib 固定版本或其完整依赖源；本次没有编译。

## 2. 暂授几何声明后的具体迁移测试

### 2.1 原逐行对象是有理直线

四元数路线固定 d、e 后的实际行是

\[
dk+e\ell=N,
\qquad \ell=(N-dk)/e.
\]

它有一维有理参数 k，光滑射影完备化为射影直线。原要求的 P／S₂ 是这条线上整数点的算术性质，不是将这条线自动变成亏格至少 2 曲线的代数方程。因此有效 Mordell 的高亏格假设没有直接满足。

若删除三个边界点并尝试对数一般型／S-整数方法，必须把相关坐标的变量素因子放进 S 或截断计数项。原素数／半素数条件并不把这些素数限制在一个独立于 N 和点的固定有限 S 内。将这个费用删去，会把原算术问题改掉。

### 2.2 原行列式总空间有一个显式有理开图

原矩阵方程 `rs+uv=N` 在 r 非零的开集上由

\[
(r,u,v)\longmapsto
\left(r,\frac{N-uv}{r},u,v\right)
\]

有理参数化。矩形流中 `cxy+duv=N` 对固定非零 c、d 也有

\[
y=\frac{N-duv}{cx}.
\]

所以不能仅因它可以写成一个代数簇或范数纤维，就宣布它满足高亏格、阿贝尔簇或指定一般型的输入条件。即使通过其它构造得到新高亏格对象，仍要证明：原算术点保真映入、复杂度／坏素数可控、异常集不吞掉目标、结论方向能产生所需的逐中心正下界。

### 2.3 高度上界或异常超曲面不是当前交集下界

本轮导子目标是实际 `J23−V B23` 的小误差；四元数目标是带原角色的 `Σ(a−p)(b−q)` 的下界；Ratios 目标含原 κ 和 Möbius 符号。以上几何声明没有在文件中给出把这些量等同某个标准高度、最优子簇数或坏约化量的引理。

因此目前能确认的是**没有从实际声明到这些具体原量的桥梁**。这不是宣称所有几何方法都不可能，也不是证明 ABC／Vojta 对强哥猜没有任何间接后果。

## 3. 跨领域术语不能替代假设

Vojta 的显式形式仍有原局部高度模量与异常集合；`HyperbolicAlgorithm` 的输出界依赖已经满足的双曲性前提；Zilber–Pink 使用实际纯／混合 Shimura 数据及最优子簇定义；Galois 大像也只约束已给定椭圆曲线的扭点表示。把原素性问题重新命名为“异常交”“双曲性”或“Galois 扩张”，不会自动核准这些前提。

具体可重开的步骤应是构造一个有证明的保真转移，给出对象、参数依赖、异常项与定量常数，再检查是否真正比原未知相关估计更容易。本次归档没有提供这样的中间证明。

## 4. 判定

此次新增证据允许把“没有取得原归档”更新为“已直接取得并检查此确切声明归档”。它不允许把“声明中有 ABC／ERH／Vojta”更新为“这些定理已被本工程证明或获得可调用证明”。本轮无条件数学输入和强哥德巴赫未完成状态均不变。
