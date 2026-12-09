# R31 导子线：正闭路聚合、非等长放大的精确极值与非交换谱桥

日期：2026-12-08，Asia/Shanghai。继承 R30 全部冻结文件。

**结论状态：强哥德巴赫未证明。** 本文证明三个局部结果：原裸中心矩的非负闭路聚合具有准确质量比较；新非等长 Kloosterman 分式界在当前直接应用中的最佳指数仍大于 1；原逆积核与 Kloosterman 矩阵存在准确 Fourier 变换，但短区间支撑和拼接费用不能省略。没有支付新的完整来源数值余项。

## 1. 原接口和本轮问题

令 \(x=2N/3\)，仍在原坏盒
\[
u\in(.28,.285],\qquad v\in(.29,.295],\qquad
\Gamma\in(.51,.55].
\tag{31.C1}
\]
原两列为不交真素数窗 \(A\subset[A_0,2A_0]\)、\(B\subset[B_0,2B_0]\)，其中 \(A_0\asymp x^u,B_0\asymp x^v\)。固定原 Fourier 频率、浅因子和其他外参数之后，核为
\[
K_q(s,t)=e_{c_q}(\nu_q\bar s\bar t),\qquad
\nu_q\equiv \kappa\overline{D_0}\pmod {c_q}.
\tag{31.C2}
\]
实际来源中 \(\kappa=-Nh\ne0\)，\(D_0\) 为固定浅因子乘积；并非逐模任意重新选分子。R30 已给出删除 \(s\mid\kappa\) 或 \(t\mid\kappa\) 的分离双线性和费用 \(x^{\Gamma+v+o(1)}\)，没有断言中心矩对删点单调。

本轮在同一原子族中选共同完整保留矩形 \(A\times B\)，原模数单位条件均成立。若实际系数有逐模删点，可将它们零延拓后用这个完整核的算子范数；这是双线性和的合法比较。中心化参数使用该完整核的 \(b=|B|\)，不能拿另一套删点核的中心矩替换。

记
\[
E_q=K_qK_q^*-bI,\qquad T_{k,q}=\operatorname{tr}(E_q^{2k}).
\]
R27 的准确展开为
\[
T_{k,q}
=\sum_{\substack{s_1,\ldots,s_{2k}\in A\\s_j\ne s_{j+1}}}
\ \sum_{t_1,\ldots,t_{2k}\in B}
e_{c_q}\!\left(\nu_q
\sum_{j=1}^{2k}(\bar s_j-\bar s_{j+1})\bar t_j\right),
\quad s_{2k+1}=s_1.
\tag{31.C3}
\]
每条闭路在这个**裸矩展开**中的系数准确为 \(+1\)。原双线性和的复系数此前由 \(\|\alpha_q\|_2\|K_q\|\|\beta_q\|_2\) 控制，它们没有作为任意符号权进入 (31.C3)。

仍未证明的十阶中心矩目标为
\[
\sum_q T_{5,q}\ll x^{\Gamma+6u+5v+\varepsilon}.
\tag{31.C4}
\]
其上角指数为 \(747/200\)；若有该上界，R27 的外层 Hölder 主指数为 \(3997/4000\)，另须支付原 \(2\rho+\eta/2+o(1)\) 成本。局部候选仍为 \(0.000191335Q_N\)，\(Q_N=\mathfrak S(N)x/(2\log x)\)。R25 的 \(0.00000401Q_N\) 只计一次。盒外、高导子、全部来源和逐偶数正性继续开放。

## 2. 非负闭路聚合：原来的质量比较在此接口内可证

令 \(\mathcal G\) 为共同矩形中有理相位非零的闭路集合。对 \(\gamma\in\mathcal G\)，写
\[
R_\gamma=\sum_j\frac{1/s_j-1/s_{j+1}}{t_j},\qquad
\frac{\kappa}{D_0}R_\gamma=\frac{a_\gamma}{b_\gamma}
\quad\text{（最简分数，\(b_\gamma>0\)）}.
\]
R30 给出
\[
b_\gamma\ge\frac{A_0B_0}{2k}.
\tag{31.C5}
\]
以下 \(\mathcal Q\) 是**实际不同 level** 的有限集合：若原 level 为 \(c_q=qf\)，就在固定 \(f\) 后以 \(c_q\) 为 level，不混用原标签和辅助模数。假设它们均与所有相关分母互素。

定义
\[
t_{\gamma,q}\equiv a_\gamma\bar b_\gamma\pmod q,\qquad
w_{q,t}=\sum_{\gamma\in\mathcal G}1_{t=t_{\gamma,q}}.
\tag{31.C6}
\]

### 定理 31.C1：碰撞不损失非负质量

总质量准确为
\[
\boxed{\ \|w\|_1=\sum_{q,t}|w_{q,t}|
=|\mathcal Q|\,|\mathcal G|.\ }
\tag{31.C7}
\]
对辅助模数 \(1\le c\le C_{\max}<\min_\gamma b_\gamma^2\)、整数 \(|z_1|,|z_2|\le H\)，设
\[
W=\max_{c,z_1,z_2}
\sum_{\substack{q\in\mathcal Q,\ t\bmod q\\
(z_1-ct)(z_2+ct)\equiv1\pmod{cq}}}w_{q,t}.
\tag{31.C8}
\]
若全部高度以固定次数受 \(x\) 控制，则任意固定 \(\varepsilon>0\) 有
\[
\boxed{\ W\ll_\varepsilon x^\varepsilon|\mathcal G|,\qquad
\frac W{\|w\|_1}\ll_\varepsilon
\frac{x^\varepsilon}{|\mathcal Q|}\quad(\mathcal G\ne\varnothing).\ }
\tag{31.C9}
\]
在 \(w\) 上进一步施加外部大筛的掩码，只会减小 (31.C8)，因此这里较强的不带掩码上界足够。

**证明。** 各项非负，先交换有限和即可得到 (31.C7)。不同闭路撞到同一 \(t\) 时质量相加，不抵消。

固定 \(\gamma,c,z_1,z_2\)。R30 的整数多项式为
\[
F_\gamma=(b_\gamma z_1-ca_\gamma)
(b_\gamma z_2+ca_\gamma)-b_\gamma^2.
\]
若同余成立且 \(F_\gamma\ne0\)，则 \(q\mid F_\gamma\)，允许的不同 level 个数至多 \(\tau(|F_\gamma|)\)。若 \(F_\gamma=0\)，R30 的准确分类说明必须 \(b_\gamma^2\mid c\) 才可能有 level 贡献；当前范围排除了此情况。多项式高度及除子界给每条闭路 \(O_\varepsilon(x^\varepsilon)\) 个贡献。再对 \(\gamma\) 求和，得到 (31.C9)。证毕。

### 非负逐模权的准确扩展

若 \(w_{q,t}=\sum_\gamma\lambda_{\gamma,q}1_{t=t_{\gamma,q}}\)，\(\lambda_{\gamma,q}\ge0\)，则
\[
M:=\|w\|_1=\sum_{\gamma,q}\lambda_{\gamma,q},\qquad
D:=\sum_\gamma\sup_q\lambda_{\gamma,q}
\]
满足
\[
W\ll_\varepsilon x^\varepsilon D,\qquad
W/M\ll_\varepsilon x^\varepsilon D/M\quad(M>0).
\tag{31.C10}
\]
尤其若 \(\lambda_{\gamma,q}=v_\gamma\omega_q\ge0\) 且 \(v,\omega\) 非零，
\[
W/M\ll_\varepsilon x^\varepsilon
\|\omega\|_\infty/\|\omega\|_1.
\]
这说明实际 level 覆盖率必须保留；不能对很稀的逐模删点权仍写 \(1/|\mathcal Q|\)。对复权没有 (31.C7)，R30 的一般聚合警告依然有效。

### 能接上的条件与仍缺的桥

Pascadi, *Sums of Kloosterman fractions and applications*, arXiv:2611.34917v1，Theorem 4.1，用特定 level 相位序列控制异常 Maass 谱的加权二次型。其频率集中条件包含
\[
\mathcal XW\ll(QL\mathcal X)^{o(1)}
\|w\|_1(1+L/Q).
\tag{31.C11}
\]
明确说，这要求同时检验
\[
\mathcal X\ll|\mathcal Q|(1+L/Q),\qquad
\sup\{c:\ c\text{ 出现在外部定理的辅助范围内}\}
\le C_{\max}<\min_\gamma b_\gamma^2.
\tag{31.C11a}
\]
其辅助模数尺度为 \(c\asymp L\mathcal X/Q\)，实际支撑常数仍要保留。若不同 level 数目为 \(Q^{1+o(1)}\)，第一门的主幂范围为 \(\mathcal X\lesssim Q+L\)，而不是任意 \(\mathcal X\)。除子界和 level 数目的小正幂费用必须在应用中一并支付。满足这些条件后，(31.C9) 才供应 (31.C11) 的相应主幂条件。这是对 R30 聚合缺口的实质局部推进。

但是原非零闭路和是
\[
\boxed{\ \sum_{q,t}w_{q,t}e_q(t).\ }
\tag{31.C12}
\]
它不是 Theorem 4.1 所估的 Maass Fourier 系数能量。还缺保留原真素数标签、固定 \(\kappa=-Nh\)、权、光滑性和全部费用的 Kuznetsov／放大变换。不能由 (31.C9) 直接推出 (31.C4)。

**为什么小 \(W\) 本身不够。** 取抽象测试权 \(w_{q,t}=1_{t=0}\)，q 遍历许多不同 level。则 (31.C12) 等于 \(\|w\|_1\)，完全没有抵消。另一方面，在外部条件 \(c\nmid z_1-1,c\nmid z_1+1\) 下，\(z_1z_2=1\) 的两个整数解被排除，其余贡献须 \(q\mid z_1z_2-1\)，故同样有除子级 \(W\)。这个测试族不具备原闭路的大非整数分母条件；它只否决“仅凭该集中参数就有加性首系数抵消”的逻辑，绝非原算术族的反例。

## 3. 不等长放大：把自由参数真正优化完

R30 只测试统一长度推论。本轮读到同一论文 Theorem 4.7、公式 (4.11)–(4.12) 及其证明中的互易、公共因子处理和放大参数，而后测试原子分支 \(h=1\)、浅因子为 1、共同分子 \(\vartheta=-N\)。

按该论文记号，两列长度 \(M\ge L_0\)、第三列长度 \(A\)、自由放大长度 \(L\ge1\)。这里改记较短列为 \(L_0\)，避免把原偶数 N 与外文长度 N 混淆。忽略任意固定小正幂，其 (4.11) 的平方范数因子由下式控制：
\[
\begin{split}
|\vartheta|A^2+\frac{M^2}{L}
+\frac{M^{3/2}A}{\sqrt L}
+\frac{ML_0\sqrt A}{L^{3/2}}
+A L_0^{3/2}L^2
\left(1+\frac{|\vartheta|AM^3}{L_0^3L^8}\right)^{1/8}
\left(1+\frac{M^3}{L_0^2L^7}\right)^\theta,
\end{split}
\tag{31.C13}
\]
其中 \(\theta=7/64\) 可用。原定理的互素和区间条件仍需满足；这里授予最有利的权分离，不把它当作已经完成的原来源分离。

坏盒上角取
\[
M=x^{.58},\quad L_0=x^{.55},\quad A\asymp1,\quad
|\vartheta|\asymp x,\quad L=x^\ell.
\]
完整两列的 \(\ell^2\) 范数乘积具有主指数 \(.565\)。括号 (31.C13) 的主指数为
\[
\begin{split}
D(\ell)=\max\big\{&
1,\ 1.16-\ell,\ .87-\ell/2,\ 1.13-3\ell/2,\\
&.825+2\ell+(1.09-8\ell)_+/8
+(7/64)(.64-7\ell)_+\big\}.
\end{split}
\tag{31.C14}
\]

### 命题 31.C2：自由放大长度的精确最优值

\[
\boxed{\ \ell_*=\frac{159}{1600},\qquad
\min_{\ell\ge0}D(\ell)=\frac{1697}{1600},\qquad
\text{总指数}=\frac{701}{640}=1.0953125.\ }
\tag{31.C15}
\]

**证明。** 对任意 \(\ell\)，第二项给 \(D\ge1.16-\ell\)。末项利用
\((1.09-8\ell)_+\ge1.09-8\ell\) 及另一正部非负，给
\(D\ge .96125+\ell\)。因此
\[
D(\ell)\ge\max(1.16-\ell,.96125+\ell)
\ge1.060625=1697/1600.
\]
两条直线在 \(\ell=159/1600\) 相交。代入 (31.C14)，其余各项均不大于该值；尤其第二异常因子此时的正部为零。乘上原两列范数并取平方根，指数为
\(.565+(1697/1600)/2=701/640\)。证毕。

公式 (4.12) 用另一个 \(1/8\) 次幂代替最后两个因子的乘积；在同一 \(\ell_*\) 处，新增比值的指数 \(1.28-14\ell_*\) 为负，且仍含上述两条下界直线，故该替代形式也给相同最优值。

相比 R30 的 \(883/800\)，这里确实改善了，但仍大于 1。更直接地，(31.C13) 的 \(|\vartheta|A^2\) 项在当前 \(h=1\) 直接重组、完整两列范数下，单独给显示上界的指数门
\[
\frac{1+(u+v)+\Gamma}{2}>1.04.
\tag{31.C16}
\]
因此仅调这条现成不等式的 \(L\) 不可能完成当前目标。

**停止范围。** 这是对该具体直接应用所能给出的上界的下限，不是实际指数和的下界；不是对其他放大、真实方向、保留三列结构或原 h 平均的全局否定。原逐模权若尚未分离，情况只会多出尚未支付的假设。

## 4. 非交换放大：原矩阵可以接到哪里

新核读来源：Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, GAFA 36 (2026), 1174–1243，DOI [10.1007/s00039-026-00746-0](https://doi.org/10.1007/s00039-026-00746-0)；arXiv:2511.08445v2。核读 Theorem 1.2、Example 1.3、§2.2–2.3、Proposition 5.1/5.5 及 Theorem 7.1 的机制和适用条件，未在本项目重证整篇表示论结果。

该工具以有限群表示和非交换放大控制**短区间** Kloosterman 双线性式。在平衡不同素数乘积 \(c=pr\) 的情形，长度不超过 \(\sqrt c\) 的两个区间上，相关矩阵范数可得 \(c^{11/12+o(1)}\) 量级。原互素条件必须保留，不能据此给任意稀疏、任意散布的支撑同一价格。

### 定理 31.C3：原逆积核的准确完成恒等式

在 \(\mathbb C^{\mathbb Z/c\mathbb Z}\) 上，定义
\[
F(s,t)=c^{-1/2}e_c(st),\qquad
F_\nu(s,t)=c^{-1/2}e_c(\nu st),
\]
以及单位逆置算子
\[
(Jz)(s)=
\begin{cases}z(\bar s),&(s,c)=1,\\0,&(s,c)>1.\end{cases}
\]
于是 \(F\) 为酉矩阵，\(J=J^*\)，\(J^2=P_{U_c}\)。令
\[
\mathcal S_\nu(m,n)=
\sum_{z\in U_c}e_c(\nu mz+n\bar z),\qquad
\mathcal H_\nu(s,t)=1_{s,t\in U_c}e_c(\nu\bar s\bar t).
\]
则
\[
\boxed{\ \mathcal S_\nu=cF_\nu JF,\qquad
\mathcal H_\nu=\sqrt c\,JF_\nu J
=c^{-1/2}J\mathcal S_\nu F^*.\ }
\tag{31.C17}
\]
若 \(A,B\subset U_c\) 为原真素数支撑，
\[
P_A\mathcal H_\nu P_B
=c^{-1/2}P_AJ\mathcal S_\nu F^*P_B.
\tag{31.C18}
\]

**证明。** 逐项矩阵乘法中 \(J\) 把单位 \(z\) 送到 \(\bar z\)，第一式直接得到 Kloosterman 和；第二式两侧逆置直接给原相位。再用 \(FF^*=I\) 即得最后一式。此恒等式甚至不要求 \(\nu\) 为单位；若要使用 \(F_\nu\) 的酉性，则另须 \((\nu,c)=1\)。证毕。

这是一条真正的算术矩阵桥，但左侧支撑变成 \(A^{-1}\)，右侧变成 \(F^*P_B\) 的像。后者一般不是短区间支撑。

### 命题 31.C4：不能无价压缩变换后的任意原方向

若 \(B\ne\varnothing\)，\(R\subset\mathbb Z/c\mathbb Z\)，\(|R|=h<c\)，则
\[
\boxed{\ \|(I-P_R)F^*P_B\|\ge\sqrt{1-h/c}.\ }
\tag{31.C19}
\]

**证明。** 取任意实际 \(t\in B\)，输入单位向量 \(\delta_t\)。\(F^*\delta_t\) 的 c 个坐标模均为 \(c^{-1/2}\)，删去 R 后的平方范数恰为 \(1-h/c\)。证毕。

因此对任意原列系数的算子范数方法，不能把变换后的支撑压到 \(O(\sqrt c)\) 个频率，同时声称误差趋零。这个反例使用原集合内的单点输入，不伪造额外的算术对象。它不排除原特殊系数具有可证的额外结构。

### 继续尝试全部短块拼接，费用仍过大

把 \(A^{-1}\) 和完整频率坐标分别按长度 \(H\asymp\sqrt c\) 的区间分块，实际占用块数为 \(R_A,R_B\)。若每个允许短块的 \(\mathcal S_\nu\) 范数至多 \(b_c\)，则对分块向量应用三角不等式，再分别 Cauchy–Schwarz，准确得到
\[
\boxed{\ \|P_A\mathcal H_\nu P_B\|
\le c^{-1/2}b_c\sqrt{R_AR_B}.\ }
\tag{31.C20}
\]
例如平衡半素数、单位分子时，左侧行参数均为单位，故原文的相关互素掩码可保留。若用上文 \(b_c\ll c^{11/12+o(1)}\)，最坏两侧各 \(O(\sqrt c)\) 块给 \(c^{11/12+o(1)}\)。即使额外授予左侧只占一个短块，右侧全频率仍给 \(c^{2/3+o(1)}\)。二者都弱于直接由 \(J,F_\nu\) 得到的 \(\|\mathcal H_\nu\|\le\sqrt c\)。

这说明**逐块取绝对值再拼接**未产生有用升级。真正可能的新入口须保留块间相关、实际方向或另建适配逆置支撑的表示论放大，而不是只把现成短块定理换个名称。

## 5. 本轮停止信号与重启条件

| 编号 | 已定位的停止信号 | 允许重新推进的具体新输入 |
|---|---|---|
| C31-S1 | 原始复权或高度稀疏逐模权不满足 (31.C7) | 提供真实非负化，或证明实际 \(D/M\) 上界 |
| C31-S2 | 小集中参数没有变成原首 Fourier 系数的抵消 | 从 (31.C12) 到可用谱能量的准确变换及全部费用 |
| C31-S3 | 直接不等长放大精确最优 \(701/640>1\) | 改变实际和的结构、保留有利平均或取得更强独立估计 |
| C31-S4 | 短频率压缩的算子误差至少 (31.C19) | 原真实方向的额外结构，或无需短支撑的新范数界 |
| C31-S5 | 全频率短块绝对值拼接给 (31.C20)，失去收益 | 跨块有符号相关／非交换放大的实际改造 |

这些停止均局限于指定方法和量词，不是“强哥猜不可证明”的结论。

## 6. 证据等级和来源

- 稿内证明：(31.C7)–(31.C10)、(31.C15)、(31.C17)–(31.C20) 为本轮给出的独立有限代数或不等式证明；(31.C5) 和整数零分类明确继承 R30。
- 外部定理：上列两篇 Pascadi 原文已读取适用声明及相关证明机制；正文核读不等于本项目 Lean 内核验证。
- 配套证书：用有理数和整数多项式检验有限实例、指数极值和完成恒等式；它只能发现局部错误，不能替代任意参数证明或 Goldbach 证明。
- 全局状态：(31.C4)、完整 SOURCE、数值余项以及每个偶数的两素数表示均未闭合。本轮没有 Lean 编译，也没有新增外部公理。

原始文献：

1. https://arxiv.org/abs/2611.34917 ，v1；Theorem 4.1、Theorem 4.7、(4.11)–(4.12)。
2. https://arxiv.org/abs/2511.08445 ，v2；以及上述 GAFA 正式版。
3. 继承文件：`prior_round30/conductor_round30.md`、其中保存的 R27 原中心矩接口和全部冻结推导。
