# R24：外相位合成、联合物理权及同一 Hilbert 空间内的四列选择

日期：2026-12-08。冻结所有旧轮次；本稿不改变旧原子、原行权、投影或模数权。

**强哥德巴赫猜想及历史完整谱来源仍未闭合。** R23 的平方尾母序列 \(X^{15/8+\varepsilon}\) 已足够，本轮没有再优化该指数，而是证明它能承受哪些实际来源操作。

本轮新增三个可核结论。

1. 外部中心相位留在合成基底时，可以用固定大筛与 Hilbert 值 Fourier 展开证明完整的 \(H^1\) 变系数四阶合成界，费用没有额外 \(X\)。若先乘相位再作原固定投影，则协变导数确有交换子，不能删除。
2. R23 的证明实际上对**固定联合物理系数**统一成立，不必要求两物理列的系数可分离。这把母能量的准入范围扩大到物理标签的联合选择，没有扩大到任意频率选择。
3. 由第二点，物理标签的 gcd 掩码可在同一原 \(F,Q,w\) 下以随机符号因子化支付 \(X^\varepsilon\)，物理坐标的有限个顺序比较支付固定对数幂。真正依赖 \(h_iD'_j-h'_jD_i\) 的四列硬掩码仍未闭合。

“母块可证明”“在原权下的条件接口”“历史完整来源尚缺”在下文分开登记。

## 1. 亲自恢复的原定义与无法从摘要补出的内容

### 1.1 来源层级

固定历史版本为 `UyNewNas/godlbach_research@64c7cca1269290bbaaf85ddaa6a3ddeda4a31952`。本轮实读的原文件及位置如下。

| 来源 | 已保留的准确内容 | 未保留／未证明的接口 |
|---|---|---|
| 历史 route R30 | \(\|Z_{\rm hi}\|_4^4\ll \mathcal U\mathcal V^2/(X^4Q^2L)+X^{-7/5}L^4\)，\(\mathcal V\) 含普通 \(H^1\) | 本地是 1519 字节的会话重建摘要；没有完整 \(Z_{\rm hi},a_{pr}\) 定义及相位／投影先后次序 |
| 历史 route R35 §1 | \(\omega_\alpha=\|b_\alpha\|_{C^1}\)、\(F_{pr}=\sum\omega_\alpha\)、固定 \(Q_p=I\) 或 \(I-u_pu_p^*\)、真正原子向量 | §7 明说 \(W_\alpha\) 支持、导数和标记行界仍待验证 |
| 历史 route R36 §6 | 原投影平方减去一个非负低模平方；同频率行平方和是较强充分目标 | 不允许把两者称为等价；未给全物理合成算子 |
| 历史 route R38 | 本原内容 \(z_i=(h_i,D_i)\)、四个交叉行列式、逆元曲线与原 Möbius 变量 | §6、§8 明列实际 \(W_\alpha\) 及完整几何选择的来源边界 |
| 研究 R10 (10.3)、(10.16)—(10.17) | 本稿所用母原子、共同序列与 \(p^{-1}\) 采样、真实内容反演 | 明确不含最终所有配对后掩码 |
| R39 Poisson appendix (P1)—(P13) | 从自由变量构造的基本块、正外相位、中心化四项及一个明确归一化 | 原文明确不宣称等于未完整存档的历史 \(W_\alpha\) |

R39 全文已作为只读来源副本放入本轮 `spectral_source_snapshots/`。旧 R30 摘要无法代替完整原始推导；本轮下文新证明的合成定理不会被标为“找回了旧证明”。

本轮另做一次有界的只读追查，排除了“只是本地副本不完整”的误判。直接从已知原分支读取 `route_1_true_direction_spectral/round_30.md`，其 Git blob 仍为 `f1fc4271c0849f5ffe8032291f1566cbceb3eb56`，内容与上述 1519 字节摘要相同；相邻 `round_29.md` 仅给行和、正行质量与秩一算子。原 `STATUS.md` 的“核验清单（未闭合）”首条“原始权重”明确列出待补的 Poisson 振幅逐变量表达、Fourier 缩放／测度及每次 dyadic 分解；“档案来源与完整性”第二条明确 R02—R34 只重建要点、关键公式和开放问题，未复制完整长回复。这是原档案自身登记的来源义务。

同时定向检索持久文件中的 `round_30`、合成标题与实际权关键词，候选回到 R39、R10、R16 等；对两个会话粘贴候选也检查了 R30／\(a_{pr}\) 等标记，没有取得更完整合成式。有限检索不能证明所有可能档案均无此材料；本轮停止线依据是已直接读取的原稿自身定义不全。GitHub 本次取得的 R29、R30、STATUS 已作为只读副本保存并登记哈希，没有下载或改动整个仓库。

### 1.2 本轮实际母原子

仍取

\[
T=X^{7/40},\quad B=X^{27/40},\quad Q=X^{13/20},\quad
\Delta=X^{3/20}(\log X)^6<T,\quad N=\tau X,\quad1\le\tau\le2.
\tag{24.1}
\]

物理标签为 \(d_i\asymp T\) 的真素数及 \(n_i\)，\(D_i=d_i n_i\asymp B\)，真实算术因子为
\((\log d_1)(\log d_2)\mu(n_1)\mu(n_2)\)。平滑窗固定，与 \(p,r,\tau\) 无关。母幅度采用 R10 的

\[
b^{10}_\alpha(\tau)=
(\log d_1)(\log d_2)\mu(n_1)\mu(n_2)\chi_\alpha
\frac{N^2}{pD_1D_2}
\widehat f\!\left(-\frac{Nh_1}{pD_1}\right)
\widehat g\!\left(-\frac{Nh_2}{pD_2}\right),
\tag{24.2}
\]

其中 \(h_i\equiv rD_i\pmod p\)、\(h_1D_2-h_2D_1=p\delta\)、\(0<|\delta|\le\Delta\)。平方尾在此**先按物理原子**分成 R23 的三个互斥类别，重复素数标签的唯一性不变。

### 1.3 R39 与 R10 的确切局部比较

R39 的不加额外自由变量截断的基本块取 \(F_i(k)=f_i(D_i k/N)\)，于是

\[
\widehat F_i(h/p)=\frac N{D_i}\widehat f_i(Nh/(pD_i)),
\quad S_p(N)=\frac1p\sum_r e(Nr/p)\mathcal A_1(r)\mathcal A_2(r).
\tag{24.3}
\]

R39 (P8) 约定 \(w_p^{39}=\nu(p)/(Xp)\)，慢原子为
\(\tau^{-1}\chi_\alpha\widehat F_1\widehat F_2\) 乘真实算术因子。对 
\((h_1,h_2,r,\delta)\mapsto(-h_1,-h_2,-r,-\delta)\)，逐原子得到

\[
\boxed{b^{39}_{\alpha}(\tau)=p\tau^{-1}b^{10}_{-\alpha}(\tau),
\qquad e(+Nr/p)\mapsto e(-Nr/p).}
\tag{24.4}
\]

故同一基本物理和可写成

\[
Z_{{\rm base},p}(N)=\frac{\nu(p)}N\sum_r C^{10}_{p,r}(N)e(-Nr/p)
\tag{24.5}
\]

总物理和再对 \(p\) 求和。这里 (24.5) 的 \(\nu(p)/N\) 在模数求和内部，且若还施加 \(\delta\) 范围限制，应在两边施加相同的线性原子限制。

这是一个实际归一化核对；不能据此说原 \(F\) 相同。即使用相同的 \(C^1\) 范数约定，也只能由乘 \(\tau^{-1}\) 的有界可逆性得到

\[
\frac p3F^{10}_{p,-r}\le F^{39}_{p,r}\le2pF^{10}_{p,-r}.
\tag{24.6}
\]

比较常数不意味着两个由 \(F\) 定义的谱投影相等。完整 R39 还含额外 \(\chi_i(k/H_i)\) 时，其 Fourier 核不再直接是 (24.2)；其 (P4) 单位群中心化另外三项也必须独立保留。两者均未在本轮伪装成已匹配。

## 2. 协变导数：相位本身可移，投影次序不可交换

取有限行空间，令

\[
U(\tau)=e^{i\tau\Omega},\quad
\Omega=\operatorname{diag}(\omega_j),\quad
\nabla_\tau=\partial_\tau-i\Omega .
\tag{24.7}
\]

本题 \(\omega_{pr}=\pm2\pi Xr/p\)。\(D_F\) 与 \(U\) 可交换，且原 \(Q\) 在 \(\tau\) 上固定。

### 引理 24.1：两个不同次序的准确公式

对任意 \(x\in H^1([1,2];\mathbb C^J)\)，

\[
\nabla_\tau(UQx)=UQx',
\tag{24.8}
\]

而

\[
\boxed{\nabla_\tau(QUx)=QUx'+i[Q,\Omega]Ux.}
\tag{24.9}
\]

证明只需 \(U'=i\Omega U\)。因此相位在 \(Q\) 外部时可用协变能量精确记录原慢包络；相位在固定 \(Q\) 内部时须支付交换子。把 \(Q\) 改成 \(UQU^*\) 可以形式上消去它，但这已更换投影，不是对原目标的证明。

若 \(Q=I-uu^*\)，令 \(m=\langle\Omega u,u\rangle\)，则

\[
\boxed{\|[Q,\Omega]\|_{\mathrm{op}}
=\|(\Omega-m)u\|_2
=\bigl(\langle\Omega^2u,u\rangle-m^2\bigr)^{1/2}.}
\tag{24.10}
\]

证明：置 \(v=(\Omega-m)u\perp u\)，交换子等于 \(vu^*-uv^*\)，在 
\(\operatorname{span}(u,v)\) 上的两个奇异值均为 \(\|v\|\)，其余为零。

### 2.1 满足原秩一形式的反例

取两个活跃行，\(F=I\)，\(u=(1,1)/\sqrt2\)，\(Q=I-uu^*\)，
\(\Omega=\operatorname{diag}(\omega_1,\omega_2)\)，\(x=e_2\) 常值。
这个 \(Q\) 是 \(A=I-\mathbf1\mathbf1^*/(p-1)\) 唯一低于对角元的方向的正交补，符合 R35 的秩一结构。精确计算给

\[
\|\nabla_\tau(QUx)\|_2^2
=\frac{(\omega_2-\omega_1)^2}{4},\qquad
\|x\|_{H^1}^2=1.
\tag{24.11}
\]

取真实行 \(r_1=1,r_2=p-1\)，其频差为 \(2\pi X(p-2)/p\asymp X\)。因此仅凭协变 Sobolev 或投影收缩，不能在这个次序下免费恢复慢 \(H^1\) 能量。它是接口反例，不是实际 Möbius 和的下界。

跨域文献核对：[Van Schaftingen–Winter, *Trace theory for gauge-covariant Sobolev spaces*](https://arxiv.org/pdf/2501.17254)，式 (2.4) 给规范变换的协变关系，Lemma 2.1 给模长的协变导数控制。本文只用可直接验证的一维平坦情形 (24.8)—(24.10)，没有把高维迹定理当作免费的原投影估计。

## 3. 完整变系数合成引理：外相位不必进入普通导数

### 引理 24.2：固定合成算子到慢变包络的四阶界

设有限测度离散集合 \(\mathcal N\)，\(t_N\in[1,2]\)。固定线性合成算子

\[
(Tv)(N)=\sum_{j\in J}\psi_j(N)v_j
\]

满足

\[
\|T\|_{\ell^1\to L^\infty}\le A_\infty,
\qquad \|T\|_{\ell^2\to L^2}\le A_2.
\tag{24.12}
\]

固定任意 \(F_j>0\)，\(\mathcal U=\sum_jF_j^2\)。对
\(a\in H^1([1,2];\ell^2(F^{-1}))\)，定义

\[
Z(N)=\sum_j\psi_j(N)a_j(t_N),\quad
\mathcal V_a=\int_1^2\sum_j\frac{|a_j|^2+|a_j'|^2}{F_j}\,dt.
\]

则

\[
\boxed{\|Z\|_{L^4}^4
\le C A_\infty^2A_2^2\mathcal U\mathcal V_a^2,}
\tag{24.13}
\]

常数绝对，独立于维数、所有频率、\(X\) 和 \(F\)。

**证明。** 插值得 \(\|Tv\|_4\le A_\infty^{1/2}A_2^{1/2}\|v\|_{4/3}\)。加权 Hölder 给

\[
\|v\|_{4/3}^4
=\Bigl(\sum_j(|v_j|^2/F_j)^{2/3}F_j^{2/3}\Bigr)^3
\le\mathcal U\Bigl(\sum_j|v_j|^2/F_j\Bigr)^2.
\tag{24.14}
\]

把 \(a\) 在固定区间端点反射后乘一个固定光滑截断，得到长度 4 的周期 Hilbert 值 \(H^1\) 扩张 \(Ea\)，扩张范数为绝对常数。端点处函数值连续，分段导数在 \(L^2\)，故没有分布型跳跃导数。写

\[
Ea(t)=\sum_{k\in\mathbb Z}a_k e(kt/4).
\]

Hilbert 值 Parseval 与 Cauchy 给

\[
\sum_k\|a_k\|_{\ell^2(F^{-1})}
\le\Bigl(\sum_k(1+k^2)^{-1}\Bigr)^{1/2}
\Bigl(\sum_k(1+k^2)\|a_k\|_{\ell^2(F^{-1})}^2\Bigr)^{1/2}
\ll\sqrt{\mathcal V_a}.
\tag{24.15}
\]

对每个 \(k\)，额外的 \(e(kt_N/4)\) 是**所有行共用**的输出单位模乘子，保留 \(L^4\) 范数。Minkowski、(24.14)—(24.15) 给 (24.13)。证明求导的始终是 \(a\)，不是 \(\psi_j\)。绝对可和的 Hilbert 系数和有限行数也保证在全部 \(t_N\) 取值合法。证毕。

### 3.1 精确的素数分母费用

取 \(\mathcal N=[X,2X]\cap\mathbb Z\)，使用计数测度，

\[
\psi_{pr}(N)=\frac1{XQ}e(-Nr/p),\quad p\asymp Q,\quad r\ne0,
\qquad t_N=N/X.
\tag{24.16}
\]

[Iwaniec, *The large sieve with prime moduli*, Theorem 1 (D. Wolke), (1.3)](https://ems.press/content/serial-article-files/39116?nt=1) 的任意系数版本及对偶性给

\[
\sum_{N\in\mathcal N}\left|\sum_{p,r}v_{pr}e(-Nr/p)\right|^2
\ll Q^2\eta_X\sum_{p,r}|v_{pr}|^2,
\qquad\eta_X=\frac{\log\log(3X)}{\log X}.
\tag{24.17}
\]

准入范围是 \(\#\mathcal N\asymp X\le Q^2(\log Q)^{-8}\)，成立因 \(Q^2=X^{13/10}\)。区间平移只改变列相位，模数使用 \(2Q\) 的版本，常数一致。这里没有用需要额外系数条件的 Theorems 2—3，也不必先删好频率例外。

在 (24.13) 中取 \(a_{pr}^{\rm input}=w_p a_{pr}\)，原 \(F\) 不变，得到

\[
\boxed{
\sum_{X\le N\le2X}|Z(N)|^4
\ll \frac{\log\log(3X)}{X^4Q^2\log X}\,
\Bigl(\sum_{p,r}F_{pr}^2\Bigr)
\left(\sum_p|w_p|^2\int_1^2\sum_r
\frac{|a_{pr}|^2+|a'_{pr}|^2}{F_{pr}}\,d\tau\right)^2.}
\tag{24.18}
\]

这是 R30 所记录的合成形状，额外付一个 \(\log\log X\)，且处理全部非零素数分母频率。投影若原来作用在慢包络 \(a\) 的定义中，就保留该包络及其原 \(H^1\)，外相位不添 \(X\) 导数。若采用平均 \(X^{-1}\sum_N\) 的第四范数，右侧同步再除以 \(X\)。

**来源边界。** (24.18) 对明确的 (24.16) 无条件成立；历史 \(Z_{\rm hi}\) 是否恰为此归一化、其 \(a_{pr}\) 是否是先投影的慢包络，未从 R30 摘要恢复。不能把这两个问题用公式相似替代。R39 提供了核对基本块的逐项起点 (24.4)，没有提供全部删项与高谱合成的等式。

### 3.2 只用零阶最大值不能替代该 \(H^1\)

这不是说 R23 的零阶去相位引理错误；它控制的是每个时刻的行向量范数。它不足以得到变系数的静态大筛合成。

取整数 \(M\)、\(\mathcal N=\{M,\ldots,2M-1\}\) 上概率测度，\(J=\{\lceil M/2\rceil,\ldots,M-1\}\)，\(m=|J|\)。静态列 \(\psi_j(N)=e(Nj/M)\) 正交，所以 \(A_\infty=A_2=1\)。令

\[
a_j(\tau)=m^{-1/2}e(-j\tau),\qquad
F_j=\|a_j\|_{C^1}=m^{-1/2}(1+2\pi j).
\tag{24.19}
\]

这是真正的 \(C^1\) 包络，且 \(\max F/\min F\le2\)。在 \(\tau=N/M\) 取值后，\(Z(N)=\sqrt m\)，因此

\[
\|Z\|_4^4=m^2,\qquad
\mathcal U\left(\sup_\tau\sum_j|a_j(\tau)|^2/F_j\right)^2\le4m.
\tag{24.20}
\]

比值随 \(m\) 发散。即使保留由实际导数定义的 \(F\)，也不能把 (24.18) 中的普通 \(H^1\) 任意换成零阶最大值。该反例不声称这些快速包络是 R10 的实际来源。

## 4. R23 对固定联合物理权的统一扩展

### 4.1 准入类必须写明

令物理数据

\[
\lambda_\alpha=(d_1,n_1,d_2,n_2;z_1,z_2),\qquad
z_i=(|h_i|,D_i).
\]

允许乘子 \(\gamma(\lambda_\alpha)\)，\( |\gamma|\le1\)。它可同时依赖两物理列与**给定的两个内容值**，但不额外依赖 \(p,r,\tau,h_1,h_2\) 或 \(\delta\)。原先允许的任意有界内容选择 \(\sigma(\delta,z_1,z_2)\) 仍可同时存在。

内容 \(z_i\) 虽来自频率，却是已经在 R10 中精确反演的离散指标；这不是任意频率依赖。频率 gcd \(g=(h_1,h_2)\) 未在此准入类中自动恢复，见 §7。

### 引理 24.3：平方尾母估计对这类乘子统一成立

将 (24.2) 的每个平方尾原子乘 \(\gamma(\lambda_\alpha)\)，保持原 \(\sigma\) 和全部内容层。所得共同序列满足

\[
\boxed{\|S_{\square,\gamma}\|_{H^1_\tau\ell^2}^2
\ll_\varepsilon X^{15/8+\varepsilon},}
\tag{24.21}
\]

常数不依赖 \(\gamma\)。输出支撑仍在 \(0<k<4X\)，仍有
\(C_{\square,\gamma,p,r}=p^{-1}\sum_kS_{\square,\gamma,k}e(kr/p)\)。

**证明中的新核查。** 固定原内容值和一个反演层后，两物理列合并成联合系数 \(\Gamma_{m,n}\)，不必等于 \(c_md_n\)。原真素数标签全部聚合时

\[
|\Gamma_{m,n}|\le
\left(\sum_{d_1\mid D_1}\log d_1\right)
\left(\sum_{d_2\mid D_2}\log d_2\right)
\ll (\log X)^2.
\tag{24.22}
\]

指定尾分母支持仍是不同整数集合 \(\mathcal S\subset[V,2V]\)，
\(|\mathcal S|\ll V/T\)，重复素数标签唯一；双尾不重复赋标签。

在 R23 小 \(b\) 段，把其 (23.15) 换成

\[
b_{n,v}=\sum_{\substack{m\asymp U\\m\equiv\bar v\ (n)}}\Gamma_{m,n},
\qquad |b_{n,v}|\ll(1+U/V)(\log X)^2.
\tag{24.23}
\]

其后的 sinc 平方主控、先取绝对值再扩全分子、总近邻与总 gcd 计数都完全保留。故仍得

\[
\sum_{|\ell|\le J}\left|\sum_{m,n}\Gamma_{m,n}e(-\ell\bar m/n)\right|^2
\ll_\varepsilon X^\varepsilon(1+U/V)^2(V^4/T^2+JV^2/T).
\tag{24.24}
\]

R23 大 \(b\) 段固定真标签 \(d\)，在每个逆元类先用 Cauchy，费用仍为 \(1+U/V\)。真正需要的输入平方质量只是

\[
\sum_{m,n}|\Gamma_{m,n}|^2\ll_\varepsilon UVX^\varepsilon/T.
\tag{24.25}
\]

因此固定标签分离框架 \(J+V^2/T^2\ll J\)、对标签的 Cauchy \(T\)、原前因子及大 \(b\) 尾和均未改变。

原核 Fourier 分离只以单位模因子调制 \(m,n,j,h\)；前两个可并入联合 \(\Gamma\)，后两个仍独立调制 \(j\) 和原 \(\beta_h\)。\(\Gamma\) 与 \(j,h\) 独立，故 R23 的乘积频率不等式仍有同一个 \(Z_\ell\)。原普通导数恒等式也不对 \(\gamma\) 求导。

最后，每一 \(a,b\) 层含 \(z_1\mid a,z_2\mid b\) 的至多 \(\tau(a)\tau(b)\) 个内容反演项；先在这些有限项上用 Minkowski，而不把不同 \(z_i\) 的联合权混成一个依赖 \(h\) 的系数。它增加固定除子损失 \(X^\varepsilon\)。全层的 
\(b\le\sqrt\Delta\) 与 \(b>\sqrt\Delta\) 两段仍是

\[
X^\varepsilon\left(
X^2\Delta^{3/2}/T^2+X^3\Delta^2/(B^2T)\right),
\tag{24.26}
\]

即 (24.21)。这里重复列出原费用仅为验证新的准入类，没有登记新的母指数节省。证毕。

### 4.2 原 \(F,Q,w\) 下的统一条件接口

固定历史原参数并只在 \(F_{pr}>0\) 的行上工作。必须先确认实际 \(b_\alpha\) 正是 (24.2) 的慢原子，或逐项给出已经支付的等价分解。定义同一个 Hilbert 空间

\[
\mathscr H=\bigoplus_p H^1([1,2];\mathbb C^{\mathcal R_p}),\qquad
v_\alpha=w_pQ_pe_{r_\alpha}\frac{b_\alpha}{\sqrt{F_{p,r_\alpha}}}.
\tag{24.27}
\]

固定物理乘子模长不超过 1 时，原包络仍给
\(|C_{\gamma,pr}|,|C'_{\gamma,pr}|\le F_{pr}\)。令

\[
M_w=\sum_p|w_p|^2\#\{r:F_{pr}>0\},
\quad E_w(\gamma)=\sum_{p,r}|w_p|^2\|C_{\gamma,pr}\|_{H^1}^2.
\tag{24.28}
\]

**\(M_w\) 是原行权总质量，不含 \(F\) 的质量因子。** 原投影收缩、逐行 \(x^2/F\le|x|\)、Cauchy 给

\[
\left\|\sum_{\alpha\in\mathcal A_\square}\gamma(\lambda_\alpha)v_\alpha\right\|_{\mathscr H}^2
\le\sqrt{2M_wE_w(\gamma)}.
\tag{24.29}
\]

若原 \(\sup_p|w_p|\ll1\) 可用，\(M_w\ll Q^2/\log X\)。由母估计和 R10 素数采样，得到对全部上述 \(\gamma\) 统一的

\[
\boxed{\mathfrak E_\square:=
\sup_{|\gamma|\le1}
\left\|\sum_{\alpha\in\mathcal A_\square}\gamma(\lambda_\alpha)v_\alpha\right\|_{\mathscr H}^2
\ll_\varepsilon X^{127/80+\varepsilon}.}
\tag{24.30}
\]

这是同源条件下的原权接口，投影内部的跨行项已经在同一向量中保留。若历史 \(b_\alpha\) 实际吸入外部 \(U\)，则普通导数不能在 (24.29) 中偷换为协变导数；须先解决 §2—§3 的来源次序。

## 5. 从统一线性族到有符号四列物理掩码

以下所有向量都在**同一个** \(\mathscr H\)，内积取第一变量线性。没有从 \(0\le M\le1\) 推出有符号 Gram 单调性。

### 引理 24.4：付费因子化

若一个配对乘子有精确表示

\[
M(\alpha,\beta)=\int a_\omega(\lambda_\alpha)
\overline{b_\omega(\lambda_\beta)}\,d\rho(\omega),
\quad |a_\omega|,|b_\omega|\le1,
\quad \|\rho\|_{\rm TV}\le\mathfrak C,
\tag{24.31}
\]

则由 (24.30) 及 Cauchy，

\[
\boxed{
\left|\sum_{\alpha,\beta\in\mathcal A_\square}
M(\alpha,\beta)\langle v_\alpha,v_\beta\rangle\right|
\le\mathfrak C\,\mathfrak E_\square.}
\tag{24.32}
\]

有限族中一切交换求和显然合法；无限原频率可先由原 Schwartz 包络绝对截断，再取极限。结论不需要 \(M\) 正定，也不改变原 \(F,Q,w\)。

### 5.1 任意有界物理 gcd 权：随机因子化支付 \(X^\varepsilon\)

设整数标签 \(N_\alpha\) 只依赖准入的 \(\lambda_\alpha\)，且 
\(N_\alpha\le X^C\)，其中 \(C\) 固定。允许例如 \(D_1D_2\)、平方余因子，或固定内容后的本原分母积 \(D_1D_2/(z_1z_2)\)。令 \(f\) 是固定的、与 \(p,r,\tau\) 无关的函数，
\(|f|\le1\)。准确反演

\[
f((N_\alpha,N_\beta))=
\sum_{d\mid N_\alpha,N_\beta}a_d,
\quad a_d=\sum_{e\mid d}\mu(d/e)f(e),\quad |a_d|\le\tau(d)
\tag{24.33}
\]

只是代数起点。新的付费步骤如下：令独立 Rademacher 符号 \(\varepsilon_d\in\{\pm1\}\)，

\[
R_A=\max_\alpha\tau(N_\alpha),\quad
R_B=\max_\alpha\sum_{d\mid N_\alpha}|a_d|\le R_A^2,
\]

\[
A_\varepsilon(\alpha)=R_A^{-1}\sum_{d\mid N_\alpha}\varepsilon_d,
\qquad
B_\varepsilon(\beta)=R_B^{-1}\sum_{d\mid N_\beta}\overline{a_d}\varepsilon_d.
\tag{24.34}
\]

两乘子逐项均不超过 1，属于 §4 的准入类。符号场对全部模数 \(p\) 共同选取，并非每个 \(p\) 任意另选一族系数；因此保留共同母序列。函数 \(f\) 可随 \(X\) 设阈值，但不额外依赖 \(p,r,\tau\)。独立性给

\[
\boxed{
f((N_\alpha,N_\beta))=R_AR_B
\mathbb E\bigl[A_\varepsilon(\alpha)\overline{B_\varepsilon(\beta)}\bigr].}
\tag{24.35}
\]

若 \(R_B=0\)，原掩码恒为零，直接结案。否则因最大约数函数在 \(N\le X^C\) 上为 \(X^{o(1)}\)，
\(R_AR_B\le R_A^3\ll_\varepsilon X^\varepsilon\)。因此

\[
\boxed{
|\mathcal E_{\square,\square;f\circ\gcd}|
\ll_\varepsilon X^{127/80+\varepsilon}
=o(X^{8/5}/\log X).}
\tag{24.36}
\]

任意有限个这类选择相乘，取独立符号并将各一原子乘子相乘，费用仍为 \(X^\varepsilon\)。这包括物理 gcd 大小切分、互素或不互素、无共同大素因子等**确实能写为此类**的标签条件。

这里没有声称除数反演产生 Möbius 相消。关键新增输入是对所有固定联合物理乘子的统一母估计；随机因子化把整个除数族一次性放回该统一输入，避免付全部 \(d\) 的个数。

更一般地，若 \(M=\sum_\eta c_\eta A_\eta(\alpha)\overline{B_\eta(\beta)}\)，只要每个原子所接触的有权指标总量为 \(X^{o(1)}\)，相同随机符号构造即可支付其两侧局部总量的乘积。这可用于已明确的稀疏整除／标签包含排除；没有自动批准任意全局掩码。

### 5.2 物理顺序比较与有限变差

设 \(x(\alpha),y(\beta)\) 是准入的真实物理坐标函数，取值总数不超过 \(M\)。把两侧所有取值共同排序，保留并列，给整数秩 \(s_x,s_y\in\{0,\ldots,M-1\}\)。令 \(P=2M\)，
\(H(t)=\mathbf1_{0\le t<M}\) 于 \(\mathbb Z/P\)。则准确地

\[
\mathbf1_{x(\alpha)\le y(\beta)}
=H(s_y-s_x)
=\sum_{k\bmod P}\widehat H(k)e(-ks_x/P)e(ks_y/P).
\tag{24.37}
\]

这里

\[
|\widehat H(k)|\le
\min\left(\frac12,\frac1{2\min(k,P-k)}\right)\quad(k\ne0),
\quad \sum_k|\widehat H(k)|\ll\log(2M).
\tag{24.38}
\]

每个 Fourier 因子仍是固定物理乘子。真实物理标签个数为 \(X^{O(1)}\)，所以一次比较付 \(O(\log X)\)，固定四次比较付 \(O((\log X)^4)\)。并列边界是准确离散处理，不是连续近似。

有限个区间指标、或总跳跃量 \(V\) 的有限变差线性组合，分别再付其项数或 \(V\)。固定共同因子后的两侧比例比较可以用这个接口；若阈值还随伙伴全部频率变化，不能直接引用它。

### 5.3 尾—主交叉项仍须单列

对两个不同族，上述因子化只能给

\[
|\mathcal E_{\square,\mathrm{main};M}|
\le\mathfrak C\sqrt{\mathfrak E_\square\mathfrak E_{\mathrm{main}}},
\tag{24.39}
\]

其中主包亦须有**同一准入乘子类下的统一能量**。本轮未证明 
\(\mathfrak E_{\mathrm{main}}\) 达到最终预算。因此 (24.36) 结清的是符合条件的尾—尾物理掩码，不是所有含一个尾列的完整四列差。

## 6. 真正的频率交叉行列式：尝试 Schur／几何嫁接后的精确界限

历史 R24、R36、R38 的困难选择包含

\[
\mathbf1_{|h_iD'_j-h'_jD_i|>pS},\qquad S>0,
\tag{24.40}
\]

以及四个此类限制的交。它在 \(D_i,D'_j\) 固定后仍依赖两原子的实际 Poisson 频率，不能吸入 §4 的 \(\Gamma_{m,n}\)。若强行允许任意依赖乘积频率 \(\ell\) 的系数，取
\(\Gamma_{\ell;m,n}=e(+\ell\bar m/n)\)，则所有逆元相位被逐项抵消，原 \(Z_\ell\) 框架已成为另一对象。故“所有有界掩码都可用 (24.21)”是错误量词。

### 6.1 零阈值与正阈值的几何差别

当 \(D,D'>0\) 且阈值为零时，

\[
\det((h,D),(h',D'))>0
\iff h/D>h'/D'.
\tag{24.41}
\]

因此作为有限矩阵它具有三角选择形式。但这些秩仍依赖频率，§5.2 的物理乘子统一界并不因此自动适用。

当阈值 \(c=pS\ne0\) 时，在连续物理列空间令
\(\Sigma_c=\{(v,v'): \det(v,v')>c\}\)。固定边界点 
\(\det(v,v')=c\)，把第一列改成 \(v+t v'\)。它仍在同一边界纤维；相对于第二变量的法向量为

\[
(-D,h)+t(-D',h').
\]

两个法向量的行列式等于 \(tc\ne0\)。两个分量梯度都非零，所以边界横截，却不满足共同纤维法向平行。

[Parcet–de la Salle–Tablate, *The local geometry of idempotent Schur multipliers*](https://arxiv.org/pdf/2312.02895)，Theorem A：横截光滑边界的局部 Schatten \(s\) 乘子有界性（\(1<s\ne2<\infty\)）等价于这种零曲率条件，并等价于局部三角表示。应用上面的法向计算，\(\Sigma_c\) 在 \(c\ne0\) 时不具有该通用局部有界性。

**可用的停止结论仅是：**不能从“硬窗的值为 0/1”“边界光滑”或“每个固定伙伴是一个区间／半平面”推出一个与网格无关的通用 Schur 常数。外部定理没有给当前算术有限网格的增长率；它不排除 \(X^\varepsilon\) 或固定对数幂的专门估计，也不证明实际 Goldbach 相关有下界。

### 6.2 当前可量化的新门

先有一个结构门：若在相同准入物理数据 \(\lambda_\alpha,\lambda_\beta\) 下改变实际频率 \(h_i,h'_j\)，会使掩码值改变，则**仅由这些物理数据的一原子函数组成的 (24.31) 根本不能表示该掩码**，无论愿意付多少费用。因为该式右侧只取决于这两个物理数据。此时必须先在实际受限支持证明掩码降为物理条件，或把准入类扩大到已经证明统一母估计的新频率乘子类；单纯优化物理因子化的费用不能越过这个门。

结构门通过后，要通过 §5 的路径完成实际尾—尾掩码，还须使该表示的总费用满足例如

\[
\mathfrak C_X\le X^\eta,\qquad \eta<1/80
\tag{24.42}
\]

并为母估计的任意小 \(\varepsilon\) 和对数留下余量。因为
\(8/5-127/80=1/80\)。现有通用有限矩阵分解会付维数或频率标签个数；本轮没有获得 (24.42)。用仅有的逐伙伴有限变差忽略这个外层费用，不构成新界。

## 7. 停止信号与下一次重开的充分条件

| 路径 | 本轮已证内容 | 严格停止信号／重开条件 |
|---|---|---|
| 外相位留在合成基底 | (24.13)、(24.18)，保留普通慢 \(H^1\)，仅多 \(\log\log X\) | 原 \(Z_{\rm hi},a_{pr}\) 的归一化、相位／投影次序仍未逐项识别；需实际等式，不能只引用 R30 摘要 |
| 先相位后原固定投影 | (24.9)—(24.11) 给准确交换子及 \(X\) 级反例 | 必须证实际交换子作用很小，或证明原物理合成确属另一顺序；不能更换 \(Q\) 后称已完成 |
| 改用零阶最大值 | R23 零阶行范数引理仍有效 | (24.19)—(24.20) 否定把它一般性替换进 R30 四阶合成 |
| 联合物理选择 | (24.21) 对固定联合物理系数统一成立 | 不允许新增 \(p,r,\tau,h\) 依赖；内容指标只按已反演方式准入 |
| 物理 gcd／顺序四列选择 | 同源条件下，尾—尾 (24.36) 与固定有限比较可支付 | 完整原 \(W_\alpha\) 仍待识别；尾—主需 (24.39) 的统一主包输入 |
| 频率 gcd \(g=(h_1,h_2)\) | R10 (10.28) 是准确变换 | 它会使行变成 \(r\overline{gd}\) 并把序列长度改为 \(Xgd\)；未证明与 §4 全内容／联合权同时准入且原 \(F\) 费用不变，不能把它当物理标签 |
| 四个正阈值交叉行列式 | 连续 Schur 通用常数入口已精确排除 | 需要实际有限算术网格上的 (24.42) 或新的联合频率母估计；Schur 定理不自动给该定量界 |
| 完整 R39 中心化／Vaughan 恢复 | 基本 (24.4) 相位、归一化可逐项核 | 额外自由变量截断、三项中心化、素数幂及旧删项均须逐项回接 |

最终状态：新增了能实际使用的**慢包络合成定理**、**联合物理乘子统一性**及**同一 Hilbert 空间中物理 gcd 掩码的低费用因子化**。仍未得到历史全部来源的等式，也未得到频率四列硬掩码、主包或全局逐偶数负部第四矩。不得据此登记“强哥猜已证明”或“最终平方尾已全部付清”。

## 8. 可复现证书与来源

`spectral_round24_certificate.py` 仅检查：基本块反射／归一化的有限整数恒等式、秩一交换子代数、随机 gcd 因子化、联合系数逆元聚合、有限秩比较的 Fourier 展开、零阶合成反例和正阈值法向不平行。它不证明渐近大筛、Schur Theorem A 或缺失的历史来源。

`spectral_round24_sources.json` 登记本轮实读旧源的路径、哈希及三个外部原文的精确位置。所有新文件独立于 R23；旧母能量和证书保持冻结。
