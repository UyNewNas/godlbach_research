# 方向谱第十轮：全行采样框架、真实公因子与列内容层

日期：2026-12-06，Asia/Shanghai。

**原 \(\mathcal V\ll XQ/(K\log X)\) 仍未证明。** 本轮把第九轮的共同对偶序列推进到全部非零行的二次型，并实际恢复原物理分母公因子、列内容和频率 gcd 层。新增结果不是原中心标量的另一种估计。

主要产物：

1. 对共同序列，全非零行能量有精确的 \(j-k\pmod p\) 公式；经典大筛及 Wolke 的素数模数大筛直接控制整个行族。
2. 去掉第九轮的 \((D_1,D_2)=1\) 限制后，真实分母 gcd 层仍可合成为同一个与 \(p\) 无关的序列。
3. 对 route 38 实际的列内容
   \(z_i=\gcd(|h_i|,D_i)\)，给出精确 Möbius 展开及新的范数界
   \[
   \|\mathcal S^{\delta;z_1,z_2}\|_{H^1_\tau(\ell^2)}
   \ll \frac{X^{1+o(1)}}{\min(z_1,z_2)^{3/2}\max(z_1,z_2)^{1/2}}.
   \]
4. 原 \(F_{pr}^{-1}\) 与高谱投影通过明确的加权采样局部质量接入，不把未加权结论直接称为原能量界。频率 gcd 层会拉回实际行权，不能免费忽略这种变化。

## 1. 固定原对象及来源边界

根代理本轮刷新确认路线分支 HEAD 仍为
64c7cca1269290bbaaf85ddaa6a3ddeda4a31952；本轮只复核未变的 round 36、38 中所需定义，没有重复大段读取旧正规形或纤维恒等式。

采用
\[
B=X^{27/40},\quad Q=X^{13/20},\quad H=X^{13/40},
\quad J=X^{7/20},\quad K=X^{1/20},\quad N=\tau X,\ 1\le\tau\le2.
\]
固定非零整数内部行列式 \(\delta\)，允许
\[
0<|\delta|\le \Delta:=K^3(\log X)^6=X^{3/20+o(1)}.
\tag{10.1}
\]
因此 \(\Delta=o(J)\)、\(X\Delta=o(Q^2)\)，且最终 \(\Delta<p\)。
原素数标签系数保持为
\[
\alpha_D=\sum_{\substack{d\asymp X^{7/40}\ {\rm prime}\\
d\mid D,\ D/d\asymp X^{1/2}}}(\log d)\mu(D/d),
\]
另一列 \(\beta_D\) 相同，或带分别属于两列的原平滑窗。
始终有 \(|\alpha_D|+|\beta_D|\ll X^{o(1)}\)，且对于任意正整数 \(a\)，
\[
\sum_{m\asymp B/a}|\alpha_{am}|^2\ll (B/a)X^{o(1)}.
\tag{10.2}
\]
真实标签给 \(p\nmid D\)：最终 \(p\) 大于标签及其 Möbius 余因子。以下缩放后的所有分母仍是 \(p\)-单位。

本轮的实际基础母式是
\[
C^\delta_{p,r}(N)=
\sum_{D_1,D_2\asymp B}\alpha_{D_1}\beta_{D_2}
\frac{N^2}{pD_1D_2}
\sum_{\substack{h_1D_2-h_2D_1=p\delta\\
h_i\equiv rD_i\pmod p}}
\widehat f\!\left(-\frac{Nh_1}{pD_1}\right)
\widehat g\!\left(-\frac{Nh_2}{pD_2}\right),
\tag{10.3}
\]
其中 \(f,g\in C_c^\infty((0,1))\)。与第九轮不同，(10.3) 不要求分母互素。

这是保留真实 \(\Lambda(d_i)\mu(n_i)\)、原行和原幅度的物理块。它尚未包括最终 \(W_\alpha\) 的全部残余掩码，尤其未包括配对之后施加的交叉 gcd 掩码。对一列或一个原子的真指标作限制，与对平方后的配对选择子集，必须区分。

## 2. 全行 Parseval：准确的 \(p^{-2}\) 采样归一化

设有限序列 \(s_j\) 支撑于一个长度不超过 \(R\) 的整数区间，
\[
P_s(\theta)=\sum_j s_j e(j\theta),\qquad
c_{p,r}=p^{-1}P_s(r/p).
\]
令 \(\mathcal P\subset[Q,2Q]\) 为任意素数子集。完整行正交性给
\[
\boxed{
\sum_{p\in\mathcal P}\sum_{r=1}^{p-1}|c_{p,r}|^2
=\sum_p\frac1p\sum_{j\equiv k\ (p)}s_j\overline{s_k}
-\sum_p\frac1{p^2}\left|\sum_j s_j\right|^2.}
\tag{10.4}
\]
右侧第二项正是删去零行的费用，未将零行擅自设为零。

记
\[
a_Q(d)=\sum_{\substack{p\in\mathcal P\\p\mid d}}\frac1p,\qquad
A_Q=\sum_{p\in\mathcal P}\frac1p,\qquad
B_Q=\sum_{p\in\mathcal P}\frac1{p^2}.
\]
则 (10.4) 亦为
\[
A_Q\|s\|_2^2+
2\operatorname{Re}\sum_{d=1}^{R-1}a_Q(d)
\sum_j s_{j+d}\overline{s_j}
-B_Q|P_s(0)|^2.
\tag{10.5}
\]
当 \(R<Q^2\)，每个非零 \(d\) 至多含一枚所考虑的素数因子。这个稀疏事实本身不能把全部自相关取绝对值后当成对角量；真正有用的是保留正二次型的采样形式。

所有非零 \(r/p\) 均既约且互异，间距至少 \(1/(4Q^2)\)。经典加性大筛于是给
\[
\boxed{
\sum_p\sum_{r\ne0}|c_{p,r}|^2
\ll (1+R/Q^2)\|s\|_2^2.}
\tag{10.6}
\]
这里先对 \(|P_s(r/p)|^2\) 用 \(R+4Q^2\) 的大筛常数，再用
\(p^{-2}\le Q^{-2}\)。不能误用 \(p^{-1}\) 作为这个采样平方的权。

### 2.1 实际可用的素数模数改进

重新读取 [Iwaniec, The large sieve with prime moduli, RMI 38 (2022), 2337–2354](https://ems.press/content/serial-article-files/39116?nt=1)，Theorem 1（署名 D. Wolke），式 (1.3)，及 §2 的证明 (2.2)—(2.7)。其任意系数版本给
\[
\sum_{p\asymp Q}\sum_{r\ne0}|P_s(r/p)|^2
\ll Q^2\frac{\log\log(3Q)}{\log(Q/\sqrt R)}\|s\|_2^2,
\quad R\le Q^2(\log Q)^{-8},
\tag{10.7}
\]
对整数区间的平移只增加单位模相位。
本题 \(R\asymp X\)，甚至后文 \(R\ll X\Delta\)，均有固定幂余量。
所以令
\[
\eta_X=\frac{\log\log(3X)}{\log X},
\]
可把 (10.6) 在这些范围内加强为
\[
\boxed{\sum_p\sum_{r\ne0}|c_{p,r}|^2\ll\eta_X\|s\|_2^2.}
\tag{10.8}
\]
这是算子层面额外的对数因子。Iwaniec 的 Theorems 2—3 去掉 \(\log\log\) 需要更多系数条件；没有证明真实 \(\mathcal S_j\) 满足那些条件，本轮不调用。
比较的是同一个输入 \(\|s\|_2^2\) 前的映射常数。后文将算术范数粗写成
\(X^{o(1)}\) 时，该记号可能大于任何固定对数幂，因此不能据此声称最终原预算已经净赚一个对数因子。

## 3. 恢复全部物理分母 gcd

令 \(b=(D_1,D_2)\)，写 \(D_1=bm,D_2=bn\)，\((m,n)=1\)。
因为 \(p\nmid b\)，非空层必有 \(b\mid\delta\)。置
\[
N_b=N/b,\quad \delta_b=\delta/b,\quad B_b=B/b,\quad r_b=br\pmod p.
\]
(10.3) 的该层恰为互素基础块
\[
C^{\delta_b}_{p,r_b}(N_b;\alpha_{b*},\beta_{b*}),
\tag{10.9}
\]
没有额外缩放因子：\(N_b^2/(pmn)=N^2/(pD_1D_2)\)，Fourier 参数亦逐项相同。

用第九轮的精确 Poisson 引理，令
\[
T^{(b)}_j=
\sum_{\substack{m,n\asymp B_b\\(m,n)=1}}
\alpha_{bm}\beta_{bn}
e(-j\delta_b\overline m/n)
\frac{N_b}{mn}\int f(u)g(j/N_b-u)
e(N_b\delta_bu/(mn))\,du.
\]
则
\[
C^\delta_{p,r}
=\frac1p\sum_k S^\delta_k e(kr/p),\qquad
\boxed{S^\delta_k=\sum_{\substack{b\mid\delta\\b\mid k}}T^{(b)}_{k/b}.}
\tag{10.10}
\]
各 \(T^{(b)}\) 支撑于 \(0<j<2N/b\)，所以同一个
\(S^\delta\) 支撑于 \(0<k<2N\)。每个值和每个分母 gcd 条件都不依赖 \(p\)。
离散置入 \(k=bj\) 保持该分量的 \(\ell^2\) 范数，没有连续换元中的额外测度因子。

实际核的规范参数满足
\[
\frac{N_b\delta_b}{B_b^2}=\frac{N\delta}{B^2}.
\tag{10.11}
\]
因此真实平滑幅度的 Fourier \(L^1\) 分离成本为
\(N_b/B_b^2=Nb/B^2\)，不是免费取 1；对 \(\partial_\tau\) 同样成立。
第九轮有理点大筛及 (10.2) 给
\[
\|T^{(b)}\|_{H^1_\tau(\ell^2)}
\ll \frac{X^{1+o(1)}}b,\qquad
\|S^\delta\|_{H^1_\tau(\ell^2)}\ll X^{1+o(1)}.
\tag{10.12}
\]
最后一步只付 \(\sum_{b\mid\delta}b^{-1}\) 及固定阶除数因子。
与 (10.8) 合并，得到固定 \(\delta\) 的全部真实基础非零行上界
\[
\boxed{\sum_p\int_1^2\sum_{r\ne0}
\bigl(|C^\delta_{p,r}|^2+|\partial_\tau C^\delta_{p,r}|^2\bigr)\,d\tau
\ll \eta_X X^{2+o(1)}.}
\tag{10.13}
\]
它已不要求物理分母互素；仍是未加入原行权的界。
式中的 \(\eta_X\) 精确属于 \(\|S^\delta\|_{H^1}^2\) 到行能量的映射；
若要结算原 \(1/\log X\) 预算，尚须把其余 \(X^{o(1)}\) 损失显式化。

## 4. 真正恢复 route 38 的两列内容

route 38 使用
\[
z_i=\gcd(|h_i|,D_i),\qquad v_i=(h_i,D_i)^T=z_iw_i.
\]
记 \(C^{\delta;z_1,z_2}_{p,r}\) 为 (10.3) 加入这两个精确内容指标后的原子。它不是人为选择的独立 \(\delta\) 系数。

### 4.1 精确 Möbius 展开

恒等式
\[
1_{\gcd(|h|,D)=z}
=1_{z\mid h,D}\sum_{\substack{a\mid h/z\\a\mid D/z}}\mu(a)
\tag{10.14}
\]
对全部整数 \(h\) 成立。设 \(\ell_i=z_i a_i\)，代入
\[
D_i=\ell_i m_i,\qquad h_i=\ell_i v_i.
\]
因为所有 \(\ell_i\) 为 \(p\)-单位，原行仍是
\(v_i\equiv rm_i\pmod p\)。非空层要求
\(\ell_1\ell_2\mid\delta\)，内部行列式变为
\[
v_1m_2-v_2m_1=p\delta/(\ell_1\ell_2).
\]
原幅度准确变为 \((\ell_1\ell_2)^{-1}\) 倍、中心仍为 \(N\) 的同形基础幅度；两个分母长度分别为 \(B/\ell_1\)、\(B/\ell_2\)。

再令 \(q=(m_1,m_2)\)，写 \(m_i=q n_i\)。必须有
\(\ell_1\ell_2q\mid\delta\)。定义
\[
N_0=N/q,\quad \delta_0=\delta/(\ell_1\ell_2q),\quad
B_i=B/(\ell_iq),
\]
\[
\begin{aligned}
T^{\ell_1,\ell_2,q}_j
={}&\sum_{\substack{n_1\asymp B_1,n_2\asymp B_2\\(n_1,n_2)=1}}
\alpha_{\ell_1qn_1}\beta_{\ell_2qn_2}
e(-j\delta_0\overline{n_1}/n_2)\\
&\times \frac{N_0}{n_1n_2}
\int f(u)g(j/N_0-u)e(N_0\delta_0u/(n_1n_2))\,du .
\end{aligned}
\tag{10.15}
\]
于是精确的共同序列为
\[
\boxed{
S^{\delta;z_1,z_2}_k=
\sum_{\substack{a_1,a_2,q\ge1\\
\ell_i=z_i a_i,\ \ell_1\ell_2q\mid\delta\\q\mid k}}
\frac{\mu(a_1)\mu(a_2)}{\ell_1\ell_2}
T^{\ell_1,\ell_2,q}_{k/q},}
\tag{10.16}
\]
\[
\boxed{C^{\delta;z_1,z_2}_{p,r}
=p^{-1}\sum_k S^{\delta;z_1,z_2}_k e(kr/p),\qquad
\operatorname{supp}S^{\delta;z_1,z_2}\subset(0,2N).}
\tag{10.17}
\]
所有原始 \(\mu(D_i/d_i)\)、真素数标签、原窗口和额外的
\(\mu(a_i)\) 均实际保留。\(\mu(a_i)\) 是内容指标的精确反演系数，不是原 Möbius 权的替代。
同样，\(k=qj\) 是离散序列的等距置入，不产生 \(\sqrt q\) 损失或收益。

### 4.2 非平衡分母的大筛引理

以下给出新内容层需要的真正系数成本。设互素基础块的分母长度为
\(U\le V\)、时间尺度 \(A\)、非零整数相位倍率 \(d\)。若
\[
A\ll V^2,\qquad A|d|\,U\ll V^3,\qquad
A|d|/(UV)\ll1,
\tag{10.18}
\]
且两列系数分别满足平方范数 \(UX^{o(1)}\)、\(VX^{o(1)}\)，则其共同序列满足
\[
\boxed{\|T\|_{H^1_\tau(\ell^2)}\ll A\sqrt{V/U}\,X^{o(1)}.}
\tag{10.19}
\]
这里参数 \(A\) 随 \(\tau\) 线性变化，其他整数参数固定。

证明：用互反公式选择较长变量作逆元分母。新增相位
\(e(\pm jd/(mn))\) 合入实际核，其全部规范混合导数由
\(A|d|/(UV)\ll1\) 控制。真实 Fourier 分离成本为 \(A/(UV)\)。
按 \(e=(n,d)\) 分层，约化分母为 \(n/e\)。固定既约相位时，较短变量出现的重数至多
\(O(1+Ue/V)\)。长度 \(O(A)\) 的有理点大筛的层成本是
\[
(1+Ue/V)\bigl(A+(V/e)^2\bigr)
\ll A+A|d|U/V+V^2+UV\ll V^2.
\]
合并 \(e\mid d\) 只付固定阶除数因子。恢复真实幅度及系数范数，得到
\[
(A/(UV))\cdot V\cdot\sqrt{UV}\,X^{o(1)}
=A\sqrt{V/U}\,X^{o(1)}.
\]
同样的分离及混合导数界用于 \(\partial_\tau\)。证毕。

### 4.3 本题全部内容层满足该引理

令 \(a=\min(\ell_1,\ell_2)\)、\(b=\max(\ell_1,\ell_2)\)。
在 (10.15) 中
\[
U=B/(bq),\quad V=B/(aq),\quad A=N/q,\quad
|d|=|\delta|/(abq).
\]
三个准入比值分别满足
\[
\frac A{V^2}=\frac{Na^2q}{B^2}\ll\Delta/J,\quad
\frac{A|d|U}{V^3}=\frac{N|\delta|a^2}{B^2b^2}\ll\Delta/J,\quad
\frac{A|d|}{UV}=\frac{N|\delta|}{B^2}\ll\Delta/J.
\tag{10.20}
\]
第一式使用 \(a^2q\le abq\le|\delta|\)。这是实际除法关系带来的统一性，未给任意联合系数免费准入。

因此每个 (10.16) 中的分量有
\[
\left\|\frac{T^{\ell_1,\ell_2,q}}{\ell_1\ell_2}\right\|_{H^1_\tau(\ell^2)}
\ll \frac{X^{1+o(1)}}{q\,a^{3/2}b^{1/2}}.
\]
对有限除子三元组求和，得
\[
\boxed{
\|S^{\delta;z_1,z_2}\|_{H^1_\tau(\ell^2)}
\ll\frac{X^{1+o(1)}}{\min(z_1,z_2)^{3/2}\max(z_1,z_2)^{1/2}}.}
\tag{10.21}
\]
\(z_1z_2\nmid\delta\) 时该族为空。

所以对原内容层的全非零行，
\[
\boxed{
\sum_p\int_1^2\sum_{r\ne0}
\bigl(|C^{\delta;z_1,z_2}_{p,r}|^2+
|\partial_\tau C^{\delta;z_1,z_2}_{p,r}|^2\bigr)\,d\tau
\ll \eta_X\frac{X^{2+o(1)}}{\min(z_1,z_2)^3\max(z_1,z_2)}.}
\tag{10.22}
\]

对固定 \(\delta\)，任意只依赖内容对的有界选择都可在 (10.16) 中准确保留。特别地：

- 恢复原 \(z_i<K(\log X)^3\) 截点只付除子数量；
- 至少一列 \(z_i\ge Z\) 的原内容尾有上界
  \(\eta_X X^{2+o(1)}/Z\)；
- 两列均 \(z_i\ge Z\) 的内容尾有上界
  \(\eta_X X^{2+o(1)}/Z^4\)。

这些是固定 \(\delta\)、原基础幅度下的真实全行结论。对全部 \(\delta\) 再求和时仍必须支付其范数成本，不能把这里的层选择冒称为第九轮任意可分的 \(\nu_\delta\)。

## 5. 恢复实际行权与高谱投影：需要什么局部质量

令原行权 \(F_{pr}>0\)，\(D_p=\operatorname{diag}(F_{pr})\)，原投影为
\(Q_p=I\) 或 \(I-u_pu_p^*\)，\(\|u_p\|_2=1\)。
这一范围来自已核的原 round 36 §6 (36.9) 和 STATUS 的 Round 35 说明。
若后续实际定义采用一般正交投影，仍可用下述收缩上界，但不再使用单项秩一相减的等式。
零权行如有，应先限于原有定义的有效行，不能取 \(1/0\)。
取实际模数权 \(w_p\)，定义正测度
\[
d\mu(\theta)=\sum_{p,r\ne0}
\frac{|w_p|^2}{p^2F_{pr}}\delta_{r/p}(d\theta).
\tag{10.23}
\]
原行投影先完整保留。对共同序列 \(s\)，其二次型恰等于
\[
\int|P_s|^2\,d\mu
-\sum_{\substack{p\\Q_p=I-u_pu_p^*}}
\frac{|w_p|^2}{p^2}
\left|\sum_j s_j\sum_{r\ne0}
\frac{\overline{u_{pr}}}{\sqrt{F_{pr}}}e(jr/p)\right|^2.
\tag{10.24}
\]
这给出第九轮 (9.26) 的实际协方差表达。减项非负，可以在求上界时丢掉，但未称它为均匀低模，也未在 \(p\) 方向另做中心化。

**加权采样引理。** 对正测度 \(\mu\) 及长度不超过 \(R\) 的频率区间，置
\[
\mathfrak A_R(\mu)=R\sup_{\theta\in\mathbb R/\mathbb Z}
\mu\{\xi:\|\xi-\theta\|\le R^{-1}\}.
\tag{10.25}
\]
则
\[
\boxed{\int|P_s|^2\,d\mu\ll\mathfrak A_R(\mu)\|s\|_2^2.}
\tag{10.26}
\]
证明：以一个 Fourier 系数在所需频带上等于 1 的平滑再生核卷积。
核的 \(L^1\) 范数有界，绝对值至多
\(CR(1+R\|\theta\|)^{-2}\)。Cauchy 后按宽 \(1/R\) 的环带积分，
可和的衰减给 (10.26)。这是一条完整的确定性证明，无需假设行权平滑。

反过来，用长度 \(R\) 的归一化 Dirichlet 波包，并把一段长
\(2/R\) 的弧分为固定个更短弧，可得：对该完整频率空间的最佳采样常数至少为
\(c\mathfrak A_R(\mu)\)。所以局部质量是通用采样映射的准确指标；
这一必要性不声称对真实 Möbius 子类或减去低模后的能量同样必要。

对 (10.17) 取 \(R=\lceil4X\rceil\)。若原 \(F,Q\) 在尺度内固定，
或 (10.25) 对时间一致成立，则 (10.21)、(10.24)—(10.26) 给
\[
\boxed{
\sum_p|w_p|^2\int_1^2
\left(\|Q_pD_p^{-1/2}\mathbf C^{\delta;z_1,z_2}\|_2^2+
\|Q_pD_p^{-1/2}\partial_\tau\mathbf C^{\delta;z_1,z_2}\|_2^2\right)d\tau
\ll
\mathfrak A_{4X}(\mu)
\frac{X^{2+o(1)}}{\min(z_1,z_2)^3\max(z_1,z_2)}.}
\tag{10.27}
\]
因此本轮已经给出带原行权的**条件明确的范数映射**，而不是将 (10.22) 直接改名。
目前尚未从最终原 \(F_{pr},w_p\) 证明足够小的
\(\mathfrak A_{4X}(\mu)\)。

较弱但易读的版本是设
\(M_F=\sup_{p,r}|w_p|^2/F_{pr}\)，由 (10.8) 得
\(\mathfrak E\ll M_F\eta_X\|S\|_{H^1}^2\)。
要用最粗内容层 \(z_1=z_2=1\) 的现有范数直接达到原预算，
需额外支付约 \(Q/(KX\log X)\) 量级的局部采样常数及明确的除数/对数损失。
本稿没有证明该条件，也没有将它宣称为原算术对象的必要条件。

## 6. 实际频率 gcd：行置换的权重不能省略

原 route 36—38 使用 \(g=\gcd(|h_1|,|h_2|)\)、\(\delta=gk\)。
在非零行，\(p\nmid h_i\)，所以 \(g\mid\delta\)。
对指定 \(g\)，精确反演给
\[
1_{\gcd(|h_1|,|h_2|)=g}
=\sum_{d\mid\delta/g}\mu(d)\,1_{gd\mid h_1,h_2}.
\]
记 \(\ell=gd\)。令 \(h_i=\ell v_i\)，则
\[
\boxed{
C^{\delta;g}_{p,r}(N)
=\sum_{d\mid\delta/g}\frac{\mu(d)}{(gd)^2}
C^{\delta/(gd)}_{p,r\overline{gd}}(N\,gd).}
\tag{10.28}
\]
右侧 \(C\) 是第 3 节已恢复全部分母 gcd 的块。
原幅度产生 \(\ell^{-2}\)，原行变为
\(r\ell^{-1}\pmod p\)，不能只把 \(\delta\) 改小而忘掉这两项。

新共同序列支撑长度 \(O(X\ell)\)。实际规范相位仍为
\((N\ell)(\delta/\ell)/B^2=N\delta/B^2\)，所以幅度和
\(\partial_\tau\) 成本保持一致。其二范数为 \(X\ell\,X^{o(1)}\)。
对全部非零行，乘 \(\ell^{-1}\) 是置换，故由 (10.7) 及
\(X\ell\le X\Delta\ll Q^2\) 得
\[
\boxed{\sum_p\int\sum_{r\ne0}
\left(|C^{\delta;g}_{p,r}|^2+|\partial_\tau C^{\delta;g}_{p,r}|^2\right)
\ll \eta_X\,X^{2+o(1)}/g^2.}
\tag{10.29}
\]

**带实际行权时不能作同样省略。** 定义拉回测度
\[
\mu_\ell=\sum_{p,r\ne0}
\frac{|w_p|^2}{p^2F_{pr}}\,
\delta_{\,r\overline\ell/p}.
\tag{10.30}
\]
对相应加权高谱能量，只能由投影收缩和 Minkowski 得
\[
\boxed{
\sqrt{\mathfrak E^{\delta;g}}
\ll X^{1+o(1)}
\sum_{d\mid\delta/g}
\frac{\sqrt{\mathfrak A_{\,4Xgd}(\mu_{gd})}}{gd}.}
\tag{10.31}
\]
这显示 gcd 标记后真正需要的行权均匀性：它涉及原权在不同乘法置换后的局部采样质量。
没有把原 \(F_{pr}\) 假设为置换不变，也没有把内容层和频率 gcd 两个独立估计未经联合反演便相乘。

## 7. 时间导数与原中心

以上 \(\partial_\tau\) 均在固定整数频率、固定物理行和固定所有整数掩码下，对 (10.3) 的实际母幅度求导。所有变换中
\[
\frac{N_0\delta_0}{B_1B_2}=\frac{N\delta}{B^2}
\]
使规范相位导数一致可控；没有用移动中心平均，也没有将
\(N+pk\) 的大小替换成 \(k\) 的长度。

若某后续来源把外部中心相位 \(e(-Nr/p)\) 也吸入所称的 \(C_{pr}\)，则普通导数必须另保留
\[
\partial_\tau\bigl(e(-Nr/p)C_{pr}\bigr)
=e(-Nr/p)\left(\partial_\tau C_{pr}
-2\pi iX(r/p)C_{pr}\right).
\tag{10.32}
\]
该项不能凭“相位在平方中消失”而删去；用现有通用范数至多付额外 \(X^2\) 的平方损失。
本稿的 \(H^1\) 结果采用 (10.3) 明确的母幅度定义。最终 \(W_\alpha\) 是否按此约定分配外部相位，仍属原来源链核对范围。

原 \(p-1\) 中心化标量若需回传，可直接把共同
\(S_k\) 代回第九轮精确公式；本轮没有将原 \(p-1\) 改为有效行数。
全行估计和该标量中心化是不同但相容的操作。

## 8. 新文献尝试：合数模数不再是单独的停止理由

### 8.1 已成功迁移：素数模数采样

- 原始来源：Henryk Iwaniec，The large sieve with prime moduli，正式刊本，2022-12-23，DOI 10.4171/RMI/1381。
- 实读位置：Theorem 1 (Wolke)、Theorems 2—3 的条件、§2 (2.2)—(2.7)。
- 可迁移结果：(10.7)，任意加性 Fourier 系数。
- 实际准入：共同序列长度至多 \(X\Delta=X^{1.15+o(1)}\)，模数平方为 \(X^{1.3}\)；原非零行正好是既约采样点。
- 停止信号：不可把 Theorems 2—3 的额外系数条件自动传给 \(\mathcal S_k\)，亦不可将无权点集定理直接当成任意 \(F_{pr}^{-1}\) 的加权版。

### 8.2 实读新输入：非交换放大与合数模数

原文为 Alexandru Pascadi，
[Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums](https://link.springer.com/article/10.1007/s00039-026-00746-0)，
Geometric and Functional Analysis 36 (2026), 1174–1243，正式发布 2026-08-21。
本轮实读 Theorems 1.1、1.2、7.1、7.8 及 §7.1 的算子范数归约。

Theorem 7.1 处理两个独立系数列、整数区间长度 \(1\le N_1\le M_1\le c\)、原始限制
\((m,n,c)=1\)、单位 \(a\bmod c\)，以及
\(c=dd'e,\ d'\mid d,\ (d,e)=1\)。若 \(f^2\) 是 \(cd\) 的最大平方因子，则其界为
\[
\|\alpha\|_2\|\beta\|_2 c^{1+o(1)}
\left(\frac{dM_1^3N_1}{c^3}+
\frac{fM_1^2}{c^2}+\frac f{d^2}\right)^{1/6}.
\tag{10.33}
\]
Theorem 1.1 合并其他方法后覆盖一般模数的平方根长度。
因此第九轮针对 Shkredov 单个有限素域输入指出的“合数模数不符”不能作为所有当前工具的停止理由。

但原 route 38 的对象是薄逆元曲线上的真实联合权，尚不是 (10.33) 的两列独立系数。即使先假设得到可分量 \(A(y)B(z)\)，在模 \(c\) 上完成也给
\[
\sum_{\substack{y\bmod c\\(y,c)=1}}A(y)B(-\bar y)
=\frac1{c^2}\sum_{a,b\bmod c}\widehat A(a)\widehat B(b)S(a,-b;c).
\tag{10.34}
\]
完整 Fourier 变换满足
\(\|\widehat A\|_2=\sqrt c\|A\|_2\)，完整 Kloosterman 矩阵的算子范数是 \(c\)。
若两列 Fourier 支持铺满长度 \(c\)，(10.33) 的首项
\(dM_1^3N_1/c^3=dc\) 已没有节省。
因此实际需要的是：证明原联合权可支付地分解，并把其完成后的质量集中在允许的短 Fourier 区间，同时支付 \((a,b,c)>1\) 的频率层。原 Möbius 值不会因母窗光滑而自动获得这种 Fourier 集中。

本轮没有证明这两个关键条件，故没有宣称非交换放大已经控制原交叉 gcd 配对。但已把停止条件从“模数为合数”收紧到可核对的真实 Fourier 支撑和联合权成本。

## 9. 有限证书及其边界

配套 spectral_round10_certificate.py 和 JSON 核对本轮新增而易错的步骤：

- 全非零行 Parseval 的 \(p^{-2}\) 归一化、零行扣除、按差 \(j-k\) 合并的自相关式；
- 在真实整数列上验证内容反演、\(\ell_1\ell_2q\mid\delta\)、行变换及频率 gcd 反演；
- 用真素数标签和实际 Möbius 值，包括非互素物理分母，对 Gaussian 母幅度独立比较直接格和与同一个内容层共同序列；
- 同时比较对原 \(\tau=N/X\) 的普通母幅度导数，以及全部非零行平方和。

Gaussian 仅为可解析计算的变换回归，不替代本稿紧支撑证明。有限证书不证明大筛、原谱界或 Goldbach，也没有重新运行旧轮证书。

本次运行全部 PASS。整数部分含 4,584 组真实列对、97,568 次内容指标检查、
19,316 次频率 gcd 检查；有理参数部分检查 2,856 个非平衡尺度点。
Gaussian 回归使用标签 5、7 的实际 Möbius 系数、25 对物理分母，
包含非互素分母 gcd 为 2 的层及实际内容 \((2,2)\) 层。
以同一组 2,401 个共同整数频率重建 3 个素数模数下的 1,001 个行值；
72 位精度下，最大行误差约 \(5.99\times10^{-70}\)，
原 \(\tau\) 导数误差约 \(1.17\times10^{-69}\)，
非零行 \(H^1\) 能量误差约 \(1.36\times10^{-70}\)。
零行约 \(10^{-7}\)，被完整保留并准确扣除，没有凭数值“小”而设为零。

## 10. 本轮停止线

**已恢复：** 真实物理分母 gcd 的全部层；两个实际列内容的精确层；实际频率 gcd 的反演和行置换；基础母幅度及其固定中心参数导数；全部非零行的正二次型。

**仍需真实输入：**

1. 最终 \(W_\alpha\) 的完整来源链、另外的中心化母式项和外部中心相位分配。
2. 原行权的 \(\mathfrak A_{4X}(\mu)\)，以及 gcd 层需要的
   \(\mathfrak A_{4X\ell}(\mu_\ell)\)。原高谱减项的额外收益尚未利用。
3. 配对后的原交叉 gcd、内容/行列式联合硬掩码。任意删去配对可能移去负贡献，不能由未掩码全平方直接上界其正部。
4. 全部 \(\delta\) 及各原子块的累计费用。当前逐层 \(X^{o(1)}\) 除数损失不能写成免费独立 \(\nu_\delta\)。

本轮给出了可继续审核的真实全行能量桥和两个实际算术层的范数映射，未将它们转记为原 \(\mathcal V\) 已获所需上界。
