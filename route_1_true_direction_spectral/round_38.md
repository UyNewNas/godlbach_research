# Round 38 — 本原交叉矩阵的 SL₂(Z) 正规形与模逆元曲线

> **路线：**主攻 1「真实方向谱界」。  
> **证明状态：**本轮证明整数线性代数中的精确正规形、行列 gcd 条件及逆元参数化，并进行了穷举检查。尚未证明真实 Möbius 权的抵消或 Goldbach 猜想。  
> **前提：**同一素数模数 p、同一非零行频率 r，实际列分母不被 p 整除；仍使用 Round 36–37 的物理列和内容剥离。

## 1. 两个三角矩阵夹一个 SL₂ 核

令

\[
B_{p,r}=\begin{pmatrix}p&r\\0&1\end{pmatrix},\quad
\Lambda_{p,r}=B_{p,r}\mathbb Z^2,\quad
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]

将真实物理列写成 \(v_i=z_iw_i\)，其中
\(z_i=\gcd(|h_i|,D_i)\)，\(w_i\) 为本原整数列；伙伴列写成 \(v'_j=z'_jw'_j\)。实际 \(p\nmid D_iD'_j\) 保证各 \(w_i,w'_j\in\Lambda_{p,r}\)，它们在格基 B 下的坐标仍然本原。写

\[
[w_1\ w_2]=B_{p,r}M,\quad [w'_1\ w'_2]=B_{p,r}M',
\quad
\det M=\kappa=\frac{gk}{z_1z_2}\ne0,\quad
\det M'=\kappa'=\frac{g'k'}{z'_1z'_2}\ne0.
\]

将第一原子本原坐标列 \(m_1\) 补成 \(U=[m_1\ t_0]\in SL_2(\mathbb Z)\)。必有
\(m_2=a m_1+\kappa t_0\)，且由于 \(m_2\) 本原，\(\gcd(a,\kappa)=1\)。可将 a 唯一规范为 \(0\le a<|\kappa|\)（当 \(|\kappa|=1\) 取 0）。伙伴同理。因此

\[
\boxed{M=U R_a,\quad M'=U'R_{a'},\quad
R_a=\begin{pmatrix}1&a\\0&\kappa\end{pmatrix},\quad
R_{a'}=\begin{pmatrix}1&a'\\0&\kappa'\end{pmatrix}.}
\tag{38.1}
\]

定义本原交叉 Plücker 矩阵

\[
e_{ij}=\det(w_i,w'_j)/p.
\]

因为 \(B_{p,r}^{T}JB_{p,r}=pJ\)，得到

\[
\boxed{e=R_a^T F R_{a'},\qquad F=U^TJU'\in SL_2(\mathbb Z).}
\tag{38.2}
\]

写 \(F=\begin{pmatrix}x&y\\z&t\end{pmatrix}\) 且 \(xt-yz=1\)，则

\[
\boxed{
e=\begin{pmatrix}
x&a'x+\kappa'y\\
ax+\kappa z&aa'x+a\kappa'y+a'\kappa z+\kappa\kappa't
\end{pmatrix},\qquad
\det e=\kappa\kappa'.}
\tag{38.3}
\]

## 2. 准入的充要条件（超越 Round 37 的两条同余）

固定 \(\kappa,\kappa'\ne0\)，以及对应的单位斜率 a,a'。给定整数矩阵 e，若

\[
\det e=\kappa\kappa'
\tag{38.4}
\]

并且下列三个量全部为整数：

\[
\boxed{
y=\frac{e_{12}-a'e_{11}}{\kappa'},\quad
z=\frac{e_{21}-a e_{11}}{\kappa},\quad
t=\frac{e_{22}-a e_{12}-a'e_{21}+aa'e_{11}}{\kappa\kappa'},}
\tag{38.5}
\]

则 \(F=\begin{pmatrix}e_{11}&y\\z&t\end{pmatrix}\) 是一个整数行列式为 1 的矩阵；反过来 (38.3) 必使 (38.4)–(38.5) 成立。取 \(U=I,\ U'=-JF\) 即可在抽象整数格中反向构造两对本原列。

故 (38.4)–(38.5) 是**整数本原列对的充要准入条件**，但还不包含真实物理盒、正分母、实际素数标签及 Möbius 支撑。尤其只核验模 \(\kappa\) 的行比例和模 \(\kappa'\) 的列比例仍可能漏掉最后的模 \(\kappa\kappa'\) 混合整除条件。

## 3. 精确行、列及整体 gcd 筛选

由 \(\det F=1\)，有 \((x,y)=(x,z)=1\)。因此

\[
\boxed{
\gcd(e_{1j},e_{2j})=\gcd(e_{1j},|\kappa|),\quad j=1,2;}
\tag{38.6}
\]

\[
\boxed{
\gcd(e_{i1},e_{i2})=\gcd(e_{i1},|\kappa'|),\quad i=1,2.}
\tag{38.7}
\]

证明：每个本原三角列被 SL₂ 矩阵保持本原；例如
\(\gcd(x,ax+\kappa z)=\gcd(x,\kappa)\)。
进一步，任何同时整除 e 四项的数必须整除 x；从
\(e_{12}-a'x=\kappa' y\)、\(e_{21}-ax=\kappa z\)
及 \((x,y)=(x,z)=1\) 推得它也必须整除 \(\kappa,\kappa'\)。反向由 (38.3) 明显成立。所以

\[
\boxed{
\operatorname{cont}(e)=\gcd(e_{11},e_{12},e_{21},e_{22})
=\gcd(e_{11},\kappa,\kappa').}
\tag{38.8}
\]

若 \((\kappa,\kappa')=1\)，则 e 必整体本原。例如
\(\kappa=4,\kappa'=9\) 时，整数矩阵
\(\mathrm{diag}(2,18)\) 虽有行列式 36，却因整体内容为 2 而不可实现。**因此固定行列式并非唯一算术约束。**

## 4. 真实残余成为模逆元双曲线

此前零交叉行列式支路已经另行处理；在非零支路 \(x=e_{11}\ne0\)。从 \(xt-yz=1\) 立刻得到

\[
\boxed{
yz\equiv-1\pmod{|x|},\quad
(y,x)=1,\quad
z\equiv-\bar y\pmod{|x|},\quad
t=(1+yz)/x.}
\tag{38.9}
\]

对长度分别不超过 Y、Z 的两个整数区间，有直接的无符号纤维计数

\[
\boxed{\#\{(y,z):yz\equiv-1\pmod{|x|}\}
\ll YZ/|x|+\min(Y,Z)+1.}
\tag{38.10}
\]

每个互素 y 对应唯一的 z 剩余类，交换角色再取较小者即可证明。该估计没有用到任何 Möbius 抵消。

原来交叉大行列式下界 \(|\det(v_1,v'_1)|/p\gg K^3/L^5\) 与 \(z_1,z'_1<KL^3\) 给出

\[
\boxed{K/L^{11}\ll |x|\ll Z_{\mathrm{freq}}P,}
\tag{38.11}
\]

右端来自实际 \(|h|\ll Z_{\mathrm{freq}}A,D\asymp B,p\asymp Q\)。所以逆元模数在剩余非零交叉窗内确实增长。

## 5. 可恢复真实 Möbius 变量，而非独立随机系数

固定第一原子的定向幺模基
\(U=\begin{pmatrix}a_0&b_0\\c_0&d_0\end{pmatrix}\)，则由 (38.2)

\[
\boxed{U'=-J U^{-T}F
=\begin{pmatrix}b_0&-a_0\\d_0&-c_0\end{pmatrix}F.}
\tag{38.12}
\]

伙伴本原列的分母坐标为

\[
\boxed{
V'_1=d_0x-c_0z,\quad
V'_2=a'V'_1+\kappa'(d_0y-c_0t).}
\tag{38.13}
\]

物理分母是 \(D'_j=z'_jV'_j\)，实际素数因子 \(d'_j\asymp T=X^{7/40}\)，故 Möbius 变量为

\[
\boxed{n'_j=z'_jV'_j/d'_j,\qquad
\mu(n'_1)\mu(n'_2).}
\tag{38.14}
\]

这些式子准确地把真实算术权放在模逆元曲线 (38.9) 上，余下还须检查正分母、模 p 单位条件、各长度窗口、素数因子表示与真正的 Poisson 权 \(W_{\alpha'}(t)\)。

经典 Weil–Estermann 界处理**完整的加性 Kloosterman 和**，但不能自动控制含 (38.14) 的双 Möbius 权。参见 [Hardy–Littlewood–Chowla in the presence of a Siegel zero](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/jlms.12663) 中引用的 Kloosterman 界；此处仅作参考，没有调用它得到实际新节省。

## 6. 必要的逻辑审计：当前已知包络不够

如果对真实振幅仅假定频率 h 上的 Schwartz 上界与 t 上的 \(C^1\) 上界，而**没有**对分母 n、D 的真实来源/正则性条件，那么取任何满足相同包络的非负权 \(W^0_\alpha\)，人为构造

\[
\widetilde W_\alpha(t)=\mu(n_1)\mu(n_2)W^0_\alpha(t)
\]

会保留全部上述绝对值和 t 导数包络，但使真正的 Möbius 乘积

\[
\mu(n_1)\mu(n_2)\widetilde W_\alpha(t)=W^0_\alpha(t)\ge0
\]

（在非零 Möbius 支撑上）。这**不是原始 Poisson 权的构造**，而是证明“仅从目前登记的包络无法推出任何通用 Möbius 消去”的逻辑反例。因此下一步必须核验实际 \(W_\alpha\) 在 n/D 或逆元曲线方向的逐变量 Fourier/变差预算。

## 7. 小范围整数回归测试

同轮附带 verify_round_38.py：穷举
\(\kappa,\kappa'\in\{\pm1,\pm2,\pm3,\pm4\}\)、单位斜率和
\(F\in SL_2(\mathbb Z)\) 且各项位于 \([-3,3]\) 的情形，核对所有行列式、同余与精确 gcd 恒等式：

**PASS：16,704 组分解。**

另核对物理整数例子 \(p=11,r=3\)：

\[
V=\begin{pmatrix}14&20\\1&3\end{pmatrix},\qquad
V'=\begin{pmatrix}-8&-49\\1&2\end{pmatrix},\qquad
e=\begin{pmatrix}2&7\\4&17\end{pmatrix}.
\]

有 \(\det V=22,\det V'=33,\det e=6\)。该测试仅检验整数恒等式，**不代表 Goldbach 数值验证**。

## 8. 当前真正需要证明的对象

- 以 \((x,\kappa,\kappa',a,a')\) 为参数，在满足 \(yz\equiv-1\pmod{|x|}\) 的实际薄几何支撑上，控制含 \(\mu(n'_1)\mu(n'_2)W_{\alpha'}(t)\) 的截短逆元和。
- 核对原 Poisson 振幅对上述变量的变差/光滑控制，不能假定它按两列乘积可分离。
- 同频率行平方和是 \(\mathcal V\) 的较强充分目标；rank-one 低模相减项需独立保留。
- Round 34 标记行界与 Round 35 条件性 gcd 截断仍待验收；最终目标
\(\mathcal V\ll XQ/(K\log X)\) 尚未证明，强哥德巴赫猜想未解决。
