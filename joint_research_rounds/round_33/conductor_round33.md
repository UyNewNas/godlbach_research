# R33 导子线：原不平衡模数上的 CRT 条件均值分解与短频带停止

日期：2026-12-08，Asia/Shanghai。继承 R32；强哥德巴赫 **NOT_PROVED**。本稿的新结论是原核的三个低导子扇区和非单位分子频率的明确上界，并继续把实际方向上的短频率平均推进到可核算的停止点。它没有把随机采样的集中误当原均值的抵消。

## 1. 原对象、量词和费用

沿用冻结的 R26.C2、R30.C1、R32.C1。写
\[
x=2N/3,\quad p\asymp x^\pi,\quad r\asymp x^\rho,\quad c=pr,
\]
其中 p、r 是不同真素数，
\[
\pi\in(.18,.20],\quad \rho\in(.33,.35],\quad
\Gamma=\pi+\rho,\quad
u\in(.28,.285],\quad v\in(.29,.295],\quad b_*=u+v.
\tag{33.C1}
\]
注意原模数因子是不平衡的，不是 \(p,r\asymp\sqrt c\)。
原两列是彼此不交的真素数窗
\(\mathcal A\subset[A_0,2A_0]\)、\(\mathcal B\subset[B_0,2B_0]\)，
\(A_0\asymp x^u,B_0\asymp x^v\)，基数为 a、b。所有列元素为 c 的单位；任意额外删点可以零延拓到这些完整窗。固定浅因子为1的实际分支中，
\[
K_{c,h}(s,t)=e_c(-Nh\,\bar s\bar t).
\tag{33.C2}
\]
更一般固定 \(D_0\in U_c\) 只把分子换成 \(-Nh\overline{D_0}\)，以下单位性论证不变。其它浅因子模数、完整来源和截断误差不由本稿覆盖。

允许原方向 \(\alpha_{c,h,s},\beta_{c,h,t}\) 同时依赖 c、h，逐项模不超过1。考虑一个已有分离分支、有限多项式 Fourier 截断
\[
0<|h|\le K,\quad K\le x^{C_0},\qquad
|\lambda_{c,h}|\le C/|h|.
\tag{33.C3}
\]
常数 \(C,C_0\) 固定。此前未支付的分离、重组等费用仍记作 \(x^{\omega+o(1)}\)，\(\omega\ge0\)。\(\sum|\lambda_{c,h}|=O(\log x)\)。若实际权需要更大的范数或不是 (33.C3)，必须另付，不能默许本稿接管。

本稿中的 \(x^\theta\) 都是所声明局部和的幂次上界；没有据此给出新数值预算常数。旧目标 \(0.000191335Q_N\) 仍未证，R25 的 \(0.00000401Q_N\) 只计一次。

## 2. 精确 CRT 分解：先做有限恒等式，不作概率假设

先设 \((Nh,c)=1\)，令
\[
\nu_p=-Nh\,\bar r\pmod p,\qquad
\nu_r=-Nh\,\bar p\pmod r,
\]
固定 \(D_0\) 时相应乘其逆。以 CRT 给 \(U_c\) 排列坐标，
\[
K_c=K_p\otimes K_r,\qquad
K_\ell(s,t)=e_\ell(\nu_\ell\bar s\bar t),\quad s,t\in U_\ell.
\tag{33.C4}
\]
等式来自 \(e_{pr}(z)=e_p(z\bar r)e_r(z\bar p)\)，不是把原列换成两个独立随机变量。

令 \(\mathbf1_\ell\) 为 \(U_\ell\) 上常数向量，
\[
P_\ell=\frac{J_\ell}{\ell-1},\quad
\Pi_\ell=I-P_\ell,\quad H_\ell=K_\ell+P_\ell.
\]
乘逆是 \(U_\ell\) 的置换，故 \(K_\ell\mathbf1=-\mathbf1\)，列和也为 −1。再由完整加法正交，
\[
K_\ell K_\ell^*=\ell I-J_\ell,\qquad
H_\ell\mathbf1=H_\ell^*\mathbf1=0,\qquad
H_\ell H_\ell^*=\ell\Pi_\ell.
\tag{33.C5}
\]
因此 \(\|H_\ell\|=\sqrt\ell\)（原 \(\ell\) 为奇素数）。于是
\[
\boxed{K_c=
H_p\otimes H_r-H_p\otimes P_r-P_p\otimes H_r+P_p\otimes P_r.}
\tag{33.C6}
\]
这是有限乘积空间的条件均值/ANOVA 分解。乘法字符的语言中，第一项同时非主，属于完整导子 pr；另外三项的字符导子整除 p、r、1。该解释不把字符分解本身视作抵消定理。

## 3. 原窗限制后的低导子扇区可单独付清

对整数窗 \(\mathcal I\subset U_c\) 定义
\[
\rho_{\mathcal I,\ell}
=\max_{z\in U_\ell}\#\{n\in\mathcal I:n\equiv z\pmod\ell\}.
\]
若其所在实区间直径为 \(L_{\mathcal I}\)，则
\(\rho_{\mathcal I,\ell}\le1+\lfloor L_{\mathcal I}/\ell\rfloor\)。
从 \(\ell\) 坐标复制到原窗的矩阵 \(R_{\mathcal I,\ell}\) 满足
\(\|R_{\mathcal I,\ell}\|^2=\rho_{\mathcal I,\ell}\)，这是其 Gram 对角恒等式。

将 (33.C6) 限制回原 \(\mathcal A\times\mathcal B\)，记
\[
K^{\mathrm{prim}}_{\mathcal A,\mathcal B}
=P_{\mathcal A}(H_p\otimes H_r)P_{\mathcal B}^*.
\]
这里 \(P_{\mathcal A}\) 是坐标选择，与平均投影 \(P_\ell\) 不同。因为 \(P_r\) 的每个元素等于 \(1/(r-1)\)，
\[
\|P_{\mathcal A}(H_p\otimes P_r)P_{\mathcal B}^*\|
\le \frac{\sqrt p}{r-1}
 \sqrt{\rho_{\mathcal A,p}\rho_{\mathcal B,p}}.
\tag{33.C7}
\]
交换 p、r 得另一式；常数扇区范数准确为
\(\sqrt{ab}/((p-1)(r-1))\)。因此
\[
\boxed{
\|K_{\mathcal A,\mathcal B}-K^{\mathrm{prim}}_{\mathcal A,\mathcal B}\|
\le
\frac{\sqrt p\,\sqrt{\rho_{\mathcal A,p}\rho_{\mathcal B,p}}}{r-1}
+
\frac{\sqrt r\,\sqrt{\rho_{\mathcal A,r}\rho_{\mathcal B,r}}}{p-1}
+
\frac{\sqrt{ab}}{(p-1)(r-1)}.}
\tag{33.C8}
\]
这对所有原复方向一致，允许方向依赖 c、h，也允许原素数窗内删点。

原尺度有 \(p\ll A_0,B_0\ll r\)，所以 r 上没有重复，p 上的重复度至多 \(O(A_0/p)\)、\(O(B_0/p)\)。原方向范数积至多 \(x^{b_*/2+o(1)}\)，模数对个数至多 \(x^{\pi+\rho+o(1)}\)。对 (33.C3) 求和，三项总价依次为
\[
x^{b_*+\pi/2+o(1)}\le x^{.68+o(1)},\qquad
x^{b_*/2+3\rho/2+o(1)}\le x^{.815+o(1)},\qquad
x^{b_*+o(1)}\le x^{.58+o(1)}.
\tag{33.C9}
\]
再乘未付 \(x^\omega\)。所以这三个局部扇区在 \(\omega<.185\) 时有严格的 \(o(x)\) 余量。此前并未完成全源重组，因此不能由这个充分余量倒推实际 \(\omega<.185\) 已证明。

## 4. 非单位分子：不用假设所有 h 都是单位

若 \((N,pr)=1\)，\((Nh,pr)>1\) 等价于 p 或 r 整除 h。直接用原双线性和的绝对值上界 \(ab\) 即可：
\[
\sum_{\substack{1\le |h|\le K\\p\mid h}}\frac1{|h|}
\ll \frac{\log(2K)}p,\qquad
\sum_{\substack{1\le |h|\le K\\r\mid h}}\frac1{|h|}
\ll \frac{\log(2K)}r.
\tag{33.C10}
\]
于是所有这种非单位频率的局部总价
\[
\boxed{\ll x^{\rho+b_*+o(1)}+x^{\pi+b_*+o(1)}
\ll x^{.93+o(1)}.}
\tag{33.C11}
\]
这里没有对不适用的非单位分子使用 (33.C5)。

若 p 或 r 整除固定的 N，给它们单独计价。因为 \(N\asymp x\)，在每个固定正幂素数窗中整除 N 的素数只有 \(O(1)\) 个；对剩余素数因子求和、再用全 h 调和和，仍是 (33.C11) 的两个费用。该界逐 N 成立，不诉诸平均 N。两类可用并集上界，不需要不交分解；没有双计为数值预算的步骤。

所以在声明分支与 (33.C3) 内，
\[
\begin{aligned}
\mathcal S={}&
\sum_{\substack{p,r;\ (N,pr)=1\\0<|h|\le K;\ (h,pr)=1}}
\lambda_{pr,h}\,\alpha_{pr,h}^*
K^{\mathrm{prim}}_{pr,h}\beta_{pr,h}\\
&+O(x^{.93+\omega+o(1)}+x^{.815+\omega+o(1)}).
\end{aligned}
\tag{33.C12}
\]
若 \(\omega<.07\)，所列误差有严格幂节省。式中留下的核心具有原同一个 N、原分子 −Nh、原方向和原权。

**边界：** 这是局部分离 Fourier 分支的压缩等式。它没有控制完整原误差来源、其它浅因子、截断的 Fejér 误差，也没有证明留下的有符号和小；不能将这些局部项登记成新的完整 \(Q_N\) 数值价格。

## 5. 条件均值分解为什么不会自动消去核心

### 5.1 原输入几乎完全落在双非主子空间

将原 \(\alpha\) 零延拓成 \(U_p\times U_r\) 上的向量 \(\widetilde\alpha\)。由于
\[
I-\Pi_p\otimes\Pi_r
=P_p\otimes I+I\otimes P_r-P_p\otimes P_r
\preceq P_p\otimes I+I\otimes P_r,
\]
复制计数与 Cauchy–Schwarz 给
\[
\| (I-\Pi_p\otimes\Pi_r)\widetilde\alpha\|_2^2
\le
\left(\frac{\rho_{\mathcal A,r}}{p-1}
+\frac{\rho_{\mathcal A,p}}{r-1}\right)\|\alpha\|_2^2.
\tag{33.C13}
\]
原窗中右侧系数
\(O(x^{-\pi}+x^{u-\Gamma})=o(1)\)，B 同理。
因此
\[
\|(\Pi_p\otimes\Pi_r)\widetilde\alpha\|_2^2
\ge (1-o(1))\|\alpha\|_2^2.
\tag{33.C14}
\]
低导子分量小并不意味着实际方向在剩余子空间中小。它实际上几乎全部保留在那里。

### 5.2 解耦文献的前提与一个明确反模型

de la Peña–Montgomery-Smith 的多元 U-statistics 解耦定理 [S2] 从一列独立随机变量及其独立副本出发；它不把某个确定整数的两枚 CRT 余数变成独立变量。若先随机采样原行列，估计器仍以原双线性和为均值，回到 R32.C21 的未付均值。

“两个坐标分别均匀 + 核对每个坐标均值为零”本身也不够。取偶数 d，两个坐标空间均为 \(\{1,\ldots,d\}\)，设 \(f\) 为各一半的 ±1 函数，
\[
L_1(a,b)=f(a)f(b),\qquad L_2(c,d')=f(c)f(d').
\]
两核的每行、每列平均都为零。让行向量由 \((a,a)\) 均匀取、列向量由 \((b,b)\) 均匀取，两侧各坐标边际均匀，但
\[
L_1(a,b)L_2(a,b)=1
\]
恒成立。这是通用乘积空间的逻辑反例，不是对原素数窗、原核或 Goldbach 的反例。

**停止 C33-DECOUPLE：** 没有原 CRT 联合分布/带符号混合估计时，不将边际控制或概率解耦定理移接为 (33.C12) 的抵消。

## 6. 再保留 h 平均：准确 Parseval 及短带费用

本节有明确的额外边界：先给予 h 独立的系数 \(\alpha_{c,s},\beta_{c,t}\)，以及固定 c；它允许 c 依赖。实际原权若有端点 \(e(hX/(cm))\)、h 依赖掩码或方向，需要另证明分离及其费用，本节不自动覆盖。

这个限制不可省略：固定一个原行 \(s_0\)，令 \(\alpha_s=1_{s=s_0}\)，并人为选取
\(\beta_{h,t}=e_c(Nh\,\overline{s_0t})\)。则每个 h 都有 \(S_{c,h}=b\)，而每个固定 h 的方向范数积只有 \(\sqrt b\)，积残基重数为1。把这些随 h 改变的权塞入 (33.C16) 会错误地得到 \(b^2\le b\)。此例只反驳“任意 h 依赖权也自动满足 Parseval 平均”的接法，不声称它是实际原方向。

因为 A、B 是不交真素数窗，每个整数积 \(m=st\) 只有一个有序表示。令
\[
f_c(z)=\sum_{\substack{s\in\mathcal A,t\in\mathcal B\\st\equiv z\ (c)}}
\overline{\alpha_{c,s}}\beta_{c,t},\qquad z\in U_c,
\]
并令 \(D_c\) 为一个余数类中实际积的最大个数。整数积处于
\([A_0B_0,4A_0B_0]\)，故
\[
D_c\le1+\left\lfloor\frac{3A_0B_0}{c}\right\rfloor,\qquad
\sum_z|f_c(z)|^2\le D_c\|\alpha_c\|^2\|\beta_c\|^2.
\tag{33.C15}
\]
这是利用真素数不同窗的唯一分解；任意合数标签可能有额外除子重数，不能保留同一常数。

若 \((N,c)=1\)，映射 \(z\mapsto-N\bar z\) 在 \(U_c\) 上一一，因而
\[
\frac1c\sum_{h\bmod c}
\left|\sum_z f_c(z)e_c(-Nh\bar z)\right|^2
=\sum_z|f_c(z)|^2.
\tag{33.C16}
\]
对任意 H 个连续整数频率，Montgomery–Vaughan 大筛的对偶形式 [S1, Theorem 1, §2 Lemma 1] 给
\[
\sum_{h\in I_H}|S_{c,h}|^2
\le(H+c)\sum_z|f_c(z)|^2,
\tag{33.C17}
\]
因为不同频率点 \(-N\bar z/c\) 的圆距离至少 \(1/c\)。实际若点数仅1，则直接得更强 H 项；无需定义最小间距。在本稿公共分母 c 的特殊情形，还可完全不借外部大筛：把 H 个连续整数分成若干完整 c 周期和最后一个不足 c 的段，后者的非负平方和至多一个完整周期；由 (33.C16) 即得 \(\lceil H/c\rceil c\sum|f_c|^2\le(H+c)\sum|f_c|^2\)。因此此处本轮局部上界有自足的有限证明。

所以对 \(h\asymp H\) 的 \(O(1/H)\) 权，Cauchy–Schwarz 给
\[
\sum_{h\in I_H}|\lambda_{c,h}|\,|S_{c,h}|
\ll \|\alpha_c\|\|\beta_c\|
       \sqrt{D_c(1+c/H)}.
\tag{33.C18}
\]
完整 h 周期的均方对归一化方向只需 \(D_c^{1/2}\)，上角为 \(x^{.015+o(1)}\)。但这不是固定 h 的界，也不是对原短 h 带的同等控制。

取 \(H=x^z\)，原范围 \(b_*>\Gamma\)、\(H\ll c\) 下，(33.C18) 给模数总价
\[
x^{\Gamma+b_*-z/2+o(1)}.
\tag{33.C19}
\]
原端点的关键频带是 R26 已定位的
\[
H_0=A_0B_0c/x,\qquad z_0=b_*+\Gamma-1.
\]
代入：
\[
\boxed{\text{关键带现成上界指数 }
\frac{1+b_*+\Gamma}{2}>1,\quad
\text{上角 }1.065.}
\tag{33.C20}
\]
要使这一具体界给 \(o(x)\)，即使 \(\omega=0\) 也需
\(z>2(b_*+\Gamma-1)=2z_0\)，相当于比原关键带长一个幂。原 \(z_0\) 不能凭空增加。若加 \(\omega\)，门槛另加 \(2\omega\)。

**停止 C33-HSHORT：** (33.C20) 说明这个上界无法保证目标，不是实际和的下界；而真实 h 依赖权的准入比本节有利模型还未付清。不能以完整周期平均为依据选择“好的 h”替换原 h 和。

## 7. 实际继续尝试的有限矩入口

(33.C16) 还给准确的平均与例外值接口。设归一化方向、\(\sigma>0\)，则
\[
\#\{h\bmod c:|S_{c,h}|>\sigma\}
\le cD_c/\sigma^2.
\tag{33.C21}
\]
上角 \(\sigma=x^{.16-\omega-\delta}\) 时，例外比例
\(\ll x^{-.29+2\omega+2\delta+o(1)}\)。这是显著的小比例，不能排除实际短频带完全坐落在例外中；它的允许例外数主幂 .26，与原短带 .13 比较，仍可能容纳整个短带。

因此本轮保留的最精确重开命题是：
在不改变 (33.C12) 的全部原权前提下，针对实际集合
\[
\mathcal H_{c}=\{-Nh\bmod c: h\asymp H_0\}
\]
证明实际加权平方能量的改进，或给直接的带符号跨 c、h 抵消。明确一种足够的平方能量门：在固定原指数盒、\(H\asymp H_0\) 上，保留真实 h 依赖方向并令
\[
\mathcal E_{\rm band}:=
\sum_{\substack{p,r\\(N,pr)=1}}\frac1H
\sum_{\substack{h\asymp H\\(h,pr)=1}}
|\alpha_{pr,h}^*K^{\mathrm{prim}}_{pr,h}\beta_{pr,h}|^2
\ll x^{2-\Gamma-2\omega-\eta},\quad \eta>0.
\tag{33.C22}
\]
外层和 h 平均的 Cauchy–Schwarz 会把该带幅度压到
\(x^{1-\omega-\eta/2+o(1)}\)，再乘重组费仍有节省。与 h 独立有利模型在上角的平方主控 \(x^{1.58}\) 比较，(33.C22) 要求省超过 \(.13+2\omega\) 的平方能量幂；开方后的幅度节省才是 \(.065+\omega\)。没有混用这两个费用。
仅把这个目标写出来仍是候选接口；本稿没有证明新相交或平方能量估计，且关键一带的闭合也不能独自替代全 h、全浅因子与全来源。

低导子剥离属于已证局部数学增量，原十阶中心矩
\[
\sum_q\operatorname{tr}(K_qK_q^*-bI)^{10}
\ll x^{\Gamma+6u+5v+\varepsilon}
\]
仍开放。不能对新的 \(K^{\mathrm{prim}}\) 无声沿用原恒模中心矩恒等式；若改用它，必须重做 Gram、对角和费用。

## 8. 停止表与证据级别

| 节点 | 本轮结论 | 停止信号 / 重开条件 |
|---|---|---|
| C33-CRT | 原核四扇区恒等式 | 已闭合有限身份，不重复研究身份本身 |
| C33-LOW | 原不平衡窗低导子总费最高 .815+\omega | 全源接入仍需原 \omega、浅因子、截断费用 |
| C33-NONUNIT | h 非单位及模数因子整除 N 的局部分支费最高 .93+\omega | 必须保留 (33.C3) 与多项式截断 |
| C33-INPUT | 原方向在双非主子空间保留 1−o(1) 的平方范数 | 低阶条件均值消失不给高阶抵消 |
| C33-DECOUPLE | 边际均匀/坐标中心化不足，独立样本解耦不直接准入 | 原 CRT 联合带符号控制 |
| C33-HSHORT | h 独立的有利模型关键带费用 1.065，仍超目标 | 新大值集相交、原端点结构或跨模数抵消 |
| C33-CORE | 原完整导子实际方向和、十阶矩、完整 Goldbach 源开放 | 非循环的算术估计及全部费用 |

本稿有限证书只检查 CRT、条件均值投影、圆分环中的准确身份、Parseval、整除频率计数和有理指数；它不是无穷渐近证明、外部大筛证明或 Lean 内核验证。数学一般性由上文推导及明确外部输入支持。

## 原始文献与本轮准入

- **[S1] H. L. Montgomery, R. C. Vaughan, The large sieve**, Mathematika 20 (1973), 119–134，DOI 10.1112/S0025579300004708。作者存档全文：https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf 。核读 Theorem 1、§2 的 duality Lemma 1 及主证明。网页上传/索引日期不当作论文年。准入的是精确间距 \(1/c\) 与 H 连续整数频带的确定性上界，不是原端点变相位后的未经核实间距。
- **[S2] V. H. de la Peña, S. J. Montgomery-Smith, Decoupling Inequalities for the Tail Probabilities of Multivariate U-statistics**，作者存档全文：https://stephenmontgomerysmith.github.io/preprints/decouple_multivariate.pdf 。核读 Theorem 1 的独立随机变量/独立副本假设与 §§3–5 解耦证明；不把它当确定 CRT 余数独立性的供应者。
- **[S3] J. Bourgain, M. Z. Garaev, Kloosterman sums in residue rings**, Acta Arithmetica 164 (2014), 43–64，DOI 10.4064/aa164-1-4，https://www.impan.pl/shop/en/publication/transaction/download/product/83636 。本轮重查 Theorems 1–3 后与 R26/R29 去重：原倒数能量的非对角项仍在，未重复登记为新进展。

负面/修正检索同时查询上述工具的 correction/erratum、原倒数双线性界及近期 Goldbach 声明。本轮未检出改变 [S1]、[S2] 所用声明的原作者修订；这是检索覆盖记录，不是对全部文献的无误认证。最新 Goldbach 与仓库刷新另见总来源卡。

