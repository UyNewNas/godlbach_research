# 上传 statements_only：ERH、有效逼近、递推与配对十文件直接审计

审读日期：2026-12-08。审读对象是本次上传归档解出的实际文件；没有用新闻、转述或网页版本替代这些源文件。

归档的上游实测身份：69913 字节，SHA256 为
8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796。
本报告只覆盖下列十个文件，不代表整份归档已经完成数学审定。

## 1. 直接结论与审计范围

**十个文件各有且只有一个顶层 theorem，全部写成 theorem statement : Statement := sorry。十文件共 10 个 sorry；没有独立证明的 lemma 或其他 theorem 可作为本轮新增的无条件定理输入。**

已直接阅读全文、逐个追踪 Statement 到文件内依赖定义，并按源码复核实际量词、侧条件、显式常数和证明体。文件中存在明确的算术函数、递推函数和命题定义；“定义已写出”与“定义所描述的数学命题已证明”是两件事。尤其是 computable_skolemExplicit、ridoutWith_explicit、exists_hyperplane_of_singleBound 等名字，实际声明类型仍是 def ... : Prop，不是相应性质的证明。

没有运行 Lean 编译、elaboration 或 #print axioms；没有核定所需 Mathlib 版本。也没有审定这里所有高度、局部因子、ζ 函数及递推定义与通常文献表述的数学等价性。下面的数学释义是对源码量词的忠实展开，不能替代这些尚未进行的审定。noncomputable section 本身不等于证明缺口；本次看见的直接证明缺口是每份 statement 的 sorry。

九文件只 import Mathlib；ArtinHolomorphy 使用若干 Mathlib public import。十文件之间没有通过本地 import 导入已证明的 ABC、ERH 或其他上传定理。顶层命题也没有显式以 ABC/GRH 为假设。因此准确表述是“作者声明了这些不带 ABC/GRH 前提的命题”，不能从无此前提推断“已提交无条件证明”。

| 文件 | 主要 Statement | 直接证明体的位置 | 本文件独立已证明引理 |
|---|---|---:|---|
| ExtendedRiemannHypothesis.lean | 每个数域的整函数延拓与零点位置 | 14 | 无 |
| ArtinHolomorphy.lean | 非平凡不可约 Artin 表示的整函数 Euler 乘积延拓 | 60 | 无 |
| DedekindConjecture.lean | Quotient 与 Compositum 两个整除／全纯性命题 | 24 | 无 |
| EffectiveRoth.lean | 指定显式分母阈值后的 Roth 型下界 | 27 | 无 |
| EffectiveRidout.lean | 有限素数集合加权的 Ridout 型下界 | 53 | 无 |
| EffectiveSubspace.lean | 大高度小值点所属低高度超平面 | 75 | 无 |
| SkolemProblem.lean | 七个零点、周期、可计算性及简单递推正性命题的合取 | 181 | 无 |
| SkolemPositivity.lean | 十个类分解、符号及分支正性命题的合取 | 213 | 无 |
| FueterPolyaConjecture.lean | 整数配对与有理数配对／单射命题的合取 | 282 | 无 |
| FueterPolyaExplicit.lean | 六层迭代指数阈值后的有理二元多项式单射 | 19 | 无 |

表中位置均是本次实际源文件行号。以下路径都相对于 alpoge_upload_audit/source/statements_only/。

## 2. ExtendedRiemannHypothesis：究竟陈述了什么

### 2.1 完整核心原文

ExtendedRiemannHypothesis.lean 第 8—14 行：

~~~lean
def Statement : Prop :=
  ∀ (F : Type) [Field F] [NumberField F],
    ∃ Z : ℂ → ℂ, Differentiable ℂ Z ∧
      (∀ s : ℂ, 1 < s.re → Z s = (s - 1) * NumberField.dedekindZeta F s) ∧
      (∀ s : ℂ, 0 < s.re → Z s = 0 → s.re = 1 / 2)

theorem statement : Statement := sorry
~~~

它的量词依次是：

1. 对每个数域 \(F\)，存在函数 \(Z:\mathbb C\to\mathbb C\)；
2. \(Z\) 在全复平面上复可微；
3. 只在 \(\Re s>1\) 明确要求 \(Z(s)=(s-1)\zeta_F(s)\)；
4. 对所有满足 \(\Re s>0\) 的 \(s\)，若 \(Z(s)=0\)，则 \(\Re s=1/2\)。

这不是一句“RH 成立”的缩写：它同时打包了一个延拓存在性陈述和一个右半平面零点位置陈述。这里没有使用“非平凡零点”谓词，没有直接写出 Gamma 因子或完成 ζ 函数，也没有在整个复平面声明与 Mathlib 的 dedekindZeta 相等。是否与通常数域 ERH 完全等价，需要进一步核对 Dedekind ζ 的定义、延拓、极点消除和零点约定；本审计没有完成该等价性证明。

这个声明没有显式额外的 ABC、Artin 全纯性或 GRH 前提。但是存在的 \(Z\)、延拓和零点性质全由同一个 sorry 覆盖，文件内没有给出其中任何部分的证明。

### 2.2 它没有包含的分析输入

文件没有显式公式、素数定理误差、算术级数误差、导子或判别式一致性、Möbius 和、扭曲相关和、四列估计或原 \(F,Q,w\) 的任何定义。不能把这些用途当作 statement 的字面组成部分。

若在研究分支中暂授该 Statement，并另行完成通常数学解释，取 \(F=\mathbb Q\) 与通常 RH 有关；取所有分圆数域再结合经典分解和所需解析事实，才有机会导出 Dirichlet \(L\) 函数的相应零点结论。这些中间推导并未出现在这十份文件中，本报告不把它们登记为已完成。还必须区分“仅授 Riemann ζ 的 RH”与“授所有数域的这个 ERH 声明”；前者不能直接被当作所有模数、所有字符的 GRH。

## 3. ArtinHolomorphy 与 DedekindConjecture

### 3.1 Artin 的域、表示与 Euler 因子条件

ArtinHolomorphy.lean 第 27—40 行先定义惯性不变量、Frobenius 同余和 Euler 因子。IsEulerFactor 要求存在位于给定有限素位 \(v\) 上的素理想 \(Q\)、满足指定剩余域幂同余的自同构 \(\sigma\)，以及惯性不变量上的线性算子 \(A\)，使
\[
P(z)=\det(1-zA).
\]
Frobenius 同余是对所有 \(x\in\mathcal O_L\) 要求
\[
\sigma x-x^{\,|\mathcal O_K/v|}\in Q.
\]
报告忠实记录此定义，没有另行证明它与标准局部 Artin 因子的全部约定一致。

第 42—51 行的 ArtinConjecture 对所有数域 \(K,L\)、代数结构及 IsGalois \(K\,L\)，对所有有限维复向量空间 \(V\) 和表示 \(\rho\)，依次要求：

- \(V\) 非平凡；
- 每个 \(\rho\)-不变子空间为零空间或全空间；
- 存在 \(g\) 使 \(\rho(g)\ne1\)。

在这些条件下，先声明每个有限素位存在合法 Euler 因子，再对每一族合法因子 \(P_v\)，声明存在整函数 \(f\)，使 \(\Re s>1\) 时
\[
\prod_v P_v\!\left(N(v)^{-s}\right)^{-1}=f(s)
\]
以 HasProd 的意义成立。这里的不可约、非平凡与有限维条件都实际存在；不能扩写成任意表示、任意 motivic \(L\) 函数的无条件整性。它也没有声明临界线零点、函数方程或定量增长界。Statement 在第 57—58 行只是 ArtinConjecture 的别名，第 60 行仍是 sorry。

### 3.2 Dedekind 的两项合取

DedekindConjecture.lean 第 10—20 行有两个不同命题。

Quotient：对数域扩张 \(k\subset K\)（源码用 Algebra 表达，未加 IsGalois），存在整函数 \(g\)，在 \(\Re s>1\) 满足
\[
g(s)\zeta_k(s)=\zeta_K(s).
\]

Compositum：对 \(\overline{\mathbb Q}\) 中的中间域 \(K,M\)，并明确配有 \(K,M,K\vee M,K\wedge M\) 的 NumberField 实例，存在整函数 \(g\)，在 \(\Re s>1\) 满足
\[
g(s)\zeta_K(s)\zeta_M(s)
=\zeta_{K\vee M}(s)\zeta_{K\wedge M}(s).
\]

Statement 是两者合取，而不只是常见名称下的一条 ζ 商全纯性陈述。源码使用乘法等式，没有把商直接定义到零点处；没有给出零点估计、误差项或上述整函数的证明。第 24 行的 sorry 覆盖整个合取。

## 4. EffectiveRoth、EffectiveRidout、EffectiveSubspace

### 4.1 Roth：明确分母阈值，离散的 ε

EffectiveRoth.lean 第 12—20 行定义
\[
R(d,n)=2^{\,2^{64}(n+1)^6
(\lfloor\log_2(d(n+1))\rfloor+2)^5},
\]
其中对数位置严格以源码 Nat.log 为准。其命题对每个 \(n\in\mathbb N\)、每个次数 \(d\ge2\) 且在 \(\mathbb Q[X]\) 上不可约的整数多项式 \(f\)、每个实根 \(\alpha\)、整数 \(x,y\) 且 \(y>0\)，要求
\[
R(d,n)\left(1+\log\sum_i|f_i|\right)\le\log y
\quad\Longrightarrow\quad
y^{-2-1/(n+1)}<\left|\alpha-\frac xy\right|.
\]

没有要求 \(x,y\) 互素，也没有要求 \(x\ne0\)；没有要求 \(f\) 首一。ε 在源文中取 \(1/(n+1)\)，并不是直接量化任意实数 ε。可以研究如何从这些离散值推出别的 ε，但该推导不是文件现有证明。

名字 rpow_lt_abs_sub_of_rothExplicitThreshold 在第 15 行是命题定义，Statement 第 24—25 行只是它的别名；第 27 行才是唯一 theorem，证明体为 sorry。

### 4.2 Ridout：素数集合、原始分数和集合费用

EffectiveRidout.lean 第 30—36 行的 RidoutBound 要求：

- \(f\in\mathbb Z[X]\) 的次数恰为 \(d\)，在 \(\mathbb Q[X]\) 上不可约；
- \(\alpha\in\mathbb R\) 且 \(f(\alpha)=0\)；
- \(S\) 是自然数有限集，每个元素都是素数；
- \(x,y\in\mathbb Z\)，\(x\ne0,\ y>0,\ (x,y)=1\)。

给定这些条件，若
\[
C\left(1+\log\|f\|_1+\sum_{\ell\in S}\log\ell\right)\le\log y,
\]
则声明
\[
y^{-2-\varepsilon}
<
\left|\alpha-\frac xy\right|
\prod_{\ell\in S}|x|_\ell|y|_\ell .
\]
这里 \(\|f\|_1=\sum_i|f_i|\)，局部范数精确采用源码 padicNorm。

RidoutWith 对所有 \(d,t\in\mathbb N\) 且 \(d\ge2\)，将 ε 固定为 \(1/(t+1)\)，将 \(C\) 固定为第 44 行的 ridoutExplicit：

~~~lean
2 ^ ((d + t + 2) ^ (2 * d + 4) ^ (24 * (t + 1) ^ 2 + 2) + 2) ^ 16000
~~~

为避免未经编译的优先级／结合性释义改变常数，这里保留 Lean 原式，不擅自重写幂塔。有限素数集合确有显式阈值费用，不能当作对任意增长的 \(S\) 免费一致。ridoutWith_explicit 仍是 def ... : Prop；第 53 行唯一 theorem 为 sorry。

### 4.3 Subspace：每个点存在一个低高度超平面

EffectiveSubspace.lean 第 20—40 行给出高度与局部范数。需要特别记录：relativeLogHeight 实际定义为各地方范数的乘积；affineHeight 才是其对数除以 \([K:\mathbb Q]\)。formHeight 还先给线性形式的系数向量添一个坐标 1。不能仅由函数名推定它已与某一文献的“仿射高度”“射影高度”完全等同。

第 61—68 行的量词包括整数 \(r,R,n\)、数域 \(K\)、共 \(R\) 个 \(r\) 元线性形式 \(L\)、有限素位集合 \(T\)，以及每个地方从这同一有限表中选择 \(r\) 个形式的选择函数。侧条件是 \(r\ge2\)，每个无穷地方和每个 \(v\in T\) 所选形式均线性无关，且 \(x\ne0\)。

令 \(d=[K:\mathbb Q]\)，源码小值条件为
\[
\operatorname{leftHandSide}(L,T,f_I,f_F,x)
\le
\exp\!\left[-\left(r+\frac1{n+1}\right)d\,h(x)\right].
\]
其中左边是所选线性形式值除以向量局部最大范数后的乘积，含无穷地方重数。

大高度条件严格为
\[
B(r,R,d,n)\left(1+h(L)+\log|\operatorname{disc}K|
+\sum_{v\in T}\log N(v)\right)<h(x),
\]
而
\[
B(r,R,d,n)
=2^{(16(r+R+1))^{3r+70}(d+1)^7(n+1)^6
(\operatorname{Nat.log}_2((d+1)(n+1))+1)^7}.
\]

结论是存在 \(y\ne0\)，满足
\[
y\cdot x=0,\qquad
h(y)\le4^r(r+1)^2(1+h(L)).
\]
量词顺序是“给定符合条件的 \(x\)，存在 \(y\)”；\(y\) 可以依赖 \(x\)。文件没有直接提供一个先于所有 \(x\) 固定的超平面，也没有给出可运行的有限例外子空间清单。可否由低高度结论再推出某种有限／有效覆盖，需要另外的数学和算法步骤。所有这些结论仍由第 75 行一个 sorry 承担。

## 5. SkolemProblem：七项合取及两种递推约定

SkolemProblem.lean 第 172—179 行合取以下七个命题：

| 成分 | 源码实际内容和条件 |
|---|---|
| SkolemDecidable | 整数列表给定的递推是否存在零项，是 ComputablePred |
| SkolemZeroSet | 存在一个可计算函数，返回零点的有限例外列表及剩余类尾部列表 |
| skolemBound_explicit | 阶数 \(N\)、系数及初值绝对值均不超过 \(M\) 时，若有零点，则在 skolemExplicit \(N\,M\) 前已有零点 |
| computable_skolemExplicit | 明确写出的 skolemExplicit 是二元可计算函数 |
| positivityDecision | 对 IsSimpleList 的简单递推给出可计算非负性判定 |
| skolemZerosPeriodic_explicit | 零点在显式阈值之后按 skolemPeriod \(N\) 周期化 |
| positivity_explicit | 对简单递推给出最终非负阈值及有限检查推出全非负的界 |

### 5.1 一般零点问题的范围

第 20—37 行先定义状态递推 recStep。移位后的末项使用
\[
\sum_i c_i\,s_{\operatorname{rev}(i)}.
\]
recSeqList 的阶数由系数列表长度确定；初值列表经 getD 取值，短列表补零，长列表超出阶数部分不使用。这里没有要求两个列表长度相同。N 为零时，recSeq 被定义为恒零。

上述一般零点、零点界及最终周期命题没有增加“简单”“非退化”等前提，因而不能把它们误说成仅简单递推的 Skolem 问题。另一方面，后面的正性结论确实有简单性条件，两类范围不能混淆。

SkolemZeroSet 输出的 progression 是自然数对 \((a,b)\)，成员条件写为
\[
a\le k\quad\text{且}\quad k\bmod b=a\bmod b.
\]
文件没有显式要求 \(b>0\)。Lean 的自然数模零有其全定义语义，所以不能未经核对就把每一输出对解释成“正公差的无限等差数列”。该细节不在此被判为错误，只记录为标准零点集表述转换时须核对的约定。

skolemPeriod \(N=((2N!)^{N!+1})!\)。skolemExplicit 第 94—100 行是包含有限算术、阶乘和指数塔的完全指定自然数函数。命名空间 AbcStatement 在此仅提供 tower 的递归定义；它没有导入或假设 ABC 猜想。

### 5.2 正性结论的真实限制

第 47—55 行的 IsLinearRecurrence 采用另一种系数顺序：
\[
u_{m+k}=\sum_{i=0}^{k-1}a_i u_{m+i},\qquad
P_a(X)=X^k-\sum_i a_iX^i.
\]
IsSimpleRecurrence 要求该多项式可分、常数项非零，以及系数和初值的绝对值上界。第 142 行起的列表递推采用正向 dot product，IsSimpleList 还要求两个列表等长。它与前面含 Fin.rev 的 recSeq 不是逐字相同的约定；若跨部分复用参数，须提供系数翻转桥，文件没有给出该桥的证明。

signsExplicit 为从 \(k!+H+490\) 开始，将 \(x\mapsto2^x\) 迭代七次。positivity_explicit 只对 IsSimpleRecurrence 声明：

- 已知最终非负，则从该明确阈值起全部非负；
- 若检查到该阈值均非负，则所有项非负。

存在决策函数、可计算性、所有显式阈值的正确性都包含在第 181 行同一个 sorry 中；函数表达式的出现并没有同时提供这些性质的证明。

## 6. SkolemPositivity：十项合取的边界

### 6.1 共同底层定义

第 67—76 行的 IsRecurrence 要求固定有限阶整数线性递推、特征多项式常数项非零，以及系数／初值的绝对值界；这里没有统一要求特征多项式可分。IsRecList 要求初值与系数列表等长、常数项非零。

类分解是在固定
\[
L=\operatorname{skolemPeriod}(k)
\]
的每个剩余类上写
\[
u_{Lm+r}=\sum_{i=1}^{s}Q_i(m)\beta_i^m.
\]
IsClassForm 要求 \(\beta_i\) 两两不同且非零，\(Q_i\ne0\)，并对每个自然数 \(m\) 满足等式。\(s=0\) 的零类可出现在存在性陈述中；后续非空类性质显式要求 \(s>0\)。

dominantPart 只保留模长最大的 \(\beta_i\)，并把多项式变量 \(x\) 和幂变量 \(m\) 分开。dominantDegree 是这些项的最大多项式次数，dominantCount 是这些项的 \(\deg Q_i+1\) 之和。

ClassesSatisfy 的量词是每个剩余类、每一种满足 IsClassForm 的非空表示都满足性质 \(P\)，不是只要存在一种便利的表示满足 \(P\)。

### 6.2 十个组成命题

第 201—211 行 Statement 的十个组成部分如下。

| 成分 | 实际范围 |
|---|---|
| ClassFormExists | 对上述有界递推，每个剩余类存在指数多项式形式 |
| ClassFormCount | 每个此类表示的 \(\sum_i(\deg Q_i+1)\le k\) |
| SignThresholdEffective | 存在可计算 \(N(k,H)\)，所有非空类在 \(m\ge N\) 时，原项与 dominantPart 的乘积严格为正 |
| PositivityStableOrOscillating | 对每类稳定或振荡的递推，给出有效二分、非负性判定和最终非负性判定 |
| PositivityTame | 对每类 tame 的递推给出相同三项结论 |
| PositivitySimpleDominant | 对每类 dominantDegree 为零的递推给出两种正性判定 |
| PositivityOrderFive | 对满足 IsRecList 且阶数不超过 5 的列表递推给出两种判定 |
| simpleListDominant | IsSimpleList 推出 IsRecList，并且每类 dominantDegree 为零 |
| positivitySimple | 对 IsSimpleList 的全程非负性存在可计算判定函数 |
| ultimatePositivitySimple | 对 IsSimpleList 的最终非负性存在可计算判定函数 |

SignThresholdEffective 只存在量化某个可计算函数，没有像前一文件那样给出其具体算术公式。其声明强于“最终同号”这一非定量口号：源码要求
\[
u_{Lm+r}\,\operatorname{dominantPart}(\beta,Q;m,m)>0
\]
从统一的 \(N(k,H)\) 开始成立。

### 6.3 stable、oscillating、tame 不是可忽略的装饰

第 96—109 行定义：

- stable：存在实数 \(X\)，对所有实数 \(x\ge X\) 和所有自然数 \(m\)，dominantPart \((x,m)\ge0\)。两个变量独立量化。
- oscillating：存在自然数 \(m\)，最高次数系数形成的 dominantLead \((m)<0\)。
- tame：stable，或 oscillating，或 dominantCount \(\le5\)，或 dominantCount \(=7\)，或 dominantCount \(=6\) 且不是 IsCriticalClass \(7\)。

IsCriticalClass \(c\) 还明确要求单位模复数 \(l,z\)、实数 \(A,B,C\) 满足 \(A>0,\ 0<|B|<cA\)，并将整个 dominantPart 表达成
\[
R^m\left((Ax+C)\bigl(1-\Re(l^m/z)\bigr)
+B\,\Im(l^m/z)\right).
\]

因此 tame 并未直接覆盖任意高阶主导部分，也未直接覆盖所排除的六维临界情形。文件不能被概括成“任意整数线性递推的 Positivity Problem 已经全部解决”。第 213 行把十项声明全部交给同一个 sorry，连 simpleListDominant 这种桥也没有独立证明体。

## 7. Fueter–Pólya 两文件

### 7.1 大文件实际上有五类结论

FueterPolyaConjecture.lean 第 15—40 行给出五类谓词：

1. PairingUnique：对任意实系数二元多项式 \(f\) 和任意双射 \(e:\mathbb N^2\to\mathbb N\)，如果 \(f(x,y)=e(x,y)\) 对所有自然数对成立，则 \(f\) 是两个 Cantor 配对多项式之一：
   \[
   2f=(X+Y)^2+3X+Y
   \quad\text{或}\quad
   2f=(X+Y)^2+X+3Y.
   \]
   **源码没有次数不超过 2 的限制。** 不能把这条声明误报成只重述二次情形。
2. NotOntoNat：任何有理系数二元多项式在 \(\mathbb Z^2\) 上的值域不恰等于嵌入 \(\mathbb Q\) 的自然数集合。定义域是 \(\mathbb Z^2\)，不是 \(\mathbb N^2\)。
3. NoIntPairing：任何这样的多项式不能在 \(\mathbb Z^2\) 与嵌入 \(\mathbb Q\) 的整数集合之间给出双射。
4. NoRatPairing：不存在有理系数二元多项式给出 \(\mathbb Q^2\to\mathbb Q\) 的双射。
5. RatInjective \(N\)：对每个奇数 \(n>N\)，映射
   \[
   (x,y)\longmapsto x^n+3y^n
   \]
   在 \(\mathbb Q^2\) 上单射。

第 267—280 行将前三项组成 IntegerStatement，第四项与第五项组成 RationalStatement。后者写成
\[
\forall A\in\mathbb N,\quad A=c\Longrightarrow
\operatorname{RatInjective}(24+2A),
\]
再把 \(c\) 固定为文件内的 termsConst。这里 \(A=c\) 只是将阈值参数固定到该显式常数，不是一个额外猜想前提。

中间长段代码定义有限算术常数、迭代及递归函数。常数中出现 subspaceConstant 等名字，不意味着已经调用了一个获得证明的子空间定理。第 282 行唯一 theorem 仍为 sorry，也没有证明这些常数确实具备所声明的用途。

### 7.2 FueterPolyaExplicit 的阈值

FueterPolyaExplicit.lean 第 11—17 行声明 InjectiveFrom \(421\)。其字面含义是：每个奇数 \(n\)，若
\[
\bigl(x\mapsto2^x\bigr)^{[6]}(421)\le n,
\]
则上述 \((x,y)\mapsto x^n+3y^n\) 在 \(\mathbb Q^2\) 上单射。

这不是 \(n\ge421\)，也不是 \(2^{6\cdot421}\)；它是六次迭代。这个文件用非严格阈值，大文件用严格的 \(24+2\,\mathrm{termsConst}<n\)。没有提供两个常数界之间的比较或推导。第 19 行仍是 sorry。

## 8. 暂授 RH／ERH，对现有谱路线究竟改变什么

本节使用冻结的 research_round24/spectral_round24.md 中已经登记的源与范围，不修改旧稿、不用新声明回填旧证明。

### 8.1 三个必须分开的层次

| 层次 | 目前可登记的事实 |
|---|---|
| 实际上传的证明内容 | 十份声明都未提供证明，不能新增一个已证分析输入 |
| 假设性研究分支 | 可以明确写“暂假设此 ERH Statement，并假设所需标准解释已核定” |
| 该假设到原目标的推导 | 仍要逐步证明来源、统一估计、归一化和全部外层费用；文件未提供 |

这并不是断言 ERH 在逻辑上不可能帮助或不可能蕴含其他重要结论；准确结论是，本次文件没有给出它通向当前谱目标的证明链。

### 8.2 已足够的母估计与剩余接口

R23/R24 已核母式的规模是
\[
\|S_{\square}\|_{H^1(\ell^2)}^2
\ll_\varepsilon X^{15/8+\varepsilon}.
\]
在实际逐原子来源、原 \(F,Q,w\) 及允许乘子类别全部正确识别的条件下，R24 原权接口给出
\[
E_{\mathrm{weighted}}\ll_\varepsilon X^{127/80+\varepsilon},
\]
而原目标为 \(X^{8/5}/\log X\)，指数余量是
\[
\frac85-\frac{127}{80}=\frac1{80}.
\]
这一行是**同源条件下的接口**，不是冻结稿声称已经完成的真实总尾结论。ERH 的零点位置并不补出该条件里的定义等式。

| 当前具体缺口 | 暂授标准 RH／ERH 后仍须做什么 | 本次十文件是否供给 |
|---|---|---|
| 原逐原子来源及 \(W_\alpha\) | 恢复实际振幅、Poisson 归一化、支持、导数、删项及标签逐式等号 | 没有 |
| 原 \(F,Q,w\) 与外中心相位顺序 | 证明相位、投影、权与普通导数按实际定义出现的顺序，保留原 \(F\) | 没有 |
| 真实四列频率硬选择 | 对同时依赖双方频率的乘子证明新的统一母估计或低费用表示 | 没有 |
| 频率 gcd 与全内容联合 | 支付行变换、长度变化以及原 \(F\) 的一致费用 | 没有 |
| 可能有用的线性素数／Möbius 输入 | 从精确零点命题导出所需带参数估计，并给出模数、相位、系数和全部外层和的一致性 | 没有 |
| 主包及最终逐中心高矩 | 证明对应实际序列的高阶相关或合成界 | 没有 |

### 8.3 外相位是代数／来源问题，不会由零点假设消失

令 \(U_\tau=e^{i\tau\Omega}\)，并引入协变导数
\[
\nabla_\tau=\partial_\tau-i\Omega.
\]
对固定投影 \(Q\) 和慢向量 \(x(\tau)\)，恒等式是
\[
\nabla_\tau(QU_\tau x)
=QU_\tau x'+i[Q,\Omega]U_\tau x.
\]
除非证明实际次序允许先投影再调制，或证明交换子费用可付，否则不能略去第二项。对 \(Q=I-uu^*\)，该交换子由 \(u\) 上的频率波动控制，尺度可能达到 \(X\)；RH 不改变这一有限维线性代数恒等式。

如果实际量恰是 \(U_\tau Qx\)，R24 已有保持慢包络普通 \(H^1\) 的合成接口；如果实际量是 \(QU_\tau x\)，就必须承受上式或另证相应重排。只需零阶最大值时有另一种去相位／收缩处理，但冻结稿已经给出零阶最大值不足以任意替代原 \(H^1\) 合成的反例。授予零点结论不能把最终目标偷偷换成较弱目标。

### 8.4 四列频率选择的结构门

R24 已核母式允许固定的联合物理系数，形如
\[
\gamma(d_1,n_1,d_2,n_2;z_1,z_2),
\]
并能处理物理 gcd／有限顺序比较的低费用因子化。此范围不自动包含
\[
\mathbf1_{\{|h_iD'_j-h'_jD_i|>pS\}}
\]
及四个此类限制的交。

只要保持准入物理数据不变、改变实际频率 \(h_i,h'_j\) 就能改变掩码值，任何只由这两侧物理数据的一原子函数组成的因子化都无法表示该掩码。这是变量依赖的严格阻断，不是大筛常数尚未优化。必须证明实际支持把它降成物理条件，或者建立扩大后频率乘子类的统一估计。

进一步，不能仅凭“RH 将给相消”就把母式扩大到任意有界的逐频率系数。例如原相位为 \(e(-\ell\bar m/n)\) 时，允许任意逐 \(\ell,m,n\) 依赖的系数便可取
\[
\Gamma_{\ell,m,n}=e(+\ell\bar m/n),
\]
逐项消掉原相位。这个例子说明必须限制并审查系数类；它不声称真实算术系数等于这个人工例子。ERH 没有提供对任意这类系数的许可。

### 8.5 有效逼近、递推和配对也需实质转换

即使暂授 EffectiveRoth 或 EffectiveSubspace，也要把实际四列退化／近邻条件转换为它们的数域、线性形式、高度和小值条件；然后支付形式个数、素位集合、例外超平面及所有外层标签。仅仅把一个频率近邻问题称为“丢番图逼近”不构成转换。上传文件未给这一转换。

Skolem 声明适用于已经给出固定有限阶整数线性递推的序列。当前哥德巴赫表示数、Möbius 相关或逐中心负部并未被证明是这种递推，所以不能引用“可判定”直接得到强哥德巴赫的有限检查上界。

有理数多项式配对／单射可以编码二元数据，但文件没有证明该编码保持素数／Möbius 权、原范数、模数结构或外层计数。它不能只靠可编码性替代谱估计。

## 9. 本轮允许与停止信号

允许的后续工作是取得真正的证明正文，然后按这里已锁定的精确量词审阅；或者在明示假设的分支中，独立推导一个有明确用途、范围与常数的分析推论。下列情形立即停止把该输入记为“已解决原目标”：

1. 唯一证明仍是 sorry，或只是把 Statement 重新命名；
2. 从 ζ 零点位置跳到需要的相关和，而没有写出中间定理及参数一致性；
3. 改换原 \(F,Q,w\)，把普通 \(H^1\) 换成未经证明足够的零阶量，或漏掉投影交换子；
4. 把只允许物理变量依赖的乘子定理用于实际频率四列掩码；
5. 忽略 Skolem 正性分支、超平面依赖于 \(x\) 的量词顺序，或大高度／素位集合的阈值费用；
6. 把可计算性的命题声明当作已经展示并证明正确的算法。

**本次可交付的增量是锁定原始声明与适用边界；没有得到一个新证明的 ERH、ABC 推论或强哥德巴赫谱桥。**

## 10. 十文件身份记录

下表是逐文件直接读取所得的字节数、行数和 SHA256，便于后续证明版本与本次 statements_only 精确区分。

| 文件 | 字节 | 行数 | SHA256 |
|---|---:|---:|---|
| ExtendedRiemannHypothesis.lean | 452 | 16 | babfb014ca22748a77c0146d93eb6f8bcc41b66f978052f0078a31bb8d8c477f |
| ArtinHolomorphy.lean | 2507 | 62 | 0f3662f92a496ac5a3160d0ab792dd4fe074c522c1ee615af0efd84c99349e84 |
| DedekindConjecture.lean | 848 | 26 | 80db17aecf9496427e1672ecf6c01e87902702bce0fa041bde4010b33d59dfd4 |
| EffectiveRoth.lean | 951 | 29 | c7f5da17aac794d893f722db38bf2534de79d57581eecdd2e53d6f3cf576f548 |
| EffectiveRidout.lean | 1483 | 55 | ce500f6345c95ab8eecc511ab8f7e1187b9ef841be0f943d21fb9b71f4e27a2d |
| EffectiveSubspace.lean | 2929 | 77 | 6d271723b79148490511871b0ed17a80e140cb0d3eb852500be2bca2546fc6a7 |
| SkolemProblem.lean | 5713 | 183 | 5f819c7d08826e7ef3391ecaaf0547d56b1f05c4b093e170213f497bba86a19b |
| SkolemPositivity.lean | 9236 | 215 | f161819761171e2896a388ac30e9165dc46c8e72fcbc70c5ffc856c143c32fe7 |
| FueterPolyaConjecture.lean | 10254 | 284 | 6263827cc42b657f75d30de92c543551b585b21736f2eed80823429467f42a92 |
| FueterPolyaExplicit.lean | 548 | 21 | 86a32ddbafe5c734f6c135d3c512ee8f8b90f5101b6bbc52ee867118e7df6849 |

静态词法复核：每文件 1 个 theorem、1 个 sorry、0 个 lemma、0 个显式 axiom 声明。此项没有递归检查 Mathlib 的依赖公理，也没有把词法复核当作 Lean 编译验证。
