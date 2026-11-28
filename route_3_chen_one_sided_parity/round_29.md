# Round 29 — 固定窄盒的二维上筛绝对支付与两小因子精确符号

> **新增研究（2026-11-29）**。本轮区分：①直接由经典二维上筛推出的窄盒量级；②平方自由系数的纯代数恒等式；③继承前轮 Vaughan Type I 身份后才能得到的条件性余项估计。没有证明全局 Chen 单侧目标或强哥德巴赫猜想。

## 1. 关键研究优先级修正

Round 24–28 多次试图在一组**非常窄的指数盒**上证明带符号双线性和的高频消去。这并非闭合全局缺口的必要步骤：只要右侧剩余因子具有固定幂粗糙性，在这个盒上，实际反射计数本身已有经典二维上筛上界。其系数随六个盒宽的乘积趋零。因此首先应该将此盒列为“可用绝对上界支付的候选区域”，而把新的深层相关估计投入占据明显质量的**宽区域**。

本轮给出统一于盒宽的精确形式，避免“该常数极小”这一口头判断。

## 2. 固定盒与真实系数

固定共同指数宽度 \(0<\delta\le10^{-5}\)，设
\[
\mathcal B=(.09,.17,.111,.125,.134,.14).
\]
取实素数
\[
\ell\in[N^{.09-\delta},N^{.09}],\qquad
r\in[N^{.17-\delta},N^{.17}],\quad u=\ell r,
\]
以及
\[
q_i\in[N^{b_i-\delta},N^{b_i}],\quad
(b_i)=(.111,.125,.134,.14),\quad v=q_1q_2q_3q_4.
\]
所有素数指数区间两两分离；因此 \(u\)、\(v\) 的标记分解唯一且 \((u,v)=1\)。同时 \(u\le N^{.26}\)、\(v\le N^{.51}\)、\(uv\le N^{.77}\)。

令 \(|\chi_N(t)|\le1\)，支撑于 \(P^-(t)\ge N^\zeta\)，其中 \(\zeta>0\) 固定。允许附加原有的素数盒、互素及长度限制。对偶数 \(N\)，定义
\[
G_N(m)=\mathbf1_{(m,N)=1}\sum_{\substack{v\mid m\\v\text{ 属上述四素数盒}}}
\chi_N(m/v).
\]
取 \(0\le W\le1\)，支撑于固定 \([\rho,1-\rho]\subset(0,1)\)。真实反射计数：
\[
\mathcal K_G(N)=
\sum_{\substack{u=\ell r,\ (u,N)=1\\s\text{ prime}}}
\frac{\log s}{\log(us)}\,W(us/N)\,G_N(N-us).
\]
当前的粗糙 Liouville 分支可取 \(\chi_N(t)=\lambda(t)\mathbf1_{P^-(t)\ge N^\zeta}\)；实际 \(P_2\) 分支可取 \(\chi_N(t)=1_{t=bd}\)，其中 \(b,d\) 为前轮指定区间内的素数，这时可固定 \(\zeta=.16\)。两者均符合 \(|\chi_N|\le1\)。

定义
\[
H(N)=C(N)\frac N{(\log N)^2},\quad
C(N)=C_2\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2},
\]
以及**可直接计算的盒质量**
\[
\mathfrak m(\delta)=
\prod_{b\in\mathcal B}\log\frac{b}{b-\delta}.
\]

## 3. 二维上筛引理（可独立引用的外部筛输入）

令
\[
\sigma=\min(\zeta/2,1/20),\qquad z=N^\sigma.
\]
对每个固定 \((u,v)\)，整数解 \(us+vt=N\) 可以参数化为
\[
s=s_0+vh,\qquad t=t_0-uh.
\]
满足 \(s,t>0\) 的 \(h\) 落在长度不超过 \(X=N/(uv)+O(1)\) 的区间，且 \(X\gg N^{.23}\)；两条式子互不成比例。

当 \(p\le z\) 时，\(p\nmid uv\)，因为 \(u,v\) 的全部素因子至少为 \(N^{.08999}\)。从而
\[
\nu(p)
=\#\{h\bmod p:(s_0+vh)(t_0-uh)=0\bmod p\}
=\begin{cases}1,&p\mid N,\\2,&p\nmid N.\end{cases}
\]
特别地，偶数 \(N\) 时 \(\nu(2)=1\)，局部问题是可容许的。

若 \(s\) 是素数且 \(P^-(t)\ge N^\zeta\)，则 \(s,t\) 都没有小于 \(z\) 的素因子（这两个变量都远大于 \(z\)）。应用**二维上筛**给出
\[
\#\{h:s\text{ prime},\ P^-(t)\ge N^\zeta\}
\le
C_0 X\prod_{p\le z}(1-\nu(p)/p)
+O(z(\log z)^{O(1)}),
\]
其中 \(C_0\) 是与 \(u,v,N,\delta\) 无关的绝对常数。这是标准组合上筛对两仿射式的应用：局部误差 \(|r_d|\le\nu(d)\le2^{\omega(d)}\)。参考 Kevin Ford, *Sieve Methods Lecture Notes*, Theorems 2.4–2.5，https://ford126.web.illinois.edu/sieve2023.pdf 。

对偶数 \(N\)，Mertens 乘积与完整奇异级数给
\[
\prod_{p\le z}(1-\nu(p)/p)
\le (2e^{-2\gamma}+o(1))\frac{C(N)}{\sigma^2(\log N)^2}.
\]
因此对每个固定盒宽 \(\delta\)，
\[
|\mathcal K_G(N)|
\le
\left(\frac{C_{\rm sieve}}{\sigma^2}\mathfrak m(\delta)+o(1)\right)H(N),
\tag{R29.1}
\]
其中 \(C_{\rm sieve}\) 是**同一个绝对常数**，与 \(\delta,\zeta,N\) 无关。

求和时，主项使用
\[
\sum_{u}\frac1u\sum_v\frac1v
=\mathfrak m(\delta)+o(1)
\]
（素数倒数和的 Mertens 渐近）；余项至多
\[
O(N^{.77+\sigma}(\log N)^{O(1)})
\le N^{.82+o(1)}=o(H(N)).
\]
这证明 (R29.1)。上界保留了所有真实支撑条件，因为证明只把它们放松，没有替换掉实际反射关系。

对于 \(\delta=10^{-5}\)，确定性计算得到
\[
\kappa_u=6.536503099495059\times10^{-9},\quad
\kappa_v=3.842402237879674\times10^{-17},
\]
\[
\mathfrak m=2.511587413740724\times10^{-25}.
\]
当 \(\sigma=.05\) 时，\(\mathfrak m/\sigma^2=1.0046349654962893\times10^{-22}\)。

**数值边界：** (R29.1) 的 \(C_{\rm sieve}\) 在本轮尚未作显式数值常数验收，因此不得仅凭上面的小数，直接宣称已得到例如 \(10^{-10}H\) 的严格上界。这里严格证明的是**盒宽乘积规模**，以及常数对盒宽的统一性。若要纳入公开数值预算，需要对所用筛常数提供有效上界，或对盒宽进一步切分并严格计算代价。

## 4. 与前轮 Type I 身份的接口（条件性）

前轮记录的身份为
\[
\mathcal K_G(N)=2C(N)Y_G(N)+\mathcal T_G(N^{.18},N^{.14})+o(H(N)),
\]
其中
\[
Y_G(N)=
\Big(\sum_u1/\varphi(u)\Big)
\sum_mG_N(m)\,\frac{W(1-m/N)}{\log(N-m)}.
\]
利用一维粗糙数上筛及 \(\sum_u1/\varphi(u)=(1+o(1))\kappa_u\)，有
\[
|Y_G(N)|\ll_\sigma\mathfrak m(\delta)\frac N{(\log N)^2}.
\]
因此**若前轮的 Type I 等式已独立验收**，则 (R29.1) 进一步推出
\[
|\mathcal T_G(N^{.18},N^{.14})|
\le
\left(O(\sigma^{-2})\mathfrak m(\delta)+o(1)\right)H(N).
\tag{R29.2}
\]
这说明不必为了当前狭窄盒，专门建立尚缺的整体高频能量消去。然而 (R29.2) 不独立认证前轮 Type I 定理，也不覆盖宽盒总体。

## 5. 另一项无条件代数推进：两个小素因子的符号交替

对**平方自由** \(j\) 且 \(E^2>U\)，令
\[
d=\prod_{\substack{p\mid j\\p\le E}}p,\qquad
v=\prod_{\substack{q\mid j\\q>E}}q,\qquad
D_X(d)=\sum_{\substack{a\mid d\\a\le X}}\mu(a).
\]
从精确定义
\[
\vartheta_{U,E}(j)=
\sum_{\substack{h\mid j\\h>U}}\mu(h)
\sum_{\substack{e\mid j/h\\e>E}}\Lambda(e)
\]
直接展开并使用 \(\mu*1=1_{\{1\}}\)，得到
\[
\boxed{
\vartheta_{U,E}(j)
=\mathbf1_{j>E}\Lambda(j)
-D_U(d)\log v
+\sum_{\substack{q\mid v\\E<q\le U}}
D_{U/q}(d)\log(v/q).
}
\tag{R29.3}
\]
其中若 \(j\) 为合数，第一项为零。若 \(1<d\le U\)，则 \(D_U(d)=0\)；因此如果 \(v\) 没有 \(E<q\le U\) 的“桥接素数”，就有 \(\vartheta(j)=0\)。**注意 \(d=1\) 不适用此消失结论**。

特别取 \(d=p_1p_2\)，其中两个不同素数均满足 \(p_i\le U/E=N^{.04}\)。此时 \(d\le U\)，且
\[
D_{U/q}(p_1p_2)
=1-\mathbf1_{p_1\le U/q}
-\mathbf1_{p_2\le U/q}
+\mathbf1_{p_1p_2\le U/q}.
\]
设 \(h=U/q\)，则这一系数有**精确分段**
\[
D_h(p_1p_2)=
\begin{cases}
+1,&h<\min(p_1,p_2),\\
-1,&\max(p_1,p_2)\le h<p_1p_2,\\
0,&\text{其余}.
\end{cases}
\tag{R29.4}
\]
因而同一两小素因子层同时出现正、负贡献；不能把它整体当成 Round 28 的单小素因子正层。这是后续核算 \(\kappa_{\eta,+}\) 时应保留的**精确有限差分结构**。

## 6. 可复现实验与未证事项

本目录新增 \`verify_round_29.py\`：无需依赖，打印 \(\mathfrak m(10^{-5})\)，对 \(2\le j\le30000\) 中所有 **18,241 个平方自由整数**逐项对比 (R29.3) 的两个算法，并用实例核验 (R29.4) 的两种符号及局部根数。检验通过。脚本只证明这些有限实例没有编码错误，**不能替代一般公式的数学证明**。

### 本轮不做的推论

- 不能把一个 \(\asymp10^{-25}\) 的盒直接等同于所有参数盒；宽区域加总时盒数增加、宽度小量不能免费累积。
- 对 (R29.1) 尚无完整的有效数值上筛常数证书，故暂不能给出已审核的具体 \(10^{-k}H\) 预算。
- 不从 \(|\mathcal K_G|\) 的小量独立推出先前未经审计的 Type I 身份；(R29.2) 依赖该身份。
- 未解决固定 \(N\) 的全局 \(J_a(N)\le H(N)/5\)、\(\Xi_N\) 单侧相关与强哥德巴赫猜想。

### 下一步（不重复工作）

优先核算全谱中**真正有显著测度的宽盒**及其累计正部；对可直接上筛支付的盒统一登记 \(C_\sigma\mathfrak m(\delta)\)。对两小因子层使用 (R29.4) 先合并正负，再取正部，避免 Round 28 所指出的 \(\log(1/\eta)\) 假发散。
