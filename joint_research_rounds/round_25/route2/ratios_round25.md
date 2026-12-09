# Round 25 · Ratios：最小方差辅助权、素因子截口压缩与 Beta–Gamma 参数窗

日期：2026-12-08（Asia/Shanghai）。直接续接 `ratios_round24.md` §§5–6 及其独立审查。原 R24 文件只读。

**本轮结果：**在 R24 已证明的真实正基测度比较之上，构造一个有精确最优性的辅助权。它允许在同等重构误差下显著降低所选真素因子的最高尺度，并把选定 K 因子后的权写成正 Beta 积分。该积分在真实正源上的有效参数窗进一步收缩到 \(1-s\asymp1/\log C_N\)。**原 \(\kappa_N(ab)\mu(b)\) 的带符号双线性估计仍未证明，强哥德巴赫仍未完成。**

## 1. 冻结输入与没有重新计数的旧结果

沿用 R24 的
\[
L=\log N,\ t=16\log L,\ \delta=t/L,\
v=4\log t,\ y=e^{v/\delta},\ h=11/27,
\]
以及真实正基测度 \(\nu_N^0\)、产品律 \(\mathbb Q_N\)、原中央权 \(w_N\)、原选择权 \(\kappa_N\)。R24 的统一比较为
\[
\int F_N(A_y(m))\,d\nu_N^0(m)
=h\,\mathbb E_{\mathbb Q_N}F_N(A)+O(\varepsilon_N),
\quad |F_N|\le1,\qquad\varepsilon_N\to0.\tag{25.R1}
\]
这里误差已经包括原罕见正权归一化；它不是无权 Kubilius 比较。

原需估计的量仍为
\[
\mathcal E_N=-\int w_N(N-m)\kappa_N(m)\mu(m)\,d\nu_N^0(m)
+O(\delta)+O\!\left(\frac{DL^2}{tN\mathfrak S(N)}\right).\tag{25.R2}
\]
没有删除 \(\kappa_N\)，没有用产品模型替换 \(\mu(m)\)，也没有引入 GRH 或 Ratios 猜想。

R24 分组辅助权的重构误差为 \(O_K(b_N^{-1/2}+\sqrt{\varepsilon_N})\)，其中 \(b_N\asymp_K\log v\)。本轮改进的是该辅助权步骤，而非重复证明 (25.R1)。

## 2. 可调活跃区间与稀疏 Bernoulli 计数

取任何确定性序列
\[
1<C_N\le v,\qquad C_N\longrightarrow\infty,
\]
并定义
\[
\mathcal P_N(C)=\{\ell\nmid N:\ell\text{ prime},
\ e^{1/\delta}<\ell\le e^{C_N/\delta}\},\qquad
\Omega_C(m)=\sum_{\ell\in\mathcal P_N(C)}1_{\ell\mid m}.
\]
这仍只依赖 (25.R1) 已控制的小素因子坐标。注意 \(\Omega_C\) 是这里的活跃因子数，不是所有素因子的重数函数 \(\Omega(m)\)。

产品律下的 Bernoulli 参数沿用 R24：
\[
q_\ell=\frac{a_\ell}{1+a_\ell},\qquad
a_\ell=\frac{\ell-1}{\ell(\ell-2)}(1-\ell^{-\delta}).
\]
令
\[
\lambda_N=\sum_{\ell\in\mathcal P_N(C)}q_\ell.
\]
由 R24 已给出的统一素数和及平方和，
\[
\lambda_N=I(C_N)-I(1)+o(1)
=\log C_N+\gamma-I(1)+o(1)\to\infty,\qquad
\sum q_\ell^2\ll\delta^2,\tag{25.R3}
\]
其中 \(I(z)=\int_0^z(1-e^{-u})du/u\)。这些误差对 \(C_N\le v\) 一致。

固定正整数 K，记
\[
r_{N,K}=\mathbb Q_N(\Omega_C<K),\qquad p_{N,K}=1-r_{N,K}.
\]
Bernoulli 乘积的概率生成函数给
\[
\mathbb Q_N(\Omega_C=j)
=\prod_\ell(1-q_\ell)\,
e_j\!\left(\frac{q_\ell}{1-q_\ell}\right).
\]
固定 j 时，重复指标项的总量由 \(\sum a_\ell^2=O(\delta^2)\) 控制，所以
\[
e_j(a)=\frac{\lambda_N^j}{j!}(1+o(1)),\qquad
\prod(1-q_\ell)=e^{-\lambda_N}(1+o(1)).
\]
因此
\[
\boxed{
r_{N,K}\sim
\frac{e^{I(1)-\gamma}}{(K-1)!}
\frac{(\log C_N)^{K-1}}{C_N}.}\tag{25.R4}
\]
K=1 时照常解释零次幂及 0!。这是从已知产品核直接推出的概率估计，不是新的素数相关假设。

## 3. 真正最小方差的辅助权

定义
\[
\boxed{
W_{N,K}^*(m)=\frac{1_{\{\Omega_C(m)\ge K\}}}{p_{N,K}}.
}\tag{25.R5}
\]
因为 \(p_{N,K}\to1\)，最终 \(0\le W^*\le2\)；故能直接应用 R24 的有界测试比较，不产生隐藏的增长阶乘或高矩费用。

### 3.1 精确最优性

在产品律下，考虑任意权 W，要求 \(\mathbb E W=1\) 且 W 在 \(\Omega_C<K\) 上为零。Cauchy–Schwarz 给
\[
1=(\mathbb E[W1_{\Omega_C\ge K}])^2
\le p_{N,K}\mathbb E W^2.
\]
于是
\[
\mathbb E(W-1)^2\ge\frac{1-p_{N,K}}{p_{N,K}},
\]
等号恰由 (25.R5) 达到。最优性仅指这个明确的“支撑 + 均值”类别，不声称对全部可能的算术辅助权最优。

### 3.2 传回实际原权

将 \((W^*-1)^2\) 放入 (25.R1)，得到
\[
\boxed{
\int(W^*-1)^2\,d\nu_N^0
=h\frac{r_{N,K}}{p_{N,K}}+O(\varepsilon_N).
}\tag{25.R6}
\]
再由 \(|w_N\kappa_N\mu|\le1\) 与 \(\nu_N^0(1)=h+o(1)\)，
\[
\boxed{
\mathcal E_N=-\int w_N(N-m)\kappa_N(m)\mu(m)W^*(m)\,d\nu_N^0(m)
+O_K\!\left(
\frac{(\log C_N)^{(K-1)/2}}{\sqrt{C_N}}+
\sqrt{\varepsilon_N}\right)
+O(\delta)+O\!\left(\frac{DL^2}{tN\mathfrak S(N)}\right).
}\tag{25.R7}
\]
比较只用一次有界测试，适用于原来冻结的任意 \(w_N\kappa_N\le1\)。

### 3.3 可实用的尺度交换

- 取 \(C_N=v\)：新误差为 \(O_K((\log v)^{(K-1)/2}/\sqrt v)\)，对每个固定 K 都优于旧 \(O_K(1/\sqrt{\log v})\) 的辅助重构项；沿用误差 \(\sqrt{\varepsilon_N}\) 单独保留。
- 取 K=1、\(C_N=\log v\)：新辅助重构项为 \(O(1/\sqrt{\log v})\)，保持旧量级，而所选素因子的上端从 \(N^{v/t}\) 降为
\[
\boxed{N^{\log v/t}.}\tag{25.R8}
\]
- 对一般固定 K，可取 \(C_N=(\log v)^2\)；最终它小于 v，辅助重构项为 \(O_K((\log\log v)^{(K-1)/2}/\log v)\)，所选乘积上端降为 \(N^{K(\log v)^2/t}\)。

这是最大选定因子规模与重构速度之间的新明确交换。它没有证明 R24 高迹矩费用冲突已解决：即使最低因子仍为 \(N^{1/t}\)，原最坏上界账本仍可能失败。

## 4. 精确真因子展开：正 Beta 核替换分块阻尼

在原平方自由源上，从 \(\mathcal P_N(C)\) 中选 K 枚互异真素因子，令 a 为其无序乘积，b=m/a。于是
\[
(a,b)=1,\qquad\mu(m)=(-1)^K\mu(b),\qquad
N^{K/t}<a\le N^{KC_N/t}.
\]
原 \(\kappa_N\) 标记的 q 仍在 b 中：R24 给 \(q\gg N^{1/3}>y\)，而被选因子都不超过 y。

若 \(n=\Omega_C(m)\ge K\)，恰有 \(\binom nK\) 个选择，每次都有 \(\Omega_C(b)=n-K\)。所以
\[
\boxed{
\mu(m)f_\delta(m)W^*(m)
=\frac{(-1)^K}{p_{N,K}}
\sum_{\substack{a\mid m,\ a=\ell_1\cdots\ell_K\text{ squarefree}\\
\ell_i\in\mathcal P_N(C)}}
f_\delta(a)\mu(b)f_\delta(b)
\frac1{\binom{K+\Omega_C(b)}K}.
}\tag{25.R9}
\]
当 n<K 时两侧均为零。这是逐整数精确身份。

其余因子核有 Beta 积分
\[
\boxed{
\frac1{\binom{K+r}K}
=K\int_0^1 s^r(1-s)^{K-1}\,ds.}\tag{25.R10}
\]
因此真实剩余项被组织成正参数混合；固定 s 时余因子算术权为
\[
\mu(b)f_\delta(b)s^{\Omega_C(b)}.
\]
这个乘法权独立于所选 a 的表示。原 \(\kappa_N(ab)\)、\(w_N(N-ab)\)、真实素数 \(N-ab\)、互素与平方自由条件仍完整保留；整个和还不能称为已解耦双线性型。

这里没有用固定负数代替 Möbius 权。与 R24 的逐块 \(2^{-\sum_i\omega_i(b)}\) 不同，新核允许删去块标签并显式展示全部参数成本。

## 5. Beta 混合的真实有效窗口是 Gamma 尺度

这一步防止误用“固定 s<1 的强阻尼”：实际混合会逼近 s=1。

给定 \(n=\Omega_C(m)\ge K\)，把 (25.R10) 与全部 \(\binom nK\) 个选法合并，s 的概率密度是
\[
K\binom nK s^{n-K}(1-s)^{K-1},\qquad0<s<1.
\tag{25.R11}
\]
即 \(1-s\) 具有 Beta\((K,n-K+1)\) 分布。

产品律下 \(\operatorname{Var}\Omega_C\le\lambda_N\)，所以 \(\Omega_C/\lambda_N\to1\) 依概率。置 \(z=\lambda_N(1-s)\)，条件密度为
\[
\frac{K\binom nK}{\lambda_N^K}
z^{K-1}(1-z/\lambda_N)^{n-K}1_{0<z<\lambda_N}.
\]
当 \(n/\lambda_N\to1\) 时，它在固定紧区间趋于
\[
\boxed{\frac{z^{K-1}e^{-z}}{(K-1)!}.}\tag{25.R12}
\]
条件期望 \(\mathbb E[z\mid n]=\lambda_NK/(n+1)\) 给紧性；再对 n 混合便得 Gamma\((K,1)\) 极限。

这个极限也能传到**真实正基测度**：对每个有界 z 测试，将其条件 Beta 平均视作 \(\Omega_C(m)\) 的一个有界函数，直接套用 (25.R1)，再除以总质量 \(h+o(1)\)。没有假设实际粗糙符号独立。

于是：

1. 固定 \(\eta>0\) 的区间 \(s\le1-\eta\) 只占趋零的正质量；仅在这一参数区间证明相消不足。
2. 对任意精度 \(\epsilon>0\)，可先取固定 \(0<c<C<\infty\)，令 Gamma\((K,1)\) 在 \([c,C]\) 外的概率小于 epsilon；再令 N 增长，真实有符号混合在
\[
1-\frac C{\lambda_N}\le s\le1-\frac c{\lambda_N}
\tag{25.R13}
\]
以外的绝对贡献至多 \(h\epsilon+o(1)\)。因为原选择权模长不超过1，这个尾预算同样适用于原 \(w_N\kappa_N\mu\)。
3. 所以新的优先输入是该缩小移动参数窗中、保留原选择权的真实带符号估计。**固定参数 s 的估计不能未经一致性证明替换它。**

这给出了可核查的新参数约束；不是把 Gamma 极限当作 Möbius 相消。

## 6. 停止信号与下一步

| 尝试 | 本轮结论 | 继续所需输入 |
|---|---|---|
| R24 分组辅助权的重构成本 | 已以最小方差支撑权改进 | (25.R6)–(25.R8) 可直接续用 |
| 按较小最高因子规模组织真因子卷积 | 准入 | 对 (25.R9) 的实际双线性方向作新估计 |
| 固定 s<1 的阻尼相消 | 不能覆盖主体 | 必须统一到 (25.R13) 的移动近1窗 |
| 产品律、Beta/Gamma 极限直接给 μ 相消 | 停止 | 它们仅控制正质量，未控制符号与 κ 的联合相关 |
| 现成高迹矩账本原样移植 | 继续暂缓 | 截口改善未消去最低尺度 N^(1/t) 的费用 |
| 强 Rayleigh 自动保形 | 普遍版本被有限反例否定 | 见补充稿；不否定 R24 的实际渐近产品比较 |

**下一步的准确任务**是：对 (25.R9)–(25.R10) 的真实因子和，在 \(z=\lambda_N(1-s)\) 的任意固定紧区间 \([c,C]\subset(0,\infty)\) 中，建立原 \(\kappa_N(ab)\) 保留时的 \(o(\delta N\mathfrak S(N))\) 总误差；或供应能在该正 Gamma 混合下积分的单侧界。若只重新命名这一误差为“Ratios 准确性”，没有独立估计，则暂停。

本轮没有供应这个符号估计，也没有使全部偶数的最终正性闭合。

## 7. 有限证书、依赖与独立性

- 主输入：R24 定理 24.R1、已核对的 Euler 参数及原冻结式。未重新审定其外部完整论文。
- 本轮新增的支撑最优性、Beta 身份、Gamma 缩放均在正文给出证明，无新增数论猜想。
- `ratios_round25_certificate.py` 实际运行：64 个有理产品状态、4 个最优权核查、328 个 Beta 有理身份、768 个含真实素因子符号的精确展开全部通过。
- 这些有限检查复核代数实现；渐近结论依赖正文证明与 R24 已标明的输入，不由有限检查推出。没有 Lean 内核核验。
- 同目录 `route2_continuation_20261208.md` 是读取远程旧路线后制作的补充保形审计，**不是本轮主线定位文件**；本稿优先级更高。

