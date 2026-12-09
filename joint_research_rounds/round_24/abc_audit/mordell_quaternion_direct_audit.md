# 实际上传归档直接审查：Mordell、Faltings、Lang–Silverman、扭点与原四元数联合计数

日期：2026-12-08，Asia/Shanghai。审查者：四元数/P5/P7 分支。

**结论。** 指定十份文件已全部逐行读取，共 2,329 行。十个主定理都精确写成 `theorem statement : Statement := sorry`。归档给出了相当具体的对象、量词和常数声明，但没有这些主定理的证明体。本审查没有编译，也没有审计导入的 Mathlib；不把声明文件可被 Lean 接纳与无缺口证明混为一事。

即使暂授这十个 `Statement`，本轮也没有从中取得原 \(\det=N\) 行族的 P/P、P/S₂、S₂/P、S₂/S₂ 联合计数正下界，或强哥德巴赫的有效尾阈值。最直接的对象障碍是：固定 \(d,e\) 后的原行 \(dk+e\ell=N\) 是有理直线，高亏格 Mordell 不直接适用；行列式总空间是三维仿射对象，并非文件所需的阿贝尔簇。其余声明主要控制已有点的高度、点数上界或例外陪集，仍须独立建立能控制原加权交集的算术桥。

## 1. 证据身份、完整读取范围与证明状态

输入是本轮实际上传、已解包至
`/workspace/scratch/616cb235e960/alpoge_upload_audit/source/statements_only/`
的归档。根端记录的压缩归档大小为 **69,913 字节**，SHA256 为
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`。
本分支直接读取解包源码，并独立计算下面十个文件的 hash；没有另下载同名远端文件来代替它。

| 直接读取的源文件 | 读取范围 | 主定理所在行 | 文件 SHA256 |
|---|---:|---:|---|
| [EffectiveFaltings.lean](sandbox:/workspace/scratch/616cb235e960/alpoge_upload_audit/source/statements_only/EffectiveFaltings.lean) | 全文 1–124 | 122 | `ae802dc4960fcbc48abc505a0fdb9defbc25b37186034dfa04fb6fdc0ddf3d5e` |
| [EffectiveFaltingsCosets.lean](sandbox:/workspace/scratch/616cb235e960/alpoge_upload_audit/source/statements_only/EffectiveFaltingsCosets.lean) | 全文 1–433 | 431 | `51fd4eed0ad55569f90d76bbef394f6541ec0a6194cb39dc4c743f999685a3cb` |
| [EffectiveMordell.lean](sandbox:/workspace/scratch/616cb235e960/alpoge_upload_audit/source/statements_only/EffectiveMordell.lean) | 全文 1–123 | 121 | `ce2d991133cb7bb241af7d03752acc94153e3a9bbf44dcb7d242ba00b6bf226a` |
| [EffectiveMordellSharp.lean](sandbox:/workspace/scratch/616cb235e960/alpoge_upload_audit/source/statements_only/EffectiveMordellSharp.lean) | 全文 1–126 | 124 | `4f9466274fd650396006e1d18a877d755c09e73ea7d721bc511311e0a1590566` |
| [UniformMordellCount.lean](sandbox:/workspace/scratch/616cb235e960/alpoge_upload_audit/source/statements_only/UniformMordellCount.lean) | 全文 1–75 | 73 | `9bc7b753e1190f9dcc3cfccf39de4b6b8d20393c76bd3db34edeb5b2646d1166` |
| [UniformMordellCountSharp.lean](sandbox:/workspace/scratch/616cb235e960/alpoge_upload_audit/source/statements_only/UniformMordellCountSharp.lean) | 全文 1–118 | 116 | `1db181196e4639ca695b149fec110603ae04a3df9f9116caba7b37e355166a19` |
| [MordellPlaneCurves.lean](sandbox:/workspace/scratch/616cb235e960/alpoge_upload_audit/source/statements_only/MordellPlaneCurves.lean) | 全文 1–72 | 70 | `c13055d5ae5ec9e3734edc6b80d12c4aab876976b381642a136bb65ffc3b9b47` |
| [SharpMordellConjecture.lean](sandbox:/workspace/scratch/616cb235e960/alpoge_upload_audit/source/statements_only/SharpMordellConjecture.lean) | 全文 1–787，含全部所用定义链 | 785 | `2b81a4347503fd0e9083b6356b85c414acc34b54995a08212b87ced7f29d9283` |
| [LangSilvermanConjecture.lean](sandbox:/workspace/scratch/616cb235e960/alpoge_upload_audit/source/statements_only/LangSilvermanConjecture.lean) | 全文 1–381，含高度及 `Generates` 定义 | 379 | `2a090093480305844551f3e1e4eaef0bc8774b6fcbaf63c3359d900ed2c4abf1` |
| [TorsionConjecture.lean](sandbox:/workspace/scratch/616cb235e960/alpoge_upload_audit/source/statements_only/TorsionConjecture.lean) | 全文 1–90 | 88 | `0fe297372b47e1874fa39ea69fc89ba00b86e05dd263e9aecac934272276f353` |

十份文件各有一处字面 `sorry`，均在上述主定理。未发现这十份源码中另外声明的 `axiom` 或 `opaque`。这不是“整个导入依赖无公理”的审计结论。文件里也有实际的结构、函数、少量范畴映射及实例构造，不能说每一行都只是占位；缺失的是所宣称重大结论的证明体。

以下所有“得到”“界”等表述，均指**暂授该文件的主声明之后**的内容，不表示本次已证明这些声明。

## 2. 两份有效 Faltings：已有点的高度或无限陪集例外

### 2.1 `EffectiveFaltings`

`AbelianVariety` 是数域上具有 proper、geometrically integral 条件的群对象。`Ground` 限为 \(\overline{\mathbb Q}\) 中的中间域，并要求 `NumberField`。给定投影坐标图册、以齐次多项式 \(\sigma\) 切出的集合 X、差法多项式 `law`，以及复杂度约束
\[
m+n+r\le g,\qquad \deg\sigma_i\le g,\qquad\deg\mathrm{law}_{j\ell}\le g,
\]
`OffCosetsWith` 对**已经给定的**具有 F-坐标的点 P∈X 声明二择一：

1. 存在几何点群的无限子群 H，整个 P·H 都落在 X；或
2. P 的坐标高度满足
   \[
   h(z)\le a(g)\bigl(\textstyle\sum h(\sigma_i)+\sum h(\mathrm{law}_{j\ell})\bigr)
   +a(g+d)(1+\log|\Delta_F|),\qquad d=[F:\mathbb Q].
   \]

主声明量词是 \(\exists a:\mathbb N\to\mathbb N\)，`Computable a`，对全部输入成立以上结论，并有 \(a(b)\le\mathrm{ack}(17,b+5)\)。还声明闭集合所需切方程和加法规则存在。没有声明每个 X 都有 F-点；无限陪集也没有被自动排除，且 H 首先是代数闭包上几何点的子群。

### 2.2 `EffectiveFaltingsCosets`

这份扩展声明包含三类不同结论，不能只看文件名“Cosets”就说它输出了可直接枚举的全部陪集列表。

- `OffCosetsWith` 和 `CosetsUniform` 仍是“无限陪集例外或高度上界”。后者要求已给定的对数微分形式族满足 `Spanning`、`Closed`、齐次性，以及真正的 `GroupLaw`；高度界还含 `boundaryCount`。
- `CosetListWith` 的量词是：**给定每一个点 P** 后，存在 H、陪集代表 Q、有限扩域 F′ 和坐标 y，使 P−Q∈H、Q+H 位于指定零点集、扩域次数及 Q 高度受控。H 需要 `SizedSubgroup` 定义中的泛点/代数复杂度见证。它没有把“存在每个点的受控陪集归属”直接等同于程序已生成一份全局列表。
- `OffCutCosetsWith` 进一步要求无限 H 及 P·H 能以次数至多
  \[
  e(g)=(g+2)^{2(g+2)^2}
  \]
  的齐次方程切出，仍保留该例外分支。

文件给出 `vojtaConst` 的完整迭代定义链，声明这些函数可计算，并以 `ack (12+j) (b+5)` 控制其第 j 次 jump；附带 `ack 17`、`ack 18` 的粗上界。常数很明确，但主结论证明仍是同一处 `sorry`。

**对原路线的含义。** 若另建了符合所有条件的阿贝尔簇模型，可以控制已有非陪集点的高度，或分析例外陪集。尚无把原素数/半素数掩码、加权行和、整点窗口嵌入该框架并保持数量的构造；无限几何子群也不保证原整数盒中的素数或半素数供应。

## 3. 三份平面 Mordell：几何高亏格前提不能丢失

### 3.1 `EffectiveMordell`

`HasLargeHeight` 这个名字不能按字面误读成“坐标足够高”。它的实际定义要求：在 \(\overline{\mathbb Q}\) 上不可约，存在由 x、y 生成的函数域，x 超越，G(x,y)=0，并且按文件中黎曼–罗赫式定义的 genus 至少为2。

`Statement` 是 `CurveHeights.Plane ∧ SmoothCurve.PlaneGenus`。前者对全部数域 K、嵌入 K→\(\overline{\mathbb Q}\)、次数≤δ、各系数绝对对数高度≤H 的满足该前提的平面曲线，约束**所有已存在的 K-有理点**每个坐标的高度：
\[
h(P_j)\le(15\delta d)^{2\cdot10^9d}(1+H+\log|\Delta_K|)
+(15\delta d)^{4\cdot10^{16}d},\qquad d=[K:\mathbb Q].
\tag{A1}
\]
`PlaneGenus` 又声明上述函数域定义与文件中光滑、proper、geometrically integral 曲线的全局微分形式 genus 定义相容。它也是待证明主声明的一部分，不能当成另附的已证明桥。文件还定义了 `JointStatement`，但没有另给其证明。

### 3.2 `MordellPlaneCurves`

使用同样的 `HasLargeHeight` 定义，声明 \(\max(h(x),h(y))\) 满足与 (A1) 相同的界。对原路线不是额外的点存在性或素数分布输入；它是同一类高亏格点高度声明的最大坐标版本。

### 3.3 `EffectiveMordellSharp`

主声明 `Special ∧ AllDegrees` 有四个部分。

| 部分 | 源码前提 | 源码结论方向 |
|---|---|---|
| `Superelliptic` | \(s^q=f(t)\)，f 平方自由、次数 m；q≥2，存在 a 使 \(3\le a(q-1)\)，且 m=aq 或 m+1=aq | t 的高度上界；不是任意超椭圆方程 |
| `SmoothPlane` | 齐次次数 q≥4、文件 `Smooth q G` 梯度条件；给定 G(P)=0 和 \(P_i\ne0\) | 比值 \(P_j/P_i\) 的高度上界 |
| `AllDegrees.Mordell` | 几何不可约且 `HasLargeHeight`，系数高度≤H | \(h(P_j)\le\delta^{2^{420}}(H+\mathrm{fieldTerm}(K))\) |
| `AllDegrees.Siegel` | `Type′ G g n` 记录函数域 genus 及 x 或 y 有极点的位置数 n，\(2<2g+n\)；给定点在 S 外整 | 相应的 S-整点高度上界 |

其中
\[
\mathrm{fieldTerm}(K)=\frac{\log|\Delta_K|}{d}+(1+\log d)^{2^{55}},
\]
Siegel 部分还加入 \(d^{-1}\sum_{v\in S}\log Nv\)。所以“对所有次数”没有取消高亏格/双曲性前提，也没有允许 S 增长而不付费用。

**固定原行的检查。** \(dk+e\ell=N\) 有参数化 \(\ell=t,k=(N-et)/d\)，其光滑射影模型是亏格0的直线；x、y 只有共同的无穷远极点，原仿射模型不满足 Siegel 的 \(2<2g+n\)。删去更多除子并把变量解释为 S-单位会改变对象，而且所有新 S-素数的费用必须保留，不能把“某个未知大素数”写成一个固定的小 S。

## 4. 两份 Uniform Mordell：上界与条件模型，不是下界

两文件中的 `SmoothCurve F` 都明确要求相对维数1、光滑、proper、geometrically integral；genus 由全局正则微分形式空间的维数定义，均要求 g≥2。

`UniformMordellCount` 声明
\[
\#C(F)\le G(g+d),\qquad
G=\mathrm{jump}^{[16]}\bigl(b\mapsto\mathrm{ack}(4b+21,b+5)\bigr).
\]
这里 \(\mathrm{jump}(H)(b)=H^{[H^{[99]}(b)]}(b)\)，与源文件迭代定义一致。它确实声明只依赖 genus 与数域次数的统一上界；没有声明 \(\#C(F)>0\)。

`UniformMordellCountSharp` 的 `Count` 改成
\[
\#C(F)\le\mathrm{ack}(11,g+d+5).
\]
另一个 `Model` 分量是**有条件**的：如果已经有
\(\#C(F)>\mathrm{ack}(18,g+5)\)，则存在函数域模型 P、生成元 t、y，二变量次数各≤\(\mathrm{ack}(18,g+5)\)，模型系数高度≤
\[
\mathrm{ack}(18,g+d+5)(1+\log|\Delta_F|).
\]
其 `IsModel` 还要求 t 超越、F⟮t,y⟯ 为整个函数域、方程成立，以及对 y 的次数等于相应扩张次数。不能把这里的“若点很多则存在受控模型”倒读为“该曲线存在很多点”。

若未来把全部坏候选注入有限个统一高亏格曲线并控制纤维，这类上界可能帮助从候选总数中扣除坏点。本归档没有提供该注入、曲线数目、亏格控制或原权上的扣除不等式，因此本次不能执行这一步。

## 5. `SharpMordellConjecture`：带标记曲线的高度—导子声明

787 行全部读取，重点定义链为：局部 Laurent 展开/盘与归约；光滑曲线；`Pair`；好约化、分裂和标记族；psi 高度的比较；导子；`discHeight`；最终八项合取。没有只凭最后的 `Statement` 猜测其含义。

`Pair F` **自身已包含一个 F-有理点 x**，再附一组不包含 x 的互异闭点 Δ；\(\deg\Delta\) 用各闭点的剩余域次数相加。它不是从一条可能没有 F-点的曲线出发，输出一个新点的类型。

导子定义为
\[
\mathrm{cond}(P)=\frac{\sum_{v\in\mathrm{bad}(P)}\log Nv+\log|\Delta_F|}{[F:\mathbb Q]},
\]
其中 bad 包含曲线和全部标记点的好/非分歧归约条件。标记点发生碰撞等也进入该坏约化条件。不能只保留曲线本身坏约化而删去与当前点有关的部分。

`SharpMordellAll` 的量词顺序是
\[
\forall\gamma,n,r\ (n,r\ge1,\ 3<2\gamma+n),\quad
\forall\varepsilon>0,\quad\forall h\text{ 满足 IsHeightOfPsi},\quad
\exists C,\quad\forall F,P,
\]
在 \([F:\mathbb Q]\le r,\ g(C)=\gamma,\deg\Delta=n-1\) 时，
\[
h(F,P)\le(1+\varepsilon)\mathrm{cond}(P)+C.
\tag{A2}
\]
一般 psi 高度中的常数可依赖所选高度；文件并没有把每一个归一化任意的高度的加常数都压成统一数值。

更明确的 `SharpMordellExplicit` 对文件自定义
\(\mathrm{discHeight}=\inf\{h:P.\mathrm{DiscLe}(h)\}\)
声明可用 \(\mathrm{ack}(19,s+5)\)，条件包括
\[
r\le s,\quad\gamma+n\le s+1,\quad1\le\varepsilon(s+1),\quad[F:\mathbb Q]\le r.
\]
最终 `Statement` 还包含该 inf 确为下确界、psi 比较、坏素数集合有限，以及局部形式、分裂、族和迭代常数的辅助声明；所有这些一起由最后一个 `sorry` 承担，并非归档中已给出的推导链。

双曲条件 \(3<2\gamma+n\) 等价于 \(2<2\gamma+\deg\Delta\)。它允许带足够多标记的亏格0情形，但必须检查新增标记对导子的贡献。(A2) 控制已有带标记点的高度与导子，仍没有量词“对每个偶数 N 存在满足原 P/S₂ 角色的点”。

## 6. Lang–Silverman 与扭点：下界的对象要分清

### 6.1 `LangSilvermanConjecture`

文件定义了顶次微分形式、局部格、Faltings 型高度、Néron/半稳定条件、投影图册高度、典范高度及 regulator。关键点是
\[
\widehat h_c(P)=\lim_{n\to\infty}h_c(nP)/n^2
\]
在源码中以 `limUnder` 定义，最终关于它的非平凡性质属于待证明声明，不能仅由这个定义宣布已建立。

取
\[
B=(2[K:\mathbb Q])^{\mathrm{ack}(32,\dim A)}.
\]
主声明包括：

- `LangSilverman`：dim A≠0，**已有点 P** 满足 `Generates {P}`，则 `Below A (B·canon P)`。`Generates` 用由端同态像生成的子群及其饱和在每个非空开集遇到点来定义，不能删成任意 P。
- `HeightGap`：已有非扭点 P 的 \(B\widehat h(P)\ge1\)；另对 rank≤r 的子群 Γ 和自然数 T 给出
  \[
  \#\{P\in\Gamma:\widehat h(P)\le T\}
  \le B\bigl(\lfloor\sqrt{BT}\rfloor+1\bigr)^r.
  \]
- `OverGround`：满足生成前提的点、小高度点集、或线性独立生成组，可以通过高度或 regulator 控制基域上的相关 Faltings/Néron 高度。

所以该文件确实包含“下界”，但它是**已有非扭点的典范高度下界**，不是点数下界，也不是素数交集下界。`Below` 本身还包含 1≤H、存在坏约化支撑 S 及其总费用≤H 等内容；不能只取一个名称便无条件套用。

### 6.2 `TorsionConjecture`

对维数≤g、数域次数≤d 的阿贝尔簇，声明上界
\[
B(g,d)=\bigl(\mathrm{ack}(6,g+9)\,d\bigr)^{\mathrm{ack}(6,g+9)}.
\]
它同时控制 K-有理扭点的数量，以及几何扭点中被所有“固定源码自定义 `IsCM` 元素”的 K-自同构固定的那个子集。这里 `IsCM x` 的精确定义是存在 y，使所有复嵌入 e 都满足 \(e(y)=\overline{e(x)}\)；另有 CMFieldProperties 声明。没有对全部几何扭点一概给有限总数界。

原四元数证书检验的是模 n 的单位及二次子代数中范数1群的阶；在 n 为素数且所选判别式非分裂时，对应 \(\mathbb F_n^\times\) 与二次有限域范数1群。这些不是本文件的数域阿贝尔簇扭点。\(\mathbb G_m\) 也不是 proper 的阿贝尔簇。不能用此扭点界代替模 n 阶证书的供应估计。

## 7. 对原 \(\det=N\) 与 P/S₂ 联合计数的实际适配测试

冻结的原标签 \(r=(\lambda,d,e)\) 保留方程
\[
dk+e\ell=N,
\qquad
\det\begin{pmatrix}d&e\\-\ell&k\end{pmatrix}=N,
\]
以及原盒、排序、粗度、方向复制和权。余坐标角色随物理端层数而变：

| 母层 | 第一余坐标 a | 终端余坐标 b |
|---|---|---|
| 2+2 | P | P |
| 2+3 | P | 原角色严格 S₂ |
| 3+2 | 原角色严格 S₂ | P |
| 3+3 | 原角色严格 S₂ | 原角色严格 S₂ |

需要的是原支持 \(\Omega_r\) 上
\[
I_r=\sum_{(k,\ell)\in\Omega_r}a_r(k)b_r(\ell),\qquad
E_r=I_r-A_rB_r/C_r,
\]
的合法整体控制，最终接回冻结的协方差桥。十文件没有出现这些掩码、原窗口、按中心 N 的分布误差，或原权的统一性结论。

进行了四项直接尝试，结果如下。

1. **把原行直接当作 Mordell 曲线。** 固定 d,e 后是亏格0的仿射直线，失去高亏格前提；不成立。
2. **把全部行列式纤维当作高亏格对象。** 对 N≠0，在有理数上 \(\det M=N\) 经左乘 \(\operatorname{diag}(1/N,1)\) 化成 \(\det=1\)。该三维仿射群型对象不是一维高亏格 proper 曲线，也不是 proper 交换阿贝尔簇；文件没有给出可保持原计数的转换。
3. **借无限陪集供应许多点。** Faltings 的例外陪集首先在几何点群上，未给原整数盒里的点数，更未给各坐标指定素因子层数。原严格 S₂ 角色与素数角色不相交，不能用素性证书统一替换。
4. **用高度或点数上界排除坏候选。** 若坏候选先被编码进受控高亏格曲线，上界原则上可以参与扣除。但归档没有给坏集编码及纤维控制；“合数/指定半素数因子盒”也不是原直线上的一个已给定、统一次数的代数闭子集。任意有限坏集能被高次数多项式拟合，不产生所需统一复杂度。

这些是对直接移植的停止信号，不是证明这十个深刻声明在任何未来论证中都不能与哥德巴赫发生联系。

## 8. 暂授声明后，哪些“有效”用途成立，哪些阈值仍没有

对一个**已核实前提、已给出方程和数域的固定高亏格模型**，明确的坐标高度上界可以将点搜索限制到有限高度范围。对固定的阿贝尔簇数据，相关声明也可能给出例外之外的高度界。这里的有效性确有内容，不能因没有直接供应素数而说它毫无用处。

但它们目前没有给强哥德巴赫的统一 \(N_0\)。一个直接的尺度检查说明原因：若新造模型次数固定、系数含 N，则常见输入只是 \(H\ll\log N\)。例如 (A1) 在 \(K=\mathbb Q\) 下给
\[
h(P)\ll C_\delta\log N+D_\delta,
\]
即坐标至多 \(e^{D_\delta}N^{C_\delta}\)。原盒本来就在 N 的幂尺度内，这种上界不排除大 N，也不能保证盒中有点；界随 N 增长不是一个反例中心的绝对上界。

若要让这些声明形成真正的新推进，至少要提交下列一种可核查桥：

- 把每个潜在反例 N 映到**固定或统一受控**的高亏格对象，并有独立于 N 的有效高度上界以及随 N 增长的高度下界，从而给出真正的 N 上界；或
- 把原候选中的全部坏质量映到一族数量、genus、次数、纤维和高度均受控的曲线/陪集，证明扣除后的质量仍超过原桥所需阈值；或
- 从完整证明中提取一个新的、对增长反射中心和原 P/S₂ 权统一的算术分布估计。

本十文件没有提供上述任何一个桥，也没有提供可供提取方法的主定理证明体。因此本次应登记为：**实际声明与定义链已直接核读；条件适配已测试；原联合供应和有效尾阈值尚未获得。**

R24 旧文件保持冻结，未改 Lean 工程、未编译，也未扩大 P7 枚举。
