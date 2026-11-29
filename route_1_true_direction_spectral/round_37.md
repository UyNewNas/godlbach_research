# Round 37 — 以真实面积替换交叉矩阵正方盒；本原列的模指数同余

> **主攻方向 1：真实方向谱界**  
> **数学状态**：本轮建立独立可证的二维整数几何引理、Plücker 内容分解和原始列的同余约束。下述 $O(ZP)$ 是**固定行列式的物理整数候选数**，不是对真实 Möbius 权的谱抵消，更不是强哥德巴赫证明。  
> **来源**：对 Round 36 的改进，保留原始模 $p$、频率 $r$、真实物理列及全部必要整除关系。

## 1. 需要改进的旧计数

令

\[
K=X^{1/20},\quad A=X^{13/40},\quad B=X^{27/40},\quad
Q=X^{13/20},\quad P=X^{7/20},\quad AB=X,\ PQ=X.
\]

固定素数 $p\asymp Q$ 和非零输出频率 $r$，令

\[
\Lambda_{p,r}=\{(h,D)\in\mathbb Z^2:h\equiv rD\pmod p\},
\quad
B_{p,r}=\begin{pmatrix}p&r\\0&1\end{pmatrix},
\quad \det B_{p,r}=p.
\]

两组原子的物理列矩阵为 $V=B_{p,r}M$、$V'=B_{p,r}M'$，满足

\[
\det M=gk\ne0,\qquad \det M'=g'k'\ne0.
\]

交叉 Plücker 矩阵

\[
E=M^TJM',\qquad J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}
\]

满足

\[
\det E=(gk)(g'k').
\]

Round 36 使用 $|E_{ij}|\ll ZP$ 的正方盒，给出了粗界
$\#E\ll Z^2P^2\sigma_{-1}(|gg'kk'|)$。
但固定第一组列后，第二组列的四个 $E_{ij}$ 并非自由地在正方盒移动：每一列都落在指标 $|gk|$ 的对偶格中，并且其支撑是面积 $O(Z|gk|P)$ 的**薄平行四边形**。

## 2. 矩形固定行列式计数（无需外部算术假设）

**引理 37.1**：对 $U\ge V\ge1$、非零整数 $\delta$，

\[
\boxed{
\#\{M'\in M_2(\mathbb Z):
\det M'=\delta,\
|M'_{1j}|\le U,\
|M'_{2j}|\le V\ (j=1,2)\}
\ll UV\,\sigma_{-1}(|\delta|).
}
\tag{37.1}
\]

**证明**：写第二行 $(y_1,y_2)=s(v_1,v_2)$，其中
$s=\gcd(|y_1|,|y_2|)\ge1$、$\gcd(v_1,v_2)=1$。
因 $\det M'=\delta$，必有 $s\mid\delta$。对固定本原 $(v_1,v_2)$，第一行的线性丢番图方程

\[
x_1v_2-x_2v_1=\delta/s
\]

有解时全部解沿方向 $(v_1,v_2)$ 以整数步长排列。
设 $m=\max(|v_1|,|v_2|)$，在 $|x_i|\le U$ 的盒内至多 $O(1+U/m)$ 个解。

满足 $\max(|v_1|,|v_2|)=m$ 的整数本原对至多 $O(m)$ 个。由于 $m\le V/s$，固定 $s$ 的候选数为

\[
\sum_{1\le m\le V/s}O(m+U)
\ll (V/s)^2+UV/s\ll UV/s,
\]

最后一步用 $U\ge V,\ s\ge1$；若 $V/s<1$ 则该层为空。对 $s\mid|\delta|$ 求和，得证。

特别注意：证明选择**较短坐标的一整行**先做 gcd 分解，故即使盒极端细长，也不会出现遗漏的 $U\log U$ 边界损失。

## 3. 任意中心对称平行四边形的面积界

**引理 37.2**：设 $\mathcal K\subset\mathbb R^2$ 是有正面积 $S$ 的中心对称平行四边形，$\delta\ne0$。则

\[
\boxed{
\#\{(u,v)\in(\mathcal K\cap\mathbb Z^2)^2:
\det(u,v)=\delta\}
\ll S\,\sigma_{-1}(|\delta|).
}
\tag{37.2}
\]

**证明**：若 $\mathcal K\cap\mathbb Z^2$ 中没有两个线性独立向量，则左边为零。否则其相对于 $\mathbb Z^2$ 的 successive minima 为 $0<\lambda_1\le\lambda_2\le1$。Minkowski 第二定理在维数 2 给出

\[
2\le\lambda_1\lambda_2S\le4.
\tag{37.3}
\]

取达到 $\lambda_1$ 的本原整数向量 $u$，取与之独立且 $\|x\|_{\mathcal K}\le\lambda_2$ 的整数向量 $x$。将 $u$ 补成 $\det(u,v_0)=1$ 的整数基，写
$x=n u+m v_0$，取符号使 $m>0$。选择整数 $j$ 满足 $|j-n/m|\le1/2$，则

\[
v=v_0+ju=x/m+(j-n/m)u,
\quad\det(u,v)=1,\quad
\|v\|_{\mathcal K}\le\lambda_2+\lambda_1/2
\le(3/2)\lambda_2.
\tag{37.4}
\]

对任意 $y\in\mathcal K$，其基坐标为
$y=a u+bv$，其中 $a=\det(y,v)$、$b=\det(u,y)$。
中心对称平行四边形内任意两点的行列式绝对值不超过 $S/2$，因此

\[
|a|\le(3/4)\lambda_2S\le 3/\lambda_1,
\qquad
|b|\le(1/2)\lambda_1S\le 2/\lambda_2.
\]

通过整数幺模基变换，把 $\mathcal K\cap\mathbb Z^2$ 放进坐标盒

\[
|a|\le U:=3/\lambda_1,\qquad
|b|\le V:=2/\lambda_2.
\]

这里 $U\ge V\ge2$，且由 (37.3)

\[
UV=6/(\lambda_1\lambda_2)\le3S.
\]

再对该坐标盒应用引理 37.1，得到 (37.2)。

所用标准输入是 Minkowski 第二定理。可参考 [Minkowski's second theorem and successive minima](https://www.lattices.io/guides/minkowski-second-theorem)。矩阵正方盒固定行列式的精细渐近另见 Jonathan Chapman–Akshat Mudgal, [Counting 2x2 integer matrices with a given determinant](https://arxiv.org/abs/2509.20259)；本轮只需要上述初等上界，不使用该论文的精细误差项。

## 4. 实际物理列对：从 $Z^2P^2$ 改进到 $ZP$

在真实高度盒中，第二原子的每列满足

\[
|h'_i|\ll ZA,\qquad 0<D'_i\ll B.
\]

扩大到中心对称物理矩形 $\mathcal R_Z$，其面积为 $O(ZAB)=O(ZX)$。
变换 $B_{p,r}^{-1}$ 后得到中心对称平行四边形
$\mathcal K_{p,r,Z}=B_{p,r}^{-1}\mathcal R_Z$，面积为

\[
\operatorname{area}(\mathcal K_{p,r,Z})
=O(ZX/p)=O(ZP).
\tag{37.5}
\]

固定非零整数 $\delta=g'k'$，由引理 37.2：

\[
\boxed{
\#\{(v'_1,v'_2)\in(\Lambda_{p,r}\cap\mathcal R_Z)^2:
\det(v'_1,v'_2)=p\delta\}
\ll ZP\,\sigma_{-1}(|\delta|).
}
\tag{37.6}
\]

对固定第一个原子 $M$，变换 $M'\mapsto E=M^TJM'$ 为单射，且 $E$ 的两列位于余体积 $|gk|$ 的格中。因此还可以等价写成：

\[
\boxed{
\#\{E\text{ 来自真实物理列盒}:
\det E=(gk)\delta\}
\ll ZP\,\sigma_{-1}(|\delta|).
}
\tag{37.7}
\]

这把 Round 36 的正方盒 $O(Z^2P^2\sigma_{-1}(|gg'kk'|))$
减少了约一个 $ZP$ 因子（当 $Z\ge1$）。它是**固定 $\delta$ 的物理整数列对数**，不能把对全部 $g',k'$ 的求和或实际 $\Lambda\mu W$ 权自动省略。

若已确认 $d'_i\asymp T=X^{7/40}$ 是素数，且 $D'_i\ll B=X^{27/40}$，充分大 X 下每个 $D'_i$ 在此窗里至多有三个不同素因子：四个此大小素数的乘积超过 $B$。所以物理列对上指定 $(d'_1,d'_2)$ 标签的重数至多九，粗 $\Lambda$ 权至多 $O(L^2)$。**但真实 $W_{\alpha'}(t)$ 仍必须保留**。

## 5. 内容剥离后出现更强的模指数同余

对两原子分别写

\[
z_i=\gcd(|h_i|,D_i),\quad
v_i=z_iw_i,\quad \gcd(|w_{i,1}|,|w_{i,2}|)=1,
\]

并类似定义 $z'_j,w'_j$。实际支持有 $p\nmid D_iD'_j$，故 $p\nmid z_i z'_j$，且 $w_i,w'_j\in\Lambda_{p,r}$。

由 $\det(v_1,v_2)=pgk$ 及 $p\mid\det(w_1,w_2)$ 得到

\[
\boxed{z_1z_2\mid gk,\qquad
\kappa:=\frac{gk}{z_1z_2}\in\mathbb Z\setminus\{0\}.}
\tag{37.8}
\]

同理 $\kappa'=g'k'/(z'_1z'_2)$ 为非零整数。

定义本原交叉矩阵

\[
e_{ij}=\frac{\det(w_i,w'_j)}p
=\frac{E_{ij}}{z_i z'_j}.
\]

于是

\[
\boxed{e\in M_2(\mathbb Z),\qquad \det e=\kappa\kappa'.}
\tag{37.9}
\]

更重要的是两个整行/整列比例同余：

**引理 37.3（直接可证）** 存在两个整数 $a,a'$，分别满足
$(a,\kappa)=1$、$(a',\kappa')=1$，使

\[
\boxed{
e_{2j}\equiv a e_{1j}\pmod{|\kappa|}\quad (j=1,2),
}
\tag{37.10}
\]

\[
\boxed{
e_{i2}\equiv a' e_{i1}\pmod{|\kappa'|}\quad (i=1,2).
}
\tag{37.11}
\]

**证明**：由于 $w_1$ 在物理 $\mathbb Z^2$ 中本原，其在
$B_{p,r}$ 整数坐标中也本原。可将该整数坐标列 $m_1$ 补成幺模基
$(m_1,t)$，并写另一列 $m_2=a m_1+\kappa t$。
第二列本原等价于 $(a,\kappa)=1$。
对任意另一原子列 $m'_j$，

\[
e_{2j}=\det(m_2,m'_j)
=a\det(m_1,m'_j)+\kappa\det(t,m'_j),
\]

即 (37.10)。交换两个原子同理得到 (37.11)。证毕。

此外，由本原列加 Bézout 关系还得到

\[
\boxed{\gcd(e_{i1},e_{i2})\mid|\kappa'|,
\qquad \gcd(e_{1j},e_{2j})\mid|\kappa|.}
\tag{37.12}
\]

例如，为证第一式，将 $m_i$ 补成幺模基，并写伙伴两列的第二坐标恰为 $e_{i1},e_{i2}$。两伙伴列的行列式为 $\kappa'$，自然可被这些坐标的最大公因子整除。

因此新剩余相关中，交叉矩阵不仅满足小行列式条件，还必须通过两个固定小模数的单位斜率同余检验。

## 6. 与已有非零交叉阈值连接

前轮若保留

\[
|\det(v_i,v'_j)|/p=|E_{ij}|>K^3/L^5
\]

且实际内容 $z_i,z'_j<KL^3$，那么新本原矩阵满足

\[
\boxed{|e_{ij}|>\frac K{L^{11}}.}
\tag{37.13}
\]

这是从旧删项条件推得的明确支持限制，不是新的能量估计。

## 7. 为什么新计数尚不能闭合真实高谱矩

实际需要的仍是

\[
\mathcal V
=\sum_p|w_p|^2\int_1^2
\sum_j\left\|Q_p(C_p^{(j)}(t)/\sqrt{F_p})\right\|_2^2dt
\ll\frac{XQ}{KL}.
\]

固定非零 $\delta$ 的物理列对只有 $O(ZP\sigma_{-1}(|\delta|))$，但将 $\delta=g'k'$ 的全部可能值求和，且对每一候选保持真实
$\Lambda(d'_1)\Lambda(d'_2)\mu(n'_1)\mu(n'_2)W_{\alpha'}(t)$，仍无目标量级的带符号估计。

不能从物理内容 $z'_1,z'_2$ 直接推断列对数量再乘 $1/(z'_1z'_2)$：不同缩放的两个盒可能由边界纤维主导。例如一列落在狭小的 $[-1,1]\times(-1,1)$、另一列可在长盒 $[-H,H]\times[-1,1]$ 中移动，固定行列式 1 的配对可有 $\gg H$ 个，而简单的“两个缩放面积之积”可能只有常数级。需要按实际格点纤维计算。

## 8. 下一轮明确进攻任务

1. **按 $(\kappa,\kappa',a,a')$ 分层**，利用 (37.10)–(37.12) 精确剔除不合法的交叉矩阵，再叠加小共同因子筛选。
2. 在 $O(ZP)$ 大小的实际整数候选集中验证 $W_\alpha(t)$ 对沿格纤维变量的变差，不能只依赖频率 Schwartz + $C^1_t$。
3. 将真实 $\mu(n_i)$ 的有符号求和保留到最后，不能用“格点数有幂次节省”替代所需的相消。
4. 核对 Round 34 的复合因子标记行界和 Round 35 的条件性平滑 gcd 截断。

**本轮改进的是固定行列式的算术候选计数和支持必要条件，不是二元哥德巴赫的最终正性证明。**
