# Round 36 — 同频率 Plücker 矩阵、对偶列格与行列式固定计数

> **路线**：主攻 1「真实方向谱界」。  
> **证明状态**：本轮主要是自足的整数线性代数恒等式与计数引理；它们不需要 GRH，也不需要未明确的 Poisson 振幅。并未证明现有真实相关达到目标预算。

## 1. 同频率列先放在同一个指标 p 的整数格中

固定素数 p、非零频率 r，并定义

\[
\Lambda_{p,r}=\{(h,D)\in\mathbb Z^2:h-rD\equiv0\pmod p\}.
\]

其余体积为 p，例如

\[
B_{p,r}=
\begin{pmatrix}p&r\\0&1\end{pmatrix},\qquad
\Lambda_{p,r}=B_{p,r}\mathbb Z^2,\quad\det B_{p,r}=p.
\]

一个真实原子的两列是

\[
v_i=\begin{pmatrix}h_i\\D_i\end{pmatrix}\in\Lambda_{p,r},
\qquad
V=[v_1\ v_2]=B_{p,r}M,\quad M\in M_2(\mathbb Z).
\]

原来的整数行列式条件是

\[
\det V=h_1D_2-h_2D_1=gkp,\qquad
g=(h_1,h_2),\quad k\ne0.
\]

因此

\[
\boxed{\det M=gk.}
\tag{36.1}
\]

另一真实原子（相同 p,r）的矩阵记为 \(V'=B_{p,r}M'\)，有 \(\det M'=g'k'\)。

## 2. 精确 Plücker 恒等式与对偶格

设

\[
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]

定义四个交叉行列式的整数矩阵

\[
E_{ij}=\frac{\det(v_i,v_j')}{p},\qquad
E=(E_{ij})_{1\le i,j\le2}.
\]

由于两个原子的列都属于 \(\Lambda_{p,r}\)，每个分子都可被 p 整除。利用 \(B^TJB=pJ\)，

\[
\boxed{E=M^TJM'\in M_2(\mathbb Z).}
\tag{36.2}
\]

取行列式，得到**无条件的代数恒等式**

\[
\boxed{
E_{11}E_{22}-E_{12}E_{21}
=(gk)(g'k').
}
\tag{36.3}
\]

该式并不需要四个交叉行列式非零；只要求两个原子各自的 k,k' 非零。

固定第一个原子 M，令

\[
\mathscr L_M=M^TJ\mathbb Z^2\subseteq\mathbb Z^2.
\]

由于 M 可逆，\(\mathscr L_M\) 是满秩整数格，且

\[
\boxed{[\mathbb Z^2:\mathscr L_M]=|gk|.}
\tag{36.4}
\]

第二原子的每个交叉列 \(E_{\cdot j}\) 都必须在 \(\mathscr L_M\) 中；反过来，给定 \(E_{\cdot j}\in\mathscr L_M\)，第二原子的整数坐标**唯一**确定为

\[
m'_j=(M^TJ)^{-1}E_{\cdot j}\in\mathbb Z^2,
\qquad v'_j=B_{p,r}m'_j.
\tag{36.5}
\]

因此：**固定第一个物理原子后，交叉矩阵 E 唯一决定第二个原子的两条物理列**。仍需重新检查其正长度窗、频率窗、素数因子表示和真实 Möbius 权；整数格双射本身不解决这些条件。

## 3. 行列式固定的矩阵计数引理

**引理 36.1（直接可证）** 对实数 \(H\ge1\)、非零整数 \(\delta\)，有

\[
\boxed{
\#\{E\in M_2(\mathbb Z):
\det E=\delta,\ |E_{ij}|\le H\}
\ll H^2\sigma_{-1}(|\delta|),
}
\tag{36.6}
\]

其中 \(\sigma_{-1}(n)=\sum_{d\mid n}1/d\)，隐含常数绝对。

**证明**：写第一行为 \((a,b)=s(u,v)\)，其中 \(s=\gcd(|a|,|b|)\ge1\)，\((u,v)=1\)。行列式条件

\[
ad-bc=\delta
\]

强制 \(s\mid\delta\)，且第二行 \((c,d)\) 的解落在一条步长为 \((u,v)\) 的整数仿射直线上。令 \(m=\max(|u|,|v|)\)。若第一行在盒内，则 \(m\le H/s\)；固定第一行后第二行盒内解的数量为

\[
O(1+H/m).
\]

具有 \(\max(|u|,|v|)=m\) 的本原有序整数对数量为 \(O(m)\)。因此固定 s 时总量至多

\[
\sum_{1\le m\le H/s}O\bigl(m(1+H/m)\bigr)
\ll H^2/s^2+H^2/s
\ll H^2/s.
\]

最后对 \(s\mid|\delta|\) 求和，得到 (36.6)。证毕。

本引理在固定 \(\delta=gg'kk'\) 时，将四个看似独立的交叉整数变量限制为 \(\ll H^2\sigma_{-1}(|\delta|)\) 个四元组，而不是笼统的 \(O(H^4)\)。

## 4. 应用到当前临界盒，但不超额宣称节省

当前 \(|h_i|,|h_j'|\ll ZA\)、\(D_i,D_j'\asymp B\)，其中频率高度 Z 可用原有 Schwartz 衰减求和。因为 \(AB=X,\ p\asymp Q,\ PQ=X\)，

\[
|E_{ij}|=\left|\frac{h_iD'_j-h'_jD_i}{p}\right|\ll ZP.
\]

因此，对于固定 \(gk,g'k'\ne0\)，抽象交叉矩阵候选数为

\[
\boxed{\#E\ll Z^2P^2\,\sigma_{-1}(|gg'kk'|).}
\tag{36.7}
\]

并且对固定第一个物理原子 E 的取值不会在物理第二列上产生额外多重性（由 (36.5)）。指定的 \(d_1',d_2'\asymp T\) 素因子表示需要单独加权；因 \(D_i'\asymp X^{27/40}\)、\(T=X^{7/40}\)，充分大 X 下每个 \(D_i'\) 在这个素数窗中至多有三个不同的素因子，故物理列对到指定素数标签的重数至多九。

**重要边界**：仅有 (36.7) 尚不足以控制 \(\mathcal V\)。E 的合法区域远比边长 \(O(ZP)\) 的正方盒狭窄，且必须保留真实 \(\mu(n_1')\mu(n_2')W_{\alpha'}(t)\) 权。若不控制合法 E 的纤维、方向与符号，矩阵计数不能直接变成所需 \(XQ/(KL)\) 的谱预算。

## 5. 几何上更准确的支撑是一个薄平行四边形

固定第一个原子 V。映射单个第二列

\[
v'\mapsto e=\frac1p
\begin{pmatrix}\det(v_1,v')\\\det(v_2,v')\end{pmatrix}
\]

是线性变换，其行列式绝对值为 \(|gk|/p\)。当前第二列的物理矩形面积为 \(O(ZAB)=O(ZX)\)，所以合法 e 区域的**面积**为

\[
\boxed{O(Z|gk|P).}
\tag{36.8}
\]

而其坐标上界给出的正方盒面积是 \(O(Z^2P^2)\)。由于 \(g|k|\le K^3L^6\ll P\)，合法区域通常高度各向异性。

因此下一步更适合研究：在**面积 \(O(Z|gk|P)\) 的实际薄平行四边形**中，估计两列同时落入固定指标 \(|gk|\) 的对偶格、且 \(\det E=gg'kk'\) 的真实加权点对，而不是使用 (36.7) 的正方盒粗界。

## 6. 原谱矩中跨行部分是什么

前轮的高谱投影至多删一个低模，因此对于投影前的真实行向量 \(x_r=C_{pr}/\sqrt{F_{pr}}\)，有

\[
\|Q_px\|_2^2=
\sum_r\frac{|C_{pr}|^2}{F_{pr}}
-
\mathbf1_{\text{删除一个低模}}
\frac{\left|\sum_r C_{pr}/(F_{pr}-\lambda_{0,p})\right|^2}
{\sum_r F_{pr}/(F_{pr}-\lambda_{0,p})^2}.
\tag{36.9}
\]

对 \(C'_{pr}\) 同样成立，并在 t 积分后加总。

被减项非负，所以若能证明更强的**同频率行平方和**目标

\[
\sum_p|w_p|^2\int_1^2
\sum_r\frac{|C_{pr}(t)|^2+|C'_{pr}(t)|^2}{F_{pr}}\,dt
\ll\frac{XQ}{KL},
\tag{36.10}
\]

便能推出原 \(\mathcal V\) 的目标界。但 (36.10) **只是充分条件，不与原目标等价**：低模可能有很大的原始行质量但在物理输出中已被单独删除。因此新 Plücker 计数宜用于 (36.10) 的同频率部分，同时保留 (36.9) 的低模项以便最终采用较弱目标。

## 7. 一个完全可检查的小例子

取 \(p=11,r=3\)，\(B=\left(\begin{smallmatrix}11&3\\0&1\end{smallmatrix}\right)\)，

\[
v_1=(17,2),\quad v_2=(31,3),\quad
v'_1=(36,1),\quad v'_2=(23,4).
\]

它们均满足 \(h\equiv3D\pmod{11}\)；两个原子行列式分别为 \(-11\) 和 \(121\)。交叉矩阵为

\[
E=\begin{pmatrix}-5&2\\-7&5\end{pmatrix},
\quad\det E=-11=(-1)\cdot11.
\]

该例仅检查 (36.2)–(36.3) 的整数代数，**不满足实际临界盒的长度条件，不能视为 Goldbach 数值验证**。

## 8. 待证目标

- 用薄平行四边形与对偶格指标 \(g|k|\) 改善真实带权交叉矩阵计数，尤其在小共同因子区域。
- 保留实际 \(W_\alpha(t)\) 和 Möbius 符号，不可将 (36.7) 的抽象整数矩阵个数直接当作带符号抵消。
- 核对 Round 34 的复合因子标记行界与 Round 35 的条件性平滑 gcd 阈值。
- 最终仍需证明真实高谱矩 \(\mathcal V\ll XQ/(KL)\)，并推广到所有盒与全部偶数。

