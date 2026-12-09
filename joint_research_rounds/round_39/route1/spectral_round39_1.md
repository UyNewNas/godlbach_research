# 39.1 谱线：非退化格点计数直接支付全部近 delta 素数幂硬配对；物理低模与归一化审计

日期 2026-12-09。数学/Git 基线 57e897e9de655ff0d0614372f54eb845bc51850e（R38）。用户要求 60/40 研究重点（不是实测算力）；只推进谱线、Ratios，导子/P5/P7/四元数冻结。全局 NOT_PROVED。取消的旧 R37–50 不继承。

## 1. 声明域及新结论

完整沿用 R32 (32.1)–(32.4)、R36 (36.3)–(36.4) 的 canonical matching、共同固定 ND 窗、原真实 Lambda(d) mu(n)、原完整 F/Q/Z_p、varpi_p=nu(p)/(X sqrt p)、V_nu=sup|varpi_p|。两侧 T_i~X^(7/40), M_i~X^(1/2), B_i~X^(27/40), H_i,L_i~X^(13/40), p~Q=X^(13/20), L_i=p/H_i。R37.1 及 R38.1 的同源供应在其声明域内继承，不重证。近 delta 匹配子源 A：原 D_i=d_i n_i~B_i, h_i/D_i ≡ r mod p, p∤h_iD_i, 0<|h_1 D_2-h_2 D_1|=p|delta|<=p Delta, Delta=X^(3/20)(log X)^6。保留真实权、所有原内容和物理掩码；仅在非负上界扩大支撑。令 P 为 A 中至少一个 d_i=q^k, k>=2, q prime 的实际原子（两边同时为素数幂只计一次）。本轮证明，对于任意固定、时间无关的原子配对掩码 |M(alpha,beta)|<=1，包括原四硬窗，
\[
\boxed{|\mathcal G_{\mathrm{P}\leftarrow\mathrm A}|
\ll_\epsilon V_\nu^2 X^{121/80+\epsilon}.}\tag{39.1.1}
\]
对 P 在另一侧亦成立。此结论覆盖 R38.1 未支付的纯素数幂近 delta 尾及含任意素数幂的近 delta 配对。不要求纯素数幂具有 R23 的真重复素数母估计。没有覆盖 delta=0、远 delta、非匹配中心化项、未恢复的历史任意频率删点或全部双 Möbius 协方差；同样不能把整个 V 视为已付。本轮另在明确 R24 (24.16) 合成中精确支付全行秩一相减的物理输出，并核对它和 R39 (P8) 原物理归一化的差别。

## 2. 近 delta 子源正行包络：非零行列式迫使盒中有两个方向

设 L_f=X^(13/40)（不是 log X）；对任意固定小 zeta>0 暂截频率 |h_i|<=C L_f X^zeta。原固定 Schwartz 窗在所有固定普通时间导数阶具有统一衰减 (R39 P11)，因此删去至少一条频率超此截点的真实原子，可在绝对 C1 总量上做到 O_A(X^-A)，每个 p 一致，任意固定 A。证明：先去掉匹配、delta、mu 等限制，d,n 正标签至多 O(B_i)，Lambda 权<=log X，原 1/(p tau) 有界，h 的完整衰减级数为 O(L_f)，超截点尾再乘 X^(-(J-1)zeta)；预选 J 足够大压过所有固定幂。原外相位不进入 C1。由于 F_min>=W/(p-1)^2>>X^(1/20)、Z>=c p²/W，另一侧包络<=K F，这个小量在后述同一原核下仍可任意省幂；未重定义 F/Q。以下为截断部分，最终吸收 zeta、固定对数于 epsilon。

对每个固定 p,r，所有物理列 (D,h) 位于同一个二维整数格 Lambda_r={(D,h): h=rD mod p}，并在矩形 [-U,U]×[-V,V] 中，U=C X^(27/40), V=C X^(13/40+zeta)。缩放至 [-1,1]^2，格行列式 d_lat=p/(UV)。若该行存在 A 原子，则盒中有两个线性独立格点，因为其内部行列式非零。取缩放格的非零最短 sup 向量 w，长度 lambda，必有 lambda<=1。至少一个盒内格点 v 与 w 独立，因此
\[
d_{\rm lat}\le|\det(w,v)|\le 2\lambda.
\]
R37.1 §4 的自足 primitive 格线计数给盒内点数 <=1+2/lambda+12/d_lat<=1+16/d_lat。由于 UV/p~X^(7/20+zeta)>>1，参加非零内部行列式的行中物理列数 O(UV/p)，即
\[
\boxed{\#\{\text{候选物理列}\}\ll X^{7/20+\zeta}.}\tag{39.1.2}
\]
若盒内只有一条方向，近 delta 源本来为空，不把全行所有点误用此上界。这里用的是同一个行格；两侧固定比例不同的盒可包含在同一较大矩形中。

对每个固定 (h,D)，其同一原子伙伴满足 hD'-h'D=p delta，0<|delta|<=Delta。内容 g=gcd(h,D) 与 p 互素，故 g|delta、g<=Delta；每个 delta 的整数解沿原 primitive 方向，D' 在长度 O(B) 的固定比例窗中至多 O(g) 个，所有可用 delta 至多 O(Delta/g)，总伙伴数 O(Delta)。此是 R28 Lemma 28.1 的实际两侧应用。R38.1 §5 已核完整 Lambda 物理列标签重数 O(1)（每个基素数幂窗内最多固定个，最大幂乘积整除 D）。真实原子 C1 cap O(log² X)，因 H1 H2/p~1。设 A_r=sum_{alpha in A,row r}||b_alpha||C1，P_r 类同；均为**原子子集的正包络**，原 F 不变。于是
\[
A_r\ll_\epsilon X^{1/2+\epsilon},\quad P_r\le A_r,\quad A_r\le K F_r
\tag{39.1.3}
\]
对每 p,r 一致（含刚付的 Schwartz 尾）。其中 7/20+3/20=1/2。此 cap 不等于完整预匹配 F 的 cap X^(.7)。

## 3. 真素数幂标签的全行稀疏性

d=q^k~T, k>=2 的数目 O(sqrt T log X)；每个 d 有 O(M) 个 n。对固定物理侧，每 p 的 PP 物理标签总数（未按行分配）至多 O(sqrt T M L_f X^zeta log X)，因每条 h 唯一决定 r，且 p∤D。每条的实际伙伴总数 O(Delta)，另一侧完整 Lambda 标签重数 O(1)。因此至少一侧 PP 的原包络
\[
\boxed{\sum_rP_r\ll_\epsilon B T^{-1/2} L_f\Delta X^\epsilon
\ll X^{17/16+\epsilon}.}\tag{39.1.4}
\]
两侧 PP 的并集只用非负上界加两次。该稀疏性不是 R23 的 q²|n_residual；没有向实际 mu(n) 加平方整除。

## 4. 真实硬配对的直接原核费用

固定 p 的 Gram 原子 v_alpha=varpi_p Q_p e_r b_alpha/sqrt(F_r)。由 ||b||H1<=sqrt2||b||C1、Q_p=I-gg*/Z, g_r=F_r^-1/2，准确保留恒等部分和秩一项，任意 |M|<=1 有
\[
|\mathcal G_{P\leftarrow A,p}|
\le 2|\varpi_p|^2
\left(\sum_r P_r A_r/F_r+
Z_p^{-1}(\sum_rP_r/F_r)(\sum_s A_s/F_s)\right).\tag{39.1.5}
\]
Q=I 时第二项删掉。没有使用掩码正定性、配对单调性或聚合核相消。

R32 (32.33),(32.37) 在固定 tau* 的好行 G 给 F_r>>B1 B2/p~X^(.7)。完整坏事件 B=U_p\G（不是只含坏高行）由 R37.1 (37.1) 的逐行中小尾和 R36 (36.2) beta=4/25 推出 |B|<<X^(183/800+epsilon)：同一证明只使用 R_{>Z0}>U_i/4，不需要 F>Y，故此量词确实覆盖低行。Z_p>=c p²/(B1 B2)，故 Z_p^-1<<X^(1/20)。在 G 上由 (39.1.3),(39.1.4)
\[
\sum_G P_r A_r/F_r\ll X^{17/16-1/5+\epsilon}.
\]
在 B 上用 A_r/F_r<=K，得
\[
\sum_B P_r A_r/F_r\ll X^{1/2+183/800+\epsilon}.
\]
模数个数 O(X^(13/20))，两项总指数分别 121/80=1.5125 和 1103/800=1.37875。

秩一项不能当作同一行。分别计算
\[
\sum_rP_r/F_r\ll X^{17/16-7/10+\epsilon}+X^{183/800+\epsilon}
\ll X^{29/80+\epsilon},
\quad
\sum_r A_r/F_r\ll X^{13/20+1/2-7/10+\epsilon}+X^{183/800+\epsilon}
\ll X^{9/20+\epsilon}.
\]
乘 Z_p^-1 及模数个数，总指数为 13/20+1/20+29/80+9/20=121/80。缩小中间 epsilon，证得 (39.1.1)。所有估计保留实际 varpi_p²，未假定 V_nu 有界。此证明独立于纯 PP 母序列，且在原全体行归一化上完成，不重新投影。与 R38.1 的指定真重复素数尾合并，在其各自近 delta 声明域内所有真重复素数或高次素数幂尾与完整近 delta 主侧的配对均可按原局部门 8/5 支付。不能据此领取历史全部尾的来源等式或整个 V。

## 5. 全局合成：原秩一删除可直接在物理相位上结算（明确接口）

R24 (24.13)–(24.18) 的明确合成使用计数测度，输入 a_{pr}(tau)，输出 (XQ)^-1 sum w_p a_{pr}(N/X)e(-Nr/p)。历史实际 a 和 w 尚未从旧 R30 摘要恢复。仅在如下明确接口中：真实慢行 C_p(tau) 满足 |C_r|,|C_r'|<=K F_r，且 a=F^{1/2}Q F^-1/2 C（相位留外部）。这个 a 的 V 确实等于原投影 Hilbert 能量（带相同 w）。由原 Q 精确有
\[
a_r=C_r-\ell_p,\qquad
\ell_p=Z_p^{-1}\sum_s C_s/F_s .
\tag{39.1.6}
\]
F 保持原完整预匹配包络。对完整源 |\ell_p|<<p/Z_p<<X^(7/10)；若 C 是近 delta 子源，由 (39.1.3) 和坏行数，|\ell_p|<<X^(1/2+epsilon)。令 W_*=sup|w_p|，不是未审计的 V_nu。秩一物理输出的**准确**公式
\[
Z_{\rm lo}(N)=(XQ)^{-1}\sum_{p\asymp Q}w_p\ell_p(N/X)c_p(-N),
\qquad
c_p(-N)=\sum_{r=1}^{p-1}e(-Nr/p)=p1_{p|N}-1.
\]
充分大 X 时 p~X^.65>sqrt(2X)，任意 N in [X,2X] 至多有一个这样的素因子。于是 |\sum_p w_p ell_p c_p|<=O(Q W_* sup|ell_p|)；既包含 p∤N 的全部模数，也保留 p|N 的单个大值。原低模物理输出点值 O(W_* X^(-3/10))（完整源），近 delta 为 O(W_* X^(-1/2+epsilon))。计数第四矩分别
\[
\boxed{\sum_{X\le N\le2X}|Z_{\rm lo}(N)|^4\ll W_*^4 X^{-1/5},
\quad
\sum |Z_{\rm lo,near}(N)|^4\ll_\epsilon W_*^4 X^{-1+\epsilon}.}
\tag{39.1.7}
\]
这是一个直接绕开原低模 Gram 费用的物理消费者，但仅在全 r 非零行均参与最终合成、相位在 Q 外、a 按 (39.1.6) 恢复且使用 R24 的明确外权时成立。若最终物理输出另删部分 r 或另乘 r 依赖幅度，Ramanujan 求和不能免费沿用；四硬掩码 Gram 的局部估计也没有被此式替换。

### 5.1 全局归一化：不能免费识别 W_* 与 V_nu

本轮重新实读 archive R24 spectral_source_snapshots/route1_round_39_poisson_appendix.md P4/P6–P8/P11 与 R24 (24.16)–(24.18)。R32 的 canonical b 已含 1/(p tau)，C=sum b。R39 P8 的原未投影基本物理匹配项由逐项恒等式为
\[
Z_{39,\rm match}(N)=\sum_p(\nu(p)/X)\sum_r C_{pr}(N/X)e(+Nr/p).
\tag{39.1.8}
\]
正号改负号需同时反射原物理标签。若直接把同一 C 当作 R24 a 且不另作缩放，要使 (XQ)^-1 w_p = nu(p)/X，就需 w_p=Q nu(p)，而不是自动 w_p=varpi_p=nu(p)/(X sqrt p)。此处只是对两份明确表达式的系数比较，不声称历史最终 Z_res 就是其中之一或归一化必然错误；历史可能有未恢复的整体/逐模数缩放或不同 a。若使用 w=varpi 又沿用该 C，会改变原物理对象。故 (39.1.7) 的 W_* 不能替换为 V_nu 后宣布 R39 全局已付。R38.1 的 canonical U ~X^(27/10)/log X 与计数四阶预算审计也依旧只在明确的 R24 合成中成立；当前原未付的是完整真实 signed C 的物理合成，以及历史实际 U/F/nu/a/W_alpha 映射。没有重复做旧的正行包络优化。需要真实历史来源或从原 Goldbach 分解重新恢复，不允许从公式相似猜测。

## 6. 停止与重启

停止：近 delta PP 母序列不再作为该已付局部硬配对的必经节点；停止重复优化 37.1 坏行、38.1 PP 正行和 39.1 PP 绝对硬窗。保持原有局部门 8/5 和 R38.1 计数四阶门（在指定合成中 13/10 能量指数），没有改原目标。重开：实际历史逐原子映射与物理权、剩余 delta/中心化/双 Möbius 有符号项；若获得 (39.1.6) 同源外权，则物理低模已可独立使用 (39.1.7)，否则保留条件；不能将原外部 GRH 等假设注销。继续冻结其它三路线，原 R37.3–37.5 重启信号不变。

核验：check.js 实际执行，精确整数格点、非零独立方向、伙伴数、原核矩形、Ramanujan 余类和指数账本；不代替渐近证明。几何引理复用 R37.1/R28 自证，原核为有限代数。未运行 Lean、独立第二审查或人类同行评审；未完成历史 SOURCE 或强 Goldbach。
