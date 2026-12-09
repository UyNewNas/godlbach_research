# 路线 1 — 状态与证明义务

**截至 2026-11-29：强/二元 Goldbach 结论仍未证明。** 本目录是研究过程的工作档案，所有新提出的估计都需要独立核验。把某一轮的“已控制”“可删除”“精确公式”理解为该会话中的推导结论，**不代表已完成同行评审或计算机形式化认证**。

## 原始目标与条件

对非负对称中央权 `f`，希望证明所有充分大偶数 `N` 的非零加权素数配对。记

$$G_f^{\dagger}(N)=\frac1N\sum_{p+p'=N,p\ne p'}(\log p)(\log p')f(p/N)f(p'/N),$$
$$Y_N=G_f^{\dagger}(N)-c_N\mathfrak S(N),\qquad u_N=Y_N/[c_N\mathfrak S(N)].$$

若某个坏偶数无加权表示，则 `u_N=-1`。一个充分条件是对足够大的二进区间有

$$\sum_{X<N\le2X,\,2\mid N}(u_N^-)^4<1.$$

此严格负部界**尚未证明**。文献及显式公式的调用多数以 Dirichlet GRH 为条件，且会话内的推导不能代替引用定理的假设检查。

## 最近收敛的工作接口

固定临界盒参数为

$$K=X^{1/20},\quad Q=X^{13/20},\quad P=X^{7/20},\quad T=X^{7/40},\quad M=X^{1/2},\quad L=\log X,\quad\ell=\log(2L).$$

真实原子权为

$$b_\alpha(t)=\Lambda(d_1)\Lambda(d_2)\mu(n_1)\mu(n_2)W_\alpha(t),\qquad D_i=d_in_i,\quad t=N/X.$$

经过一系列分解，研究会话提出的物理接口为

$$\|Z_{\mathrm{res}}\|_4^4\ll L^{-1}+K^2L\left(\frac{\mathcal V}{XQ}\right)^2,$$

从而当前固定临界盒的一项**待证**充分目标是

$$\mathcal V\ll\frac{XQ}{KL}.$$

在使用完整行权和谱投影的讨论里，最新未控的有符号部分位于本原基底对 `(V_1,V_2),(V_1',V_2')` 的相关，其中

$$G=\gcd(V_1V_2,V_1'V_2'),$$
$$P^+(G)<K^2L^3,\qquad G<K^3\exp(4L/\ell).$$

需要证明该真实配对的正部不超过 `O(XQ/(KL))`。这是**证明义务，不是结论**。

## 核验清单（未闭合）

- **原始权重**：补齐实际 Poisson 振幅 `W_alpha(t)` 的逐变量解析表达、傅里叶缩放/测度、每次 dyadic 分解以及可分离性证明；只知道频率方向 Schwartz 衰减和 `C^1_t` 包络，不足以证明沿 `n,D` 的 Möbius 抵消。
- **算术输入**：逐一核对引用的中央 Goldbach 均方、Shiu 型算术级数估计、GRH 显式公式及素数模好频率大筛的精确假设和常数均匀性。
- **实值与中心化**：保持 `p-1` 而不是活跃行数作中心化分母；硬区间 `N\in(X,2X]\cap2\mathbb Z` 的归一化，移动参数 `t=N/X`，以及同/异号频率项都须核对。
- **误差累计**：对每个轮次新删的原子、模数、配对和谱子空间，区别 `L^4` 范数删除、能量配对族估计与有符号第四矩差，避免错误交换掩码与谱投影。
- **核心缺口**：真实双 Möbius 本原基底协方差缺乏所需的负向或高谱上界；即使某固定盒闭合，也需覆盖其余盒、合数模数和全部偶数。

## 档案来源与完整性

- `round_01.md`：仅恢复早期轮次要点，非原文。
- `round_02.md`–`round_34.md`：根据本研究会话目前可访问的助理回复重建要点、关键公式和开放问题，未复制完整长回复。
- `round_35.md`–`round_38.md`：新增研究轮次，包含可直接证明的有限维/整数格引理，以及依赖前轮待验算术估计的条件性改进。
- 没有把 Chen 单侧、Ratios 路线或 Lean 形式化工程混入该路线。
- 修订时应追踪每项新增证明的原始来源与严格状态；如获取更完整的对话导出，可在不改轮次编号的前提下补充原文及审计记录。


## Round 35–38：新增结构及证明状态

**Round 35 的直接可证引理**：若当前高谱投影为 $Q_p=I$ 或 $Q_p=I-uu^*$，则对任意 d，

\[
\sum_{\alpha,\beta:\ d\mid N_\alpha,N_\beta}
|\langle\Phi_{p,\alpha},\Phi_{p,\beta}\rangle_{H^1}|
\le4\sum_r F_{pr,d}^2/F_{pr}.
\]

若 $G\ge H$ 且 $P^+(G)<R_0$，必有 $d\mid G$ 满足 $H\le d<HR_0$。这两个结论不需要 Goldbach 猜想或 GRH。**但**利用它们把平滑 gcd 阈值改为 $K^3\exp(4L/\ell)$，仍以前轮尚未独立验收的复合因子标记行界为条件。

**Round 36 的直接可证引理**：对同一模 p 的行 r，选整数基 $B_{p,r}$，写两个原子列阵为 $V=BM,V'=BM'$，则

\[
E_{ij}=\det(v_i,v'_j)/p,\qquad E=M^TJM',\qquad \det E=gg'kk'.
\]

固定第一个原子时，E 的每列必须落入指标 $|gk|$ 的对偶整数格，且它唯一重建第二原子的物理列。对非零 $\delta$，有

\[
\#\{E\in M_2(\mathbb Z):|E_{ij}|\le H,\det E=\delta\}
\ll H^2\sigma_{-1}(|\delta|).
\]

这是**抽象整数矩阵计数**，尚不能直接控制真实 Möbius 权下的剩余相关。新的明确进攻点是合法 E 的薄平行四边形支撑及其真实权重。

**Round 37 的直接可证改进**：对任意中心对称平行四边形 $\mathcal K$，面积为 $S$，任意非零整数 $\delta$，

\[
\#\{(v,w)\in(\mathcal K\cap\mathbb Z^2)^2:\det(v,w)=\delta\}
\ll S\sigma_{-1}(|\delta|).
\]

证明依赖两个可直接验算的步骤：长短矩形中按较短坐标行的 gcd 分组，以及二维 Minkowski 第二定理。应用到模 p 的真实物理列盒及固定 $\delta=g'k'$，得到

\[
\#\{\text{第二原子的合法物理列对}:\det V'=p\delta\}
\ll ZP\sigma_{-1}(|\delta|).
\]

这比 Round 36 的正方盒候选计数省一个 $ZP$ 因子，**但它仍然只计算整数候选，并未控制实际 $\Lambda\mu W_\alpha$ 的带符号谱能量**。

此外，物理列内容 $z_i=\gcd(|h_i|,D_i)$ 精确满足 $z_1z_2\mid gk$。除去内容后，本原交叉矩阵 $e$ 满足 $\det e=\kappa\kappa'$，以及模 $|\kappa|$ 的行比例、模 $|\kappa'|$ 的列比例同余，比例系数为单位。这些是下一轮可以直接施加的必要算术条件。

**下轮优先级**：按 $(\kappa,\kappa',a,a')$ 和真实薄平行四边形分层；验证 $W_\alpha(t)$ 沿相应整数纤维的变差；重新验收 Round 34 的标记行界。不能将固定行列式候选数替代真实 Möbius 抵消。


## Round 38：精确 SL₂ 正规形、gcd 筛选和真实逆元和

**直接可证的代数事实**：对同一素数模 p、同一输出行 r 的两组**本原物理列**，令其列阵行列式分别为 $\kappa,\kappa'$，则存在单位斜率 $a\bmod|\kappa|,\ a'\bmod|\kappa'|$ 和 $F\in SL_2(\mathbb Z)$，使

\[
e=R_a^TF R_{a'},\qquad
R_a=\begin{pmatrix}1&a\\0&\kappa\end{pmatrix},\quad
R_{a'}=\begin{pmatrix}1&a'\\0&\kappa'\end{pmatrix}.
\]

写 $F=\begin{pmatrix}x&y\\z&t\end{pmatrix}$，有 $xt-yz=1$ 且 $x=e_{11}$。于是

\[
\gcd(e_{11},e_{12},e_{21},e_{22})=\gcd(e_{11},\kappa,\kappa'),
\qquad yz\equiv-1\pmod{|x|}\quad(x\ne0).
\]

已证明固定单位斜率的完整充要整除条件，见 round_38.md。一个仅有正确 $\det e=\kappa\kappa'$、但整体内容错误的候选矩阵可被严格排除。有限枚举脚本 verify_round_38.py 已在当前环境运行，通过 16,704 组分解以及一个物理整数例子；测试仅验证代数。

**后续数学任务**：明确真实 Poisson 权沿参数 $(y,z)$ 的变化、保留实际 $n_i$ 的 Möbius 因子，证明受真实物理盒约束的逆元曲线

\[
z\equiv-\bar y\pmod{|x|}
\]

上的带符号相关。普通 Weil–Estermann 完整 Kloosterman 界不足以直接处理这种非独立 Möbius 权。仅有频率方向 Schwartz 和时间 $C^1$ 上界，不能从逻辑上推出变量 n/D 方向的消去（详见 round_38.md 的反例审计）。

**证明边界**：此正规形目前只处理谱展开中的同频率对角行和；如果舍弃 rank-one 低模相减项，则得到的是比 $\mathcal V$ 目标更强的充分条件，不能声称等价。Round 34 标记行界以及 $\mathcal V\ll XQ/(KL)$ 仍未证明，Goldbach 仍未解决。

