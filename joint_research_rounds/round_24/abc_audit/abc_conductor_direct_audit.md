# Alpöge 上传原包：ABC、导子及相关十文件的直接审计

日期：2026-12-08，Asia/Shanghai。

**结论。** 本审计逐行读取了上传包的十个指定 Lean 文件，共 1070 行。每个文件只有一个显式 `theorem`，且全部恰为 `theorem statement : Statement := sorry`：合计十个 `sorry`，没有给出新的已证明数学引理。文件提供了相当具体的命题及常数，但没有提供它们的证明。本审计不把这些声明作为无条件输入。

暂时授予有理 ABC 声明后，对冻结 R24 完整 (F_{23}) 联合源做了实际代入。结果是：**直接对每个真实贡献点所构成的 (a+b=c) 应用该有理 ABC，不等式已经由原平方自由和反射 (pr) 整除条件自动满足，因此这条直接代入不增加对联合源的约束。** 完整证明在 §8。这不否定经由其他新桥梁获得间接推论的可能性。

## 1. 对象、读到哪里及证明占位

原文件目录：`/workspace/scratch/616cb235e960/alpoge_upload_audit/source/statements_only`。

根代理完成的上传归档核验记录：实际压缩包 69913 字节，SHA256 为 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`。本子审计另对下表十个解包文件逐个计算 SHA256，见文末。

| 文件 | 阅读范围 | 关键位置 | 全部显式 sorry |
|---|---:|---|---:|
| `AbcInequalityRationals.lean` | 完整 51 行 | radical 第 15 行；不等式第 17 行；常数族第 40 行；Statement 第 46 行 | 第 49 行，1 个 |
| `AbcInequalityFields.lean` | 完整 89 行 | 高度第 17 行；根基第 19 行；三个界第 45、57、68、76 行；Statement 第 82 行 | 第 87 行，1 个 |
| `AbcInequalityRelative.lean` | 完整 72 行 | 高度/根基第 14、16 行；相对界第 25、35 行；斜率族第 43、54、56 行；Statement 第 67 行 | 第 70 行，1 个 |
| `SzpiroConjecture.lean` | 完整 195 行 | 局部模型第 39 行；两个指数第 48、52 行；对数不变量第 57、61 行；有理导子第 151、155、157 行；Statement 第 188 行 | 第 193 行，1 个 |
| `SzpiroConjectureSharp.lean` | 完整 255 行 | 高度第 23、92、94、101 行；局部导子第 56、60、192、196 行；Tamagawa 第 221、226、229 行；Statement 第 249 行 | 第 253 行，1 个 |
| `EffectiveShafarevich.lean` | 完整 104 行 | 平面模型第 25 行；conductorSize 第 29 行；曲线第 52 行；SmallModel 第 93 行；Statement 第 99 行 | 第 102 行，1 个 |
| `ClassGroupsAndFields.lean` | 完整 142 行 | 数域计数第 30、34、37 行；五类界第 53、56、59、62、66 行；独立参数版第 104 行起；Statement 第 137 行 | 第 140 行，1 个 |
| `ErdosSzemeredi.lean` | 完整 65 行 | 多重和积第 17、20 行；三个集第 43 行；多重版第 48 行；Statement 第 60 行 | 第 63 行，1 个 |
| `PolynomialValues.lean` | 完整 58 行 | 值集界第 19、22 行；扇区第 29、38、41 行；Statement 第 53 行 | 第 56 行，1 个 |
| `FourTermEquation.lean` | 完整 39 行 | count 第 14 行；HeightLe 第 22 行；OffLines 第 26 行；Statement 第 34 行 | 第 37 行，1 个 |

逐文件检索 `sorry/admit/axiom/theorem/lemma/unsafe`，结果恰为上表十行。不存在另一个隐藏在这十个文件中的 `lemma` 证明。所有文件均只写 `import Mathlib`，未导入本包中另一个文件来建立声明之间的证明链。

文件中的 `def`、结构、构造器以及由已有 Mathlib 项给出的实例并不是这些重大声明的证明；例如 `EffectiveShafarevich` 第 65、69 行和 `ClassGroupsAndFields` 第 32 行的实例仅提供类型结构。

本审计没有运行 Lean、没有宣称文件成功 elaboration、没有使用二手材料替代原源。归档未固定 Mathlib 版本，因此对依赖 Mathlib 的高度、valuation、`sInf`、`∑ᶠ`、`∏ᶠ` 等符号，以下保留源码公式；不以今天的外部文档替代此归档的实际依赖。

## 2. 三个 ABC 文件的精确声明

统一记

\[
T_0(z)=z,\qquad T_{h+1}(z)=2^{T_h(z)},
\quad d_F=[F:\mathbf Q],\quad D_F=|\operatorname{discr}F|,
\quad \lambda_F=\frac{\log D_F}{d_F}.
\]

### 2.1 有理 ABC

`naturalRadical m` 是 `m.primeFactors` 中各不同素数的乘积，忽略指数。正整数三元组使用的声明为

\[
\forall n\in\mathbf N\ \forall a,b,c\in\mathbf N,\quad
a>0,\ b>0,\ \gcd(a,b)=1,\ a+b=c
\Longrightarrow
c\le K_n\operatorname{rad}(abc)^{1+\varepsilon_n},
\]

其中

\[
\varepsilon_n=\frac1{n+1},\qquad K_n=T_3(12n+90).
\]

这就是 `AbcInequalityRationals.Statement` 的全部内容；证明项为第 49 行的 `sorry`。没有给出所谓“由前述 GRH 推得 ABC”的中间引理，也没有任何字符和估计。

### 2.2 数域高度和对数根基的实际定义

`Fields` 和 `Relative` 都分别在自己的命名空间定义

\[
h_F(x):=\frac{\texttt{Height.logHeight₁}\,x}{d_F},
\]

\[
R_F(x):=\frac1{d_F}
\sum_{\substack{v\in\operatorname{HeightOneSpectrum}(\mathcal O_F)\\
v(x)\ne1\ \lor\ v(x-1)\ne1}}^{\!f}\log\operatorname{Norm}(v).
\]

源码的 valuation 为乘法值，所以筛选条件是“不等于 1”，不是写成某个加法 valuation 非零。这里的有限形式求和记号是源码 `∑ᶠ`；这十个文件没有另行证明支持有限。`x≠0,1` 被列为不等式假设，但“支持有限”的桥梁不在本包证明中。

`h_F` 被作者命名为 `absoluteLogHeight`。本审计能确认的是 **Mathlib 的 `logHeight₁` 除以 (d_F)**；未读取实际依赖版本的 Mathlib 定义，故不独立确认它与标准绝对 Weil 高度的归一化完全相同。

### 2.3 `AbcInequalityFields.Statement` 的三个合取分量

首先定义统一模板

\[
\operatorname{Sharp}(d,\varepsilon,C):\quad
\forall [F:\mathbf Q]=d\ \forall x\ne0,1,
\quad h_F(x)\le(1+\varepsilon)(R_F(x)+\lambda_F)+C.
\]

三个分量精确为：

1. 对所有 (d,n\in\mathbf N)，成立 \(\operatorname{Sharp}(d,1/(n+1),C^{(3)}_{d,n})\)，其中
   \[
   C^{(3)}_{d,n}=T_3\bigl(((d+3)!)^{80(d+1)}(n+2)^{d+1}\bigr).
   \]
2. 对所有 (d,n\in\mathbf N)，成立 \(\operatorname{Sharp}(d,1/(n+1),C^{(2)}_{d,n})\)，其中
   \[
   C^{(2)}_{d,n}=T_2\bigl(((d+3)!)^{160}(n+2)^2\bigr).
   \]
3. 对所有 (t,F,x\ne0,1)，令
   \[
   A_t=T_2(2^{16}(t+2)),\qquad E_t=2^{2^{13}(t+2)},
   \]
   则
   \[
   h_F(x)\le\left(1+\frac1{t+1}\right)R_F(x)
   +A_t\bigl(\lambda_F+(1+\log d_F)^{E_t}\bigr).
   \]

源码的 `FixedDegree` 名称仍是对全部 d 的量化，只是常数依赖于 d；不能把它读成一个对增长 d 没有费用的统一界。以上三个分量一起由第 87 行 `sorry` 占位。

### 2.4 `AbcInequalityRelative.Statement`

它合取相对次数界和两个全次数斜率界。

相对次数界：对所有 (r,n)，所有数域扩张 (F/k) 且 \([F:k]=r\)，所有 (x\ne0,1)，令

\[
H_{r,n}=((r+3)!)^{160}(n+2)^2,\quad
C_{r,n}=T_2(H_{r,n}),\quad E_{r,n}=2^{H_{r,n}},
\]

则

\[
h_F(x)\le\left(1+\frac1{n+1}\right)(R_F(x)+\lambda_F)
+C_{r,n}\bigl(\lambda_k+(1+\log d_k)^{E_{r,n}}\bigr).
\]

全次数斜率二界：对所有 (t,F,x\ne0,1)，

\[
h_F(x)\le\left(2+\frac1{t+1}\right)(R_F(x)+\lambda_F)
+2^{(4096(t+1))^{864}}(1+\log d_F)^{2^{60}}.
\]

这里按源码幂的右结合写出常数；`2 ^ (4096 * (t + 1)) ^ 864` 不是简单的 \(2^{864\cdot4096(t+1)}\)。

全次数斜率一界：使用上面的 (A_t,E_t)，

\[
h_F(x)\le\left(1+\frac1{t+1}\right)R_F(x)
+E_t\lambda_F+A_t(1+\log d_F)^{E_t}.
\]

这三个声明的合取也仅由第 70 行 `sorry` 占位。

## 3. 两个 Szpiro 文件：三种需要分开的对象

### 3.1 数域上的局部最小判别式和 0/1/2 指数

两个文件都使用以下自定义流程：

- `DivAt v x n` 为 \(v(x)\le\texttt{WithZero.exp}(-n)\)。
- `IntegralAt v W` 要求五个 Weierstrass 系数在 n=0 时满足 `DivAt`。
- `IsModelAt v W W'` 要求 (W') 是某个 `WeierstrassCurve.VariableChange F` 对 W 的作用且在 v 处整。
- `minDiscOrd v W` 是所有满足“存在这样的整模型 (W')，且其 \(\Delta\) 不满足 `DivAt ... (n+1)`”的自然数 n 的 `sInf`。
- `condExp v W` 仅取 0、1、2：若 `minDiscOrd=0` 则 0；否则，若存在达到所设最小判别式条件且 \(c_4\) 不被 v 除的整模型则 1；其余为 2。

进而源码定义

\[
\mathcal D_F(W)=\frac1{d_F}\sum_v^{f}\texttt{minDiscOrd}(v,W)\log\operatorname{Norm}(v),
\]

\[
\mathcal T_F(W)=\frac1{d_F}\sum_v^{f}\texttt{condExp}(v,W)\log\operatorname{Norm}(v).
\]

名称分别是 `logMinDisc` 和 `logTameCond`。后者的局部指数被定义为 0/1/2，不能据名称把它认作含全部野分歧项的任意标准导子。包内没有证明这些局部集合非空、最小值性质、有限支持，或它们与标准几何/Galois 定义相等。

### 3.2 有理椭圆曲线的另一个 `conductor`

此对象不是刚才的 \(\mathcal T_F\)。源码在 \(\mathbf Q_p\) 上列出 Kodaira 符号、分支对应的系数整除条件 `IsTateForm` 和分量数 `componentCount`，然后定义

\[
\operatorname{oggValues}(E)
=\{f\in\mathbf N:\exists W,\kappa,\ W\text{ 是 E 的所列 Tate 形式},
\ f+\operatorname{componentCount}(\kappa)=v_p(\Delta_W)+1\},
\]

\[
f_p(E)=\operatorname{sInf}(\operatorname{oggValues}(E)),\qquad
\mathfrak n(E)=\prod_p^{f}p^{f_p(E)}.
\]

这正是文件中名为 `conductorExponent` 和 `conductor` 的对象。它意在通过 Tate/Ogg 型公式编码椭圆曲线导子；但本包未证明 Tate 算法的存在/正确性、上述取值集合非空、最小值与通常导子一致、或乘积的有限支持。尤其不能将其替换为导子路线中的原始 Dirichlet 字符的最小导出模数。

### 3.3 `SzpiroConjecture.Statement`

其三个合取项为：

1. 对所有 d,m、次数 d 的数域 F 和非奇异 Weierstrass 曲线 W，
   \[
   \mathcal D_F(W)\le\left(6+\frac1{m+1}\right)(\mathcal T_F(W)+\lambda_F)
   +7T_{100(d+1)}(d+36m+40)+72.
   \]
2. 上述二参数自然数常数函数满足源码的 `Computable₂`。
3. 对 (n\ge0)、\(\Delta_W\ne0\) 的全局最小整数 Weierstrass 模型，令
   \[
   \varepsilon=1/(n+6),\quad K=T_3(12n+150),\quad
   B=6\{K(36\mathfrak n(W_{\mathbf Q}))^{1+\varepsilon}\}^{1/[2(1-5\varepsilon)]},
   \]
   则
   \[
   \max\{|c_4|^3,c_6^2,1728|\Delta|\}\le B^{12}.
   \]

“全局最小”在此按源码定义为：对每个经有理变量代换得到的整数模型，其判别式绝对值不小于原模型。整个三项合取的唯一证明项仍为第 193 行 `sorry`。

### 3.4 `SzpiroConjectureSharp.Statement`

数域部分使用

\[
C_{d,m}=7T_2\bigl(((d+3)!)^{160}(36m+42)^2\bigr)+72.
\]

它宣称三个量分别至多
\((6+1/(m+1))(\mathcal T_F(W)+\lambda_F)+C_{d,m}\)：

\[
\mathcal D_F(W),\qquad h_F(j(W)),\qquad
\mathcal D_F(W)+\frac1{d_F}\sum_{\sigma:F\hookrightarrow\mathbf C}
\log\max(1,|\sigma(j(W))|),
\]

其中 \(j(W)=c_4^3/\Delta\)，第三量的源码名称为 `naiveCurveHeight`。

有理部分在 §3.3 相同假设、相同 B 下，宣称上面的 (B^{12}) 界，并增加

\[
\texttt{faltingsHeightInt}(W)\le\log B,
\qquad
\forall k\ge1:\quad \texttt{tamagawaProduct}(W)\le(2k)^{2^k}B^{12/k}.
\]

这里 `faltingsHeightInt` 实际定义为

\[
-\tfrac12\log\left(2\int_{\mathbf C}
|4x^3+b_2x^2+2b_4x+b_6|^{-1}\,dx\right).
\]

`tamagawaProduct` 实际定义为各 p 处 `AddSubgroup.closure (nonsingularPoints W)` 的指数之 `∏ᶠ`；这里 `AddSubgroup.closure` 是生成子群的操作。`nonsingularPoints` 又由两个偏导范数条件和 x 的整性条件编码。包内没有证明这些自定义量等于某个预先固定归一化的标准 Faltings 高度或 Tamagawa 因子。

全部 sharp 声明一起由第 253 行 `sorry` 占位。

## 4. `EffectiveShafarevich.Statement`

曲线结构要求光滑相对维数 1、proper、geometrically integral。源码将函数域局部环中的 Kähler 微分生成空间对所有点取交，再将其 F 维数定义为 `genus`。`IsGoodOutside S` 指每个不在 S 的素理想处存在源码所列光滑 proper 模型和 pullback 方块。

关键量的确切定义为

\[
\kappa(F,S)=1+\frac1{d_F}\sum_{v\in S}\log\operatorname{Norm}(v)+\log D_F.
\]

**最后的判别式项没有除以 (d_F)。** 该量被命名为 `conductorSize`，是一个依赖坏素集合 S 与底域的尺度，不是 Dirichlet 字符导子，也不是 §3 定义的椭圆曲线导子。

Statement 宣称：对每个数域 F、这样的曲线 C 和有限集合 S，如果 (g=\operatorname{genus}(C)\ge2) 且 C 在 S 外有好约化，那么其函数域存在两个生成元以及一个二元不可约多项式关系 G，使

\[
\deg G\le8g-8,\qquad
\sum_{m\in\operatorname{support}G}h_F(G_m)
\le\operatorname{ack}(28,g+d_F+5)\,\kappa(F,S).
\]

这是“存在一个系数高度受控的平面模型”的声明，未直接声明原模型的高度有界，更未给原素数变量或中心的计数界。其唯一证明项为第 102 行 `sorry`。

## 5. `ClassGroupsAndFields.Statement`

### 5.1 被计数的对象

`Subfields` 是固定 \(\overline{\mathbf Q}\) 中的有限维中间域，源码按这些**实际嵌入子域**计数，没有先对同构取商。`AtMost S x` 同时要求 S 有限和 `S.ncard ≤ x`。

对 \(\sigma\in\operatorname{Aut}_{\mathbf Q}(\overline{\mathbf Q})\)，`index K σ` 是 σ 在 K 的嵌入集合上置换的各个循环长度减 1 的总和。

### 5.2 五类声明及常数

六层指数版取 (C_g=T_6((g+2)^{27}))，对 (d\le g) 宣称：

- 分歧素数均整除正整数 m 的 d 次域数目 \(\le C_gm^{1/(g+1)}\)。
- 判别式绝对值恰为正整数 D 的 d 次域数目 \(\le C_gD^{1/(g+1)}\)。
- 判别式绝对值 \(\le X\)、(X\ge1) 的 d 次域数目 \(\le C_gX^{1+1/(g+1)}\)。
- 若额外要求所有 σ 的 index 均为 0 或至少 a，(a>0)，则该计数 \(\le C_gX^{1/a+1/(g+1)}\)。
- 对 (1\le l\le g)、次数 \(\le g\) 的任意数域 K，类群 l-torsion 数目 \(\le C_gD_K^{1/(g+1)}\)。

五层指数版将 d 和精度参数 g 分开，使用

\[
C_5(d,g)=T_5\bigl(2^{7(d+4)^4}(g+1)^6\bigr).
\]

前四类上界使用 (C_5(d,g))，不再要求 (d\le g)；类群 l-torsion 使用 (C_5((d+1)l,g))，并仍要求 (l>0)。Statement 为两个版本的合取，第 140 行为 `sorry`。

这些是数域/类群的计数上界。包内没有把它们连接到原字符和、原 (p,r) 标签、真实卷积权或联合反射粗性。即便暂授这些声明，也不能省去增长次数/阶数下的常数依赖或任何计数到振荡的桥梁。

## 6. 三个其他相关文件的精确内容

### 6.1 `ErdosSzemeredi.Statement`

三集合版本：若数域次数 \(\le d\)，A、B、C 为非空有限集，(0\notin A,C)，各集合大小 \(\le M\)，且

\[
M\ge T_9(10^9(n+1)^2+d),
\]

则

\[
|A||B|M^{-1/(n+1)}<|A+B|
\quad\text{或}\quad
|A||C|M^{-1/(n+1)}<|AC|.
\]

多重版本：对 (h\ge2) 和非空 A，

\[
|A|^{h-1/(n+1)}
\le T_9(10^9h^4(n+1)^2+d+1)
\max\{|hA|,|A^{(h)}|\}.
\]

源码的 h 重和积允许重复元素，恰是 `Fin h → A` 的所有值。整个合取由第 63 行 `sorry` 占位。声明涉及和集/积集大小，不涉及某个指定 N 的表示数。

### 6.2 `PolynomialValues.Statement`

第一个分量：对有理系数二元多项式 f，如果 (f(\mathbf Z^2)) 在有理数中有下界，则存在一个实常数 C，使对所有 (Y\ge2)，任何有限值集

\[
T\subset f(\mathbf Z^2)\cap[-Y,Y]
\]

都满足 \(|T|\le CY/\sqrt{\log Y}\)。这里没有给 C 的显式公式。

其余两个分量：若实系数二元多项式将源码指定的整数扇区双射到 \(\mathbf N\)，则总次数为 2；对于第一象限斜率 \(\alpha>0\) 的扇区 \(0\le y\le\alpha x\)，还断言 \(\alpha\) 非无理。

这不是一般的“多项式取素数值”或“平方自由值渐近”命题。全部由第 56 行 `sorry` 占位。

### 6.3 `FourTermEquation.Statement`

对任意数域 F、整数 \(k\ge7\) 且 \(k\ne8\)，系数与变量 \(c,x:\operatorname{Fin}4\to F\)，假设

\[
c_i\ne0,\qquad \sum_{i=1}^4c_ix_i^k=0,
\qquad c_ix_i^k+c_jx_j^k\ne0\quad(i\ne j).
\]

声明为

\[
k\,\texttt{Height.logHeight}(x)
\le \texttt{Height.logHeight}(c^{-1})
+\operatorname{ack}(13,28)
\sum_{\substack{v:\exists i,\ v(c_i)\ne1}}^{f}\log\operatorname{Norm}(v)
+\operatorname{ack}(13,d_F+29)(1+\log D_F).
\]

这里没有对向量 `logHeight` 或计数和除以 (d_F)，(c^{-1}) 是逐坐标求逆。不得略掉 (k\ne8) 或“没有两项相消”的假设。它是高次四项方程的高度界，不是二素数线性和的存在性命题；第 37 行仍为 `sorry`。

## 7. “导子”不能跨对象直接替换

| 对象 | 此包中实际形式 | 原导子路线所需桥梁 |
|---|---|---|
| ABC 根基 | 素因子集合乘积，或满足 valuation 条件的素理想对数和 | 不能直接产生带符号的字符和估计或联合计数渐近 |
| `logTameCond` | 自定义局部 0/1/2 指数的归一化加权和 | 未证明与原始 Dirichlet 字符最小导出模数有任何等式 |
| 椭圆曲线 `conductor` | Tate-form/Ogg 数值集合的 sInf 后作 finprod | 首先要验证自定义量与标准曲线导子相同，再另建与原分析对象的桥 |
| Shafarevich `conductorSize` | \(1+d_F^{-1}\sum_{S}\log Nv+\log D_F\) | 控制某个曲线模型的系数高度，不是模数平均或中心一致性 |
| 原路线字符导子 | 原始 Dirichlet 字符诱导原字符时的最小模数 | 要保留模数范围、最大截点、原权、真素数及反射粗性，再给足够小的误差 |

仅有共同词语“导子”“根基”“高度”不构成迁移定理。十文件中没有一条已证明的公式填补表中这些桥梁。

## 8. 实际迁移测试：对完整 F23 联合源直接使用有理 ABC

本节只读冻结的 `research_round24/conductor_round24.md` §1、式 (24.4)、(24.7) 及开头 (J_{23}) 定义；没有修改该文件。

### 8.1 原条件完整保留

取一个真实贡献点 ((p,r,t))。原定义给出

\[
x=2N/3,\quad t\in(x/2,x]=(N/3,2N/3],
\]

t 为两枚或三枚互异真素数的乘积，因此 t 平方自由；p、r 是原两个互不相交窗口内的真素数，\((pr,N)=1\)，且

\[
p\mid N-t,\qquad r\mid N-t,\qquad P^-(N-t)>w.
\]

不删去任何原几何掩码、真实素数条件或反射粗性。

### 8.2 归一化成有理 ABC 的合法输入

令

\[
u=N-t>0,\quad g=\gcd(t,N)=\gcd(t,u),\quad
a=t/g,\quad b=u/g,\quad c=N/g.
\]

则 a、b 为正整数，\(\gcd(a,b)=1\)，\(a+b=c\)。因为 \((pr,N)=1\)，所以 \((pr,g)=1\)；又 \(pr\mid u\)，得到 \(pr\mid b\)。a 是平方自由整数 t 的约数，因此也平方自由。

由 \((a,b)=1\)，a 与 pr 互素，故

\[
\operatorname{rad}(abc)\ge a\,pr.
\]

而

\[
\frac ac=\frac tN>\frac13,
\]

并且 p、r 互异，所以 \(pr\ge6\)。因此

\[
\boxed{\operatorname{rad}(abc)\ge a\,pr>\frac{pr}{3}c\ge2c>c.}
\]

这条初等结论适用于每一个原 (J_{23}) 贡献点，包括 \(g>1\) 的情形；无需偷偷增加 \((t,N)=1\)。

### 8.3 暂授 ABC 后实际增加了什么

上传 ABC 常数满足 (K_n\ge1\)、\(\varepsilon_n>0\)。以上原条件已经推出

\[
c<\operatorname{rad}(abc)
\le K_n\operatorname{rad}(abc)^{1+\varepsilon_n}.
\]

所以将这一个 (a+b=c) 直接送入上传 ABC，即使完全授予该声明，也对真实联合源不增加限制，更不给贡献点的存在性、数量或有符号相关性。

冻结 R24 的剩余对象仍为

\[
\mathcal C_N[F_{23};B_0]
=\frac{\mathfrak S(N)}{V_N(w)}\bigl(J_{23}-V_N(w)\mathcal B_{23}\bigr)+o(Q_N).
\]

本次直接代入没有改变其中的 (J_{23}) 逼近问题，也没有产生可扣减待证预算的新项。

**作用域限制：** 本结论仅排除“对原贡献点的 t+(N−t)=N 直接套用这条有理 ABC，就得到新的控制”这一具体迁移。没有证明 ABC 的所有间接后果均无用；任何不同迁移须另写实际映射和完整误差证明。

### 8.4 第二个具体测试：跨域和积声明

令 A、C 为原两个互不相交素数窗口内的非空有限素数集。唯一分解给出乘积映射 (A\times C\to AC) 单射，所以

\[
|AC|=|A||C|.
\]

取声明允许的大小参数 M，满足阈值且 \(M>1\)。则对每个 n，

\[
|A||C|M^{-1/(n+1)}<|AC|
\]

自动成立。因而三集合和积声明的积集分支已经满足，不能强迫其和集分支，更不能强迫某个指定 N 属于 A+B。这是对实际素数窗口的代入测试，不是对所有加法组合迁移的否定。

## 9. 可登记结果与停止信号

可以登记：

1. 已实际读完、定位并哈希上述十文件；它们是明确命题的陈述文件，不是十份证明。
2. 已辨认各自定义高度、根基、导子及常数，保留 Mathlib 依赖未固定的语义边界。
3. 已证明 §8 的直接 ABC 迁移在完整 (F_{23}) 联合贡献点上自动满足，且和积的直接窗口测试被积集分支吸收。

不能登记：ABC、Szpiro、有效 Shafarevich、数域计数或和积等重大命题已经被此包无条件证明；任何新的 Dirichlet 字符和界；任何原联合计数误差的节省；或强哥德巴赫证明。

**停止信号。** 不把 `sorry` 声明移入无条件前提；不以导子同名替换对象；不把高度/数域计数上界升级为带原权的素数相关性；不将 §8 的局部迁移失败扩大成关于 ABC 所有潜在间接用途的不可能定理。完成本次直接核查后冻结此审计，不启动下一轮研究。

## 附录：实际读取文件 SHA256

| 文件 | SHA256 |
|---|---|
| AbcInequalityRationals.lean | `3272d992967acfe7799c9d401e6b77ae1fe6ff5dc43827cfd61ddfb9d7e8f1af` |
| AbcInequalityFields.lean | `6a7762e74cba930f011831e75bb0176ffcc625e4c64b9029047aaa6ad92db4c9` |
| AbcInequalityRelative.lean | `1f5db0c4b60c98dcf3234e2df9cbca36893712fb734c7824cb16da05e023b185` |
| SzpiroConjecture.lean | `5b263260bd27c4c5df723b5ad31f7bdfaf741e150e8454b59d168a8b76e0c77d` |
| SzpiroConjectureSharp.lean | `b70a5b2689a0cc40611d3385f46158032b4e5c8c126905b7c6dcf4f3c2863bd9` |
| EffectiveShafarevich.lean | `6db94726324e3b09d3a19411c5a3735c53e7ee6b5bfbd566e4d5012b16be32dd` |
| ClassGroupsAndFields.lean | `f9639ab93cd0eabaa42d1cdc0296d9b809e9c266a888864785048431947370af` |
| ErdosSzemeredi.lean | `2d5088decf56c641885be63a178bd882cf7690d654696a39921437ce50d12384` |
| PolynomialValues.lean | `d354dfbd3fbecd32f074da5291bb9b642f463c50a55f3ad24ce0c7504d61107a` |
| FourTermEquation.lean | `d3f2dd28ba65e089b505f5f7b7d706464e4b41dcfa8828cb2b170cd33820ca2e` |
