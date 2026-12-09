# R36 谱线：用行三次偏差支付更小平方尾，并证明本矩方法的停止界

日期：2026-12-09，Asia/Shanghai。接续固定提交 `9802c0750a999fc4865bd2b3ed5a9f4c0fe0cbed` 的联合 R35，前轮冻结。**本轮没有完成强哥德巴赫猜想的无条件证明。**

## 0. 本轮可复核的增量

在 R32–R35 已明确的 canonical matching 基本块、共同非退化窗口 ND 和固定时间 \(\tau_*\) 内，本轮保持真素数标签、原 \(F,Q,Z,\nu\)、原近 \(\delta\) 四硬窗以及原坏行 \(E\) 不变。新增的是一个**无条件的行三次偏差估计**：对单侧正平方删量的第 \(K\) 层主控 \(\mathcal R_{K,i}\)，有

\[
\boxed{
\frac{1}{B_i^3}\sum_{r\in(\mathbb Z/p\mathbb Z)^\times}
|\mathcal R_{K,i}(r)-\overline{\mathcal R}_{K,i}|^3
\ll_\epsilon
\bigl(X^{15/32}K^{-3/2}+X^{9/40}\bigr)X^\epsilon .
}
\tag{36.1}
\]

这里 \(p\asymp X^{13/20}\) 是每个原素数模数；对任意固定 \(\beta>17/120\)，估计在**全部有效** \(K\ge X^\beta\)、\(K\ll\sqrt{M_i}\) 上一致。由它推出原正事件

\[
\boxed{
|\mathcal B_{>X^\beta}(p)|
\ll_\epsilon
\bigl(X^{15/32-3\beta/2}+X^{9/40}\bigr)X^\epsilon .
}
\tag{36.2}
\]

这次保留了中间整数 \(m\) 的六次矩，并把 Fourier 逆变换的目标由行 \(\ell^2\) 改为行 \(\ell^3\)。跨领域输入是有限阿贝尔群上的 Hausdorff–Young 不等式；不是重用 R35 的八／八／四分配后更换记号。

对原坏高行输出 \(E_Z=E\cap\mathcal B_{>Z}\)，原主侧仍为全部 \(I_Y\)。两种明确权衡如下；不能把第一行的更小截点和第二行的更低费用同时领取。

| 选取 | 新下截点 \(Z=X^\beta\) | 每模数异常行数幂 | 原四硬窗配对总价幂 | 相对 \(8/5\) 余量 |
|---|---:|---:|---:|---:|
| 尽量扩大本轮已付范围 | \(\beta=3/20\) | \(39/160\) | \(51/32\) | \(1/160\) |
| 保持 R35 的总价 | \(\beta=61/400\) | \(6/25\) | \(159/100\) | \(1/100\) |

两项总价都带原 \(V_\nu^2 X^\epsilon\)，都包含同一已准入恒等部分的 \(X^{763/480}\) 费用。R35 的下截点是 \(41/200\)，故两个选择都严格扩大同一原坏输出的已付子集。

此外，§7 证明了一个限定范围明确的方法停止定理：仅用当前全字符单因子偶次矩包络、其插值、Hölder 和 Hausdorff–Young，任意重分配固定整数矩都不能在 \(\beta\le7/48\) 时取得所需严格幂余量。这个限制不否定原算术命题；它指出下一步必须供应什么新信息。

## 1. 固定对象、量词及原义务

两侧 \(i=1,2\) 的尺度为

\[
T_i\asymp X^{7/40},\quad M_i\asymp X^{1/2},\quad
B_i=T_iM_i\asymp X^{27/40},
\]
\[
H_i\asymp X^{13/40},\quad p\asymp X^{13/20},\quad
L_i=p/H_i\asymp X^{13/40}.
\tag{36.3}
\]

\(H_i\) 为物理尺度，\(L_i\) 为 Poisson 频率尺度。隐常数可依赖固定窗口、ND 下界、\(\epsilon\) 以及固定 \(\beta\)；不依赖 \(p,r,K,X\)。下文每个“充分大 \(X\)”可依赖这些固定参数。不是对几乎所有模数的陈述。

真实原子仍为

\[
z_{i,d,n,h}(\tau)=\Lambda(d)\mu(n)\rho_i(d/T_i)
\eta_i(n/M_i)\widehat F_i(h/p;dn,\tau).
\]

canonical 预匹配仅要求两侧 \(h_i/(d_in_i)\equiv r\ne0\pmod p\)，没有提前加近 \(\delta\) 删除。记完整正质量 \(W_p\asymp B_1B_2\)，\(n_0=p-1\)，原匹配行的 \(C^1\) 包络为 \(M_r\)，则

\[
F_r=\frac{W_p}{n_0^2}+\left(1-\frac2{n_0}\right)M_r,
\qquad \sum_rM_r=W_p,
\]
\[
Z_p=\sum_rF_r^{-1},\quad g_r=F_r^{-1/2},\quad
Q_p=I-g_pg_p^*/Z_p.
\tag{36.4}
\]

原权 \(\varpi_p=\nu(p)/(X\sqrt p)\)、\(V_\nu=\sup_p|\varpi_p|\) 不被设为 1。真实匹配原子向量为 \(\varpi_pQ_pe_rb_\alpha/\sqrt{F_r}\)。尾／主两侧子源的逐行 \(C^1\) 正包络均不超过固定 \(\mathcal K F_r\)，canonical 对象可取 \(\mathcal K\le4\)。某些原块若 \(Q=I\)，其低模项为零。

原 \(Z_0=X^{1/400}\)、好行 \(G\)、高行 \(I_Y=\{F>X^{1/5}\}\) 及坏高行 \(E=I_Y\setminus G\) 均沿用。\(G\) 在固定 \(\tau_*\) 由两侧正大平方删量 \(R_{>Z_0,i}\le U_i(\tau_*)/4\) 定义；ND 给 \(U_i(\tau_*)\asymp B_i\)。所有新选择器也在该同一时间固定，不对移动掩码求导。

正平方删量通过移除正和中的 \(\mu(n)^2\)，再加入 \(\ell^2\mid n\) 构成。它只用来选择行。**实际 \(\mu(n)\) 尾没有加上平方整除条件**；否则该实际尾会为零，不能当作本轮支付。

## 2. 正主控及准确的中心 Fourier 系数

对 \(\ell\in(K,2K]\) 的每个有效层，同一原正删量满足

\[
R_{K,i}(r)\le C_0\mathcal R_{K,i}(r),
\]
\[
\mathcal R_{K,i}(r)=H_i
\sum_{\substack{d\asymp T_i\\d\text{ 为素数}}}\log d
\sum_{\substack{K<\ell\le2K\\\ell\text{ 为素数}}}
\sum_{1\le m\le U_K}
\sum_{\substack{h\in\mathbb Z,\ p\nmid h\\
h\equiv rd\ell^2m\ (p)}}(1+|h|/L_i)^{-A},
\qquad U_K=\lfloor C_1M_i/K^2\rfloor.
\tag{36.5}
\]

固定 \(C_0,C_1,A\) 来自原光滑窗口，取 \(A\) 足够大。这个主控先支配真实多变量 Poisson 权，才分离变量；不声称原 \(\widehat F_i\) 自身可分离。有效层有 \(K\ll\sqrt{M_i}\)，\(U_K=0\) 的层为零；其余 \(d,\ell,m\) 全是模 \(p\) 单位。

以下暂省 \(i\)。令 \(G_p=(\mathbb Z/p\mathbb Z)^\times\)，全部乘法字符的平均为
\(\mathbb E_\chi=(p-1)^{-1}\sum_{\chi\bmod p}\)。定义

\[
D(\chi)=\sum_{d\asymp T,\ d\text{ 素}}\log d\,\chi(d),\quad
P_K(\chi)=\sum_{K<\ell\le2K,\ \ell\text{ 素}}\chi(\ell^2),
\]
\[
M_K(\chi)=\sum_{m\le U_K}\chi(m),\qquad
B_h(\chi)=\sum_{h\in\mathbb Z,\ p\nmid h}(1+|h|/L)^{-A}\chi(h).
\]

采用 \(\widehat f(\chi)=\sum_r f(r)\overline{\chi(r)}\) 和
\(f(r)=\mathbb E_\chi\widehat f(\chi)\chi(r)\)。由于 \(r=h/(d\ell^2m)\)，从 (36.5) 直接得到

\[
\widehat{\mathcal R_K}(\chi)
=H D(\chi)P_K(\chi)M_K(\chi)\overline{B_h(\chi)}.
\tag{36.6}
\]

所有权为实数，故此处共轭准确。均值和中心函数为

\[
\overline{\mathcal R_K}=\frac{\widehat{\mathcal R_K}(\chi_0)}{p-1}
\ll\frac{HTKU_KL}{p}\ll\frac BK,
\qquad f_K=\mathcal R_K-\overline{\mathcal R_K}.
\tag{36.7}
\]

因此 \(\widehat f_K(\chi_0)=0\)；对非主字符，系数仍精确为 (36.6)。后文扩大为全字符矩发生在上界中，没有把中心化替换成未减主字符的行量。

## 3. 新加入的六次矩与全部高层的统一有效性

### 引理 36.1：初区间六次矩

若 \(U^3<p\)，则

\[
\mathbb E_\chi\left|\sum_{m\le U}\chi(m)\right|^6
\ll_\epsilon U^3X^\epsilon .
\tag{36.8}
\]

**证明。** 收集有序三积 \(a=m_1m_2m_3\)，系数为 \(c(a)\)。有 \(a\le U^3<p\)、\(c(a)\le\tau_3(a)\ll_\epsilon X^\epsilon\)、\(\sum_ac(a)=U^3\)。字符正交要求 \(a\equiv b\pmod p\)，由于二者均在 \([1,p-1]\)，就是 \(a=b\)。故六次矩等于 \(\sum_ac(a)^2\)，受 \((\max c)\sum c\) 控制。此为全部字符矩，包含主字符；没有使用 GRH。证毕。

若固定 \(\beta>17/120\)，对 \(K\ge X^\beta\) 有

\[
U_K^3\ll X^{3/2-6\beta}=o(X^{13/20})=o(p).
\tag{36.9}
\]

于是从最小层直到 \(K\ll\sqrt M\) 的全部有效层统一满足 (36.8)。上端 \(U_K=O(1)\) 没有新的例外；\(U_K=0\) 已是空层。固定窗口常数由严格指数差吸收。这里没有把 \(U_K\) 当作一个从 \(X\) 独立变化的额外参数。

### 引理 36.2：同一对象的其它三个矩

沿用 R35 的两个包含模绕回的八次矩以及 R34 的完整 Schwartz 四次矩：

\[
\mathbb E_\chi|D|^8\ll_\epsilon(T^4+T^8/p)X^\epsilon,
\quad
\mathbb E_\chi|P_K|^8\ll K^4+K^8/p,
\quad
\mathbb E_\chi|B_h|^4\ll_\epsilon L^2X^\epsilon.
\tag{36.10}
\]

为使本轮可独立阅读，证明要点如下。真素数四积 \(a\) 的有序分解数至多 \(4!\)，\(D\) 权另带固定次对数；同余类在积长区间中最多有 \(1+O(T^4/p)\) 个整数。对平方标签，先收集未平方的四积 \(a\)，条件 \(a^2\equiv b^2\pmod p\) 精确分为 \(b\equiv a\) 和 \(b\equiv-a\)。两支都计入，从而出现 \(K^8/p\)。不能删除这些绕回项。

对 \(h\)，初区间正整数的四次能量由二积系数 \(\tau_2(a)\) 给出
\(J_p(V)\ll_\epsilon V^{2+\epsilon}+V^{4+\epsilon}/p\)。对正、负 \(h\) 分别按 \(|h|\asymp2^jL\) 分层，在字符 \(L^4\) 中用 Minkowski，再乘 \((1+2^j)^{-A}\)。因 \(L\asymp\sqrt p\)，得到第三式。取 \(A\) 大于固定收敛门槛，全部 \(|h|\ge p\) 的频率尾同时包含，没有截断残差。相应 \(\epsilon\) 可预先缩小以支付各层及对数费用。

## 4. Hausdorff–Young 的归一化及新行三次偏差

### 引理 36.3：本稿的有限群逆变换规范

对任意有限阿贝尔群 \(G\)，令行侧使用计数测度，字符侧使用概率测度 \(|G|^{-1}\sum_\chi\)。对
\(\mathcal IA(r)=|G|^{-1}\sum_\chi A(\chi)\chi(r)\)，有

\[
\|\mathcal IA\|_{\ell^3(G)}
\le\bigl(\mathbb E_\chi|A(\chi)|^{3/2}\bigr)^{2/3}.
\tag{36.11}
\]

特别地，右侧没有额外 \(p^{1/3}\) 或 \(p^{-1/3}\)。证明可直接从
\(L^1(\mathbb E_\chi)\to\ell^\infty(G)\) 的三角不等式范数 1，以及
\(L^2(\mathbb E_\chi)\to\ell^2(G)\) 的 Parseval 范数 1，以 Riesz–Thorin 在 \(\theta=2/3\) 插值得到。

原始来源核对为 Gilbert–Rzeszotnik，*The norm of the Fourier transform on finite abelian groups*，Ann. Inst. Fourier 60(4) (2010), Theorem 2.1，DOI [10.5802/aif.2556](https://doi.org/10.5802/aif.2556)。该文采用两侧计数测度及 \(|G|^{-1/2}\) Fourier 规范；在 \((3/2,3)\) 处范数为 \(|G|^{-1/6}\)。再乘逆变换的 \(|G|^{-1/2}\)，恰得到本式的 \(|G|^{-2/3}\) 字符计数因子。实读了原 PDF 的定义、定理和插值证明，而不是只由摘要取用。

对 \(f_K\) 用 (36.11)，先保留非主系数，再为上界扩大为全部字符，给出

\[
\|f_K\|_{\ell^3}
\le H\bigl(\mathbb E_\chi1_{\chi\ne\chi_0}
|DP_KM_KB_h|^{3/2}\bigr)^{2/3}
\le H\|D\|_8\|P_K\|_8\|M_K\|_6\|B_h\|_4.
\tag{36.12}
\]

最后一步的四个 Hölder 指数分别为 \(16/3,16/3,4,8/3\)，倒数和为 1；等价地

\[
\frac18+\frac18+\frac16+\frac14=\frac23.
\]

所有四个范数都相对于同一个全部字符概率测度。没有把 \(D,P_K,M_K,B_h\) 当作独立随机变量。

由 \(T\asymp X^{7/40}\gg p^{1/4}\)，(36.8)–(36.10) 给

\[
\|D\|_8\ll Tp^{-1/8}X^\epsilon,\quad
\|P_K\|_8\ll K^{1/2}+Kp^{-1/8},
\]
\[
\|M_K\|_6\ll M^{1/2}K^{-1}X^\epsilon,
\qquad \|B_h\|_4\ll L^{1/2}X^\epsilon.
\]

除以 \(B=TM\)，再用 \(HL=p\)，得

\[
\boxed{
\frac{\|f_K\|_{\ell^3}}B
\ll_\epsilon
H^{1/2}p^{3/8}M^{-1/2}
\bigl(K^{-1/2}+p^{-1/8}\bigr)X^\epsilon
\ll_\epsilon
\bigl(X^{5/32}K^{-1/2}+X^{3/40}\bigr)X^\epsilon .
}
\tag{36.13}
\]

立方并缩分 \(\epsilon\) 就是 (36.1)。注意第二项仍然存在；它来自已计价的模绕回，不能按“已减主字符”再删除。

## 5. 两侧、全部 dyadic 层与原坏事件

固定 \(\beta\in(17/120,1/4)\)，\(Z=X^\beta\)。对原正删量定义

\[
\mathcal B_{>Z,i}(p)
=\{r:R_{>Z,i}(r,\tau_*)>U_i(\tau_*)/8\},
\qquad \mathcal B_{>Z}=\mathcal B_{>Z,1}\cup\mathcal B_{>Z,2}.
\tag{36.14}
\]

按 \(K=2^jZ\) 分层到支撑终点，最后一层可以用完整层正主控。每侧均值总和满足
\(\sum_j\overline{\mathcal R}_{K,i}\ll B_i/Z=o(B_i)\)。由 (36.13) 和行 \(\ell^3\) 的 Minkowski，

\[
\frac1{B_i}\left\|\sum_jf_{2^jZ,i}\right\|_{\ell^3}
\ll_\epsilon
\left(X^{5/32}Z^{-1/2}+X^{3/40}\log X\right)X^\epsilon.
\tag{36.15}
\]

第一项按 \(2^{-j/2}\) 求和；第二项确实要付层数 \(O(\log X)\)，吸入预分配的 \(X^\epsilon\)。如果原事件发生，则 (36.5)、\(U_i(\tau_*)\asymp B_i\) 及充分小的总均值保证
\(\sum_j f_{2^jZ,i}(r)>cB_i\)，其中 \(c>0\) 只依赖固定窗口。故三次 Chebyshev 和两侧并集给出 (36.2)。不需要每层各分配一个缩小到零的阈值。

因此定义 \(E_Z=E\cap\mathcal B_{>Z}\) 后，有

\[
|E_Z(p)|\le|\mathcal B_{>Z}(p)|
\ll_\epsilon X^{e(\beta)+\epsilon},\qquad
e(\beta)=\max\left(\frac{15}{32}-\frac{3\beta}{2},\frac9{40}\right).
\tag{36.16}
\]

降低 \(Z\) 只会增加原正删量；所以本轮 \(E_Z\) 确实包含 R35 的已付选择器。这里没有把原全部坏行的既有 \(X^{19/40+\epsilon}\) 界改写成 (36.16)。

## 6. 原 \(F,Q,Z\) 的低模费用与本轮支付边界

对固定输出行 \(I\)、输入行 \(J\) 和绝对值至多 1 的原硬窗掩码，原 \(Q\)-配对的低模部分使用

\[
\frac{\langle Q_pe_r,Q_pe_s\rangle}{\sqrt{F_rF_s}}
=\frac{\delta_{rs}}{\sqrt{F_rF_s}}
-\frac1{Z_pF_rF_s}.
\]

逐行原 \(C^1\) 包络受 \(\mathcal K F_r\) 控制，乘积求导的固定费用计为 2，因此

\[
|\text{低模硬配对}_{I\leftarrow J}|
\le 2\mathcal K^2\sum_p|\varpi_p|^2\frac{|I(p)||J(p)|}{Z_p}.
\tag{36.17}
\]

此式允许原硬掩码，不需要它正半定。它也没有新证逆权与事件的相关性，只是沿用同一 \(Z_p\) 的绝对价格。由 (36.4)，\(\sum_rF_r=W_p(1-1/n_0)\)，故 Cauchy 给 \(Z_p\gg p^2/W_p\)。取 \(I=E_Z\)、\(J=I_Y\)，使用 \(|I_Y|\le p\)、模数个数 \(O(X^{13/20})\)，得

\[
|\text{低模硬配对}_{E_Z\leftarrow I_Y}|
\ll_\epsilon\mathcal K^2V_\nu^2
X^{27/20+e(\beta)+\epsilon}.
\tag{36.18}
\]

原恒等部分依然在同一所选行上，沿用 R30 已准入的固定行选择器接口
\(V_\nu^2X^{763/480+\epsilon}\)。此接口限于 canonical / ND / 原近 \(\delta\) 真标签硬尾—主块；本轮没有重证上游接口，也没有扩张到所有来源。因此本轮该块总价为

\[
\boxed{
|\mathcal G^{T,M}_{E_Z\leftarrow I_Y,\mathrm{hard}}|
\ll_\epsilon V_\nu^2
X^{\max\{763/480,\ 27/20+e(\beta)\}+\epsilon}.
}
\tag{36.19}
\]

严格支付需要 \(e(\beta)<1/4\)，即

\[
\boxed{\beta>7/48.}
\tag{36.20}
\]

该条件强于六次矩的 \(\beta>17/120\)。取 \(\beta=3/20\)，则
\(e=39/160\)、\(27/20+e=51/32>763/480\)，严格余量 \(1/160\)。取 \(\beta=61/400\)，则 \(e=6/25\)、价格 \(159/100\)，保留旧 \(1/100\) 余量。选择最终 \(\epsilon\) 小于相应余量即可；各中间引理使用更小的 \(\epsilon\) 分配。

对任一选择，精确剩余集合满足

\[
\boxed{
E\setminus\mathcal B_{>Z}
\subseteq\bigcup_{i=1}^2
\{r:R_{Z_0<\ell\le Z,i}(r,\tau_*)>U_i(\tau_*)/8\}.
}
\tag{36.21}
\]

因为在原坏行上某一侧总删量超过 \(U_i/4\)，而该同一侧上尾不超过 \(U_i/8\)。这仍是真实的中小平方坏事件缺口，不能由本轮高尾价格取消。

## 7. 不再无限重分配矩：一个准确的方法停止定理

### 7.1 被审查的方法族

本节仅考察下列明确方法族：先对四个单因子使用全部字符的固定偶次矩、\(L^\infty\) 以及这些界的对数凸插值；再以 Hölder 合并，通过 Hausdorff–Young 得到行 \(\ell^r\) 偏差，最后用 Markov 行数界和 (36.18)。**不包括新的非主混合矩、保留字符相关性的联合估计、跨模数有符号抵消或新的算术定理。**

固定整数 \(k\ge1\) 的通用积计数给长度 \(X^\ell\) 因子

\[
\|A_\ell\|_{2k}^2\ll_\epsilon
X^{f_\ell(1/k)+\epsilon},\qquad
f_\ell(x)=\max\{\ell,2\ell-Px\},\quad P=13/20.
\tag{36.22}
\]

对 \(D,P\) 用真素数唯一分解，对 \(M\) 用固定 \(\tau_k\)，对 \(h\) 用完整 Schwartz dyadic 求和；均与 §3 的证明相同。平方 \(P\) 的正负同余分支只增固定常数。\(k=\infty\) 对应 \(x=0\)、平方 sup 价格 \(2\ell\)。这里的矩阶固定，不能随 \(X\) 增长。

四个长度指数为

\[
\ell_D=7/40,\quad \ell_P=\beta,\quad
\ell_M=1/2-2\beta,\quad \ell_h=13/40,
\qquad \sum_j\ell_j=1-\beta.
\tag{36.23}
\]

取 \(x_j=1/k_j\)，\(S=\sum_jx_j\)。当 \(1\le S<2\) 时，字符目标为 \(q=2/S\)，行目标为 \(r=2/(2-S)\)。由 \(H/B=X^{-7/20}\)，该方法给出的行数幂是

\[
e_{\rm method}=\frac{\sum_j f_{\ell_j}(x_j)-7/10}{2-S}.
\tag{36.24}
\]

若要 \(e_{\rm method}<1/4\)，必须且只需

\[
\sum_j c_{\ell_j}(x_j)<\frac65,\qquad
c_\ell(x)=f_\ell(x)+x/4
=\max\{\ell+x/4,\ 2\ell-(2/5)x\}.
\tag{36.25}
\]

插值时实际采用的指数是端点指数的凸组合，因此 (36.25) 的线性费用也只是端点费用的凸组合，不能低于各端点最小值。任意多次插值同理。

### 定理 36.4：在这个方法族内，\(\beta\le7/48\) 不能严格支付

对 \(0\le\beta\le7/48\)，任意固定整数 \(k_j\)、sup 端点及其插值，均有

\[
\sum_j c_{\ell_j}(x_j)\ge6/5.
\tag{36.26}
\]

**证明。** 若先允许连续 \(x\)，每个 \(c_\ell\) 的最小值在 \(x=\ell/P\)，等于 \((18/13)\ell\)。因此当 \(\beta\le2/15\) 时，四项总和至少 \((18/13)(1-\beta)\ge6/5\)。

只需检查 \(2/15\le\beta\le7/48\)。由于两分支分别单调，在离分支交点最近的两个倒数整数中取最小值即可；其它固定整数 \(k\) 以及 \(x=0\) 不会更优。具体为

\[
\min_{k\in\mathbb N\cup\{\infty\}}c_{7/40}(1/k)=1/4\quad(k=4),
\qquad
\min c_{13/40}(1/k)=9/20\quad(k=2).
\]

对 \(P\)，只有 \(k=4,5\) 是候选，最小值为
\(\min\{\beta+1/16,\ 2\beta-2/25\}\)，切换点 \(\beta=57/400\)。

对 \(M\)，在当前区间最优为 \(k=3\)。当 \(\beta\le17/120\) 时其费用是 \(13/15-4\beta\)；当 \(\beta\ge17/120\) 时是 \(7/12-2\beta\)。例如前段最近上侧 \(k=2\) 比 \(k=3\) 大，因为 \(\beta\ge2/15>29/240\)；后段最近下侧 \(k=4\) 比 \(k=3\) 大，因为 \(\beta\le7/48<19/120\)。由单调性涵盖全部其它整数。

四项最小费用总和准确为

| \(\beta\) 区间 | 四项各自最小费用之和 | 对目标 \(6/5\) |
|---|---:|---|
| \([2/15,17/120]\) | \(223/150-2\beta\) | 至少 \(361/300>6/5\) |
| \([17/120,57/400]\) | \(361/300\) | 严格大于 |
| \([57/400,7/48]\) | \(323/240-\beta\) | 至少 \(6/5\) |

逐因子独立最小化只放松了 \(S\) 的限制，故上述下界对允许的 Hölder/HY 分配更成立。证毕。

若 \(S<1\)，可用带一个常数因子的 Hölder 直接到字符 \(L^2\)，其行数幂为 \(\sum f-7/10\)；由 (36.26) 得至少 \(1/2-S/4>1/4\)。若 \(S=2\)，只得到行 sup；想用它排除事件需要 \(\sum f<7/10\)，也被 (36.26) 排除。\(S>2\) 不在 Hausdorff–Young 的 Banach 范数适用范围。因此这些端点和松弛分配不会遗漏一个免费改进。

在 \(\beta=7/48\) 处，\((k_D,k_P,k_M,k_h)=(4,4,3,2)\) 恰使 \(S=4/3\)、行目标 \(r=3\)、费用等于 \(6/5\)，故该方法确实只能到达行数幂 \(1/4\)，没有严格余量。这里证明的是**现有界所能推出的指数上界的限制**，不是证明实际算术矩一定饱和，更不是中小平方坏事件不可控制。

### 7.2 去掉主字符与正性也不免费改善普适 HY 常数

有限群不等式本身的常数 1 是尖锐的。对任意奇素数 \(p\)，令 \(\lambda\) 为非主二次字符，取 \(f(r)=\lambda(r)\)。它均值为零，Fourier 系数只在 \(\lambda\) 处为 \(p-1\)。所以 (36.11) 取等号。又 \(\mathcal R(r)=1+\lambda(r)\in\{0,2\}\) 非负，中心化后正是 \(f\)。因此“已去主字符”“原行量非负”两条性质本身仍不能提供额外 \(p^{-\eta}\)。

这只是普适有限群迁移的反例；没有把它冒充本稿实际素数乘积权能实现的结构。它要求下一步利用真实四因子的算术相关性，而非给同一范数工具换名。

## 8. 进一步搜索、条件输入与重开条件

本轮跨领域主机制来自有限群调和分析和插值。还回查了其紧阿贝尔群／离散阿贝尔群推广（Madiman–Xu，arXiv:1611.04692v1，后刊 JFAA 26 (2020), 37）的导言和量词范围；它作为检索对照，没有额外供应本稿所需算术节省。对 Gilbert–Rzeszotnik 题名与作者执行 correction/erratum 反向检索，没有检得改变本次所用陈述的原始修正；这是本次检索覆盖的报告，不证明没有任何勘误。

R35 的 HM12 迁移继续单列：Szabó Theorem 3 在相关 Dirichlet GRH 下供应非主初区间高矩，再经 Abel 求和供应 \(h\) 的完整高矩。它对真素数平方标签、原 \(\mu\) 或任意相关权没有同样的免费结论。本轮 (36.1)–(36.21) **完全未使用** HM12 或 GRH。外部证明公告、Shoal 归约或有限群证书也没有被纳入该无限参数输入。

| 节点 | 本轮状态 | 停止信号及准确重开条件 |
|---|---|---|
| S36-ROW-L3 | 新无条件行三次偏差 (36.1) 已给一般证明 | 必须保留概率字符测度、中心主字符剔除及完整 \(h\) 尾 |
| S36-EXPANDED-TAIL | 同一原输出下截点可取 \(3/20\)，费用 \(51/32\)；或取 \(61/400\)，费用 \(159/100\) | 二者是不同权衡；不得合并最优值 |
| S36-MOMENT-STOP | 当前单因子矩/HY 方法在 \(\beta\le7/48\) 不能严格付费 | 一个原非主混合矩的实质幂改进，或超出 (36.22) 的真实单因子算术估计 |
| S36-MID-F | 剩余 \(Z_0<\ell\le Z\) 正坏事件仍开放 | 对原 \(F^{-1}\) 与该事件的联合控制；不能替换原 \(F\) 后重做成本 |
| S36-SIGNED | 原有符号低模／跨模数相关仍开放 | 需保持 \(\Lambda,\mu\)、四硬窗、固定选择器及 Fourier/Mellin 费用的带符号估计 |
| S36-HM12 | 只继承条件接口，未计入无条件结论 | 上游供应应独立审计并标明实际假设，不按公告接通 |
| S36-SOURCE | 历史完整来源表仍开放 | 原子、预删点、原 \(F,Q,\nu\) 的同源映射闭合 |

特别地，本轮不是跨模数抵消定理。模数求和仍只用了数量上界；本轮真正改进的是每个模数一致的正坏事件行数。上游 \(F^2\) 预算、\(V_\nu\) 供应、其它 \(\delta\)、完整素数幂硬来源以及逐偶数素数对正性全部保留，没有凭本轮局部指数支付。

## 9. 精确有限证书与来源

同目录 `spectral_round36_certificate.py` 只用 Python 标准库，以整数和有理数核验：

1. Walsh 有限群的 \(L^{3/2}\to\ell^3\) 归一化及主字符删除；
2. 真素数模数上直接同余行和与乘法群卷积一致，并核验中心三次偏差的八／八／六／四矩整数幂上界；
3. 初区间六次矩的无绕回等式，以及故意越过 \(U^3<p\) 的反例；
4. 非负二次字符行的 HY 取等现象、全部价格和方法停止界的有理算术。

一般无限参数证明在本文；有限证书不证明哥德巴赫、没有把有限样本提升成素数相关定理，也没有宣称本轮 Lean 编译。脚本是 standalone，不需要导入前轮代码；JSON 绑定本稿 SHA-256。来源细节、版本、实读位置及使用限制在 `sources_round36.json`。

主要来源为 [R35 固定提交主稿](https://github.com/UyNewNas/godlbach_research/blob/9802c0750a999fc4865bd2b3ed5a9f4c0fe0cbed/joint_research_rounds/round_35/route1/spectral_round35.md)，以及 [Gilbert–Rzeszotnik 原 PDF](https://numdam.org/item/10.5802/aif.2556.pdf) 的 §1、Theorem 2.1、§§3–4。新六次矩、原事件转移、费用和方法停止定理均已在本文给出可逐步检查的证明。

