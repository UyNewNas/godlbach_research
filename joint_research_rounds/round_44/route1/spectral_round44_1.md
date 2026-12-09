# 44.1 真实方向谱线：短本原倍数零行列式的跨素数模数相消

日期 2026-12-09。数学与 Git 基线 d6acea9f3d3c07e8a97c0c4e3372b30ce3e0facd。只推进谱线与 Ratios，60/40 为研究重点而非实测算力；其它三路线按 R37.3–37.5 原条件冻结。全局 NOT_PROVED。

## 1. 声明域与新物理付款

沿用 R32 (32.1–4)、R36 (36.3–4)、R40.1 的完整可分离固定光滑 canonical matching、共同 ND、真实 Lambda(d)mu(n)、原 F,Q,Z_p、R42.1 恢复的固定平滑非负模数权 nu_H(p)=c_H H^-1 omega(p/H)，H=X^(13/20)。历史完整同源绑定仍 OPEN。物理尺度 H_i~X^(13/40)，B_i~B=X^(27/40)，频率尺度 L_f=X^(13/40)，T_i~X^(7/40)，M_i~X^(1/2)。此处 L_f 不指 log X。所有窗口固定，p~H；保留完整非零匹配外相位 e(Nr/p) 和原 1/(p tau) 原子归一化，tau=N/X。

零行列式原子唯一写成 (h_i,D_i)=k_i(a,b)，a!=0,b>0,gcd(a,b)=1,k_i>0，D_i=d_i n_i。设 K=B/b（固定代表尺度，与 p 无关），K<=X^(9/50) 的子源为 O_short。实际 k_i~K。令 C^sh_{pr}(tau) 为此真实子源的带符号行和，定义
\[
Z_{\rm sh}(N)=X^{-1}\sum_{p\sim H}\nu_H(p)\sum_{r\ne0} C^{{\rm sh}}_{pr}(N/X)e(Nr/p).
\]
本轮证明对每个固定 epsilon>0，
\[
\boxed{\|Z_{\rm sh}\|_\infty\ll_\epsilon X^{-1/160+\epsilon},\quad
\|Z_{\rm sh}\|_2^2\ll_\epsilon X^{1/100+\epsilon},\quad
\sum_{X\le N\le2X}|Z_{\rm sh}(N)|^4\ll_\epsilon X^{-1/400+\epsilon}.}\tag{44.1.1}
\]
范数均为计数测度。原 Q 恢复 a=F^(1/2)QF^(-1/2)C 的版本也成立（§5）。这是全部行上的实际零行列式子源，不只是稀疏坏行；借 R43.1 可减去原固定坏行得到好行上的相同子源付款。不将任意额外非分离历史掩码或全部零行列式视为已付。完整长倍数 K>X^(9/50)、非零 delta 主体、历史 SOURCE、真实负部及所有条件输入仍 OPEN。

## 2. 原真实系数的逐方向 p 光滑变差

按 R40.1 §4.2 令
\[
S_i(a,b;p,\tau)=\sum_{k_i:\,bk_i\asymp B_i}\sum_{d_i\mid bk_i}
\Lambda(d_i)\mu(bk_i/d_i)\rho_i(d_i/T_i)\eta_i(bk_i/(d_iM_i))
\widehat F_i(ak_i/p;bk_i,\tau),
\qquad W_{ab}(p,\tau)=S_1 S_2/(p\tau).
\]
D_i 的固定窗、真实标签、Mu 和 Lambda 不依赖 p；实际 F_i(k;D,t) 在 P6 的固定窗口。此和不需要 Mertens 相消。只在 p∤ab 的实际模数上使用它；k_i~K<=C X^.18<p，因而 p∤k_i。对于连续 p∈[H/2,H]，同一个表达式定义光滑幅度；其中 sum_{d|D, d~T, Lambda(d)!=0}1=O(1) 由 R38.1 §5 的完整素数幂重数论证。若 p|b，则实际原 d_i,n_i 均小于 p，无法有 p|D_i，故无实际原子。p|a 在下述固定小频率截断内不出现。

由原 P11 的统一 Fourier 衰减及 p∂p 作用于 Fourier 变量等于 -xi∂xi，p∂p 的固定阶和 tau 导数同样具有任意固定 Schwartz 阶（频率因子由提高阶数吸收）。H1 H2/p~1，故
\[
|W_{ab}|+|p\partial_p W_{ab}|\ll_A K^2(\log X)^2(1+|a|K/L_f)^{-A}.
\tag{44.1.2}
\]
对每个固定 tau∈[1,2] 一致。p∂p 不作用于真实离散标签。按 dyadic K（最小 K 有固定正下界）、J~1+|a|K/L_f 分层；固定层 b~B/K，0<|a|<<L_f J/K。b 与 a 的计数至多 O(B L_f J/K²)（两界皆至少固定正数，空层略去）。因此所有方向的 W 绝对总 cap 为 O(X log^3 X)，J 的任意固定幂可被 Schwartz 吸收。若 J>X^zeta（固定小 zeta>0，如 1/1000），用足够高固定 A 将整个物理尾付为任意负幂，且可对 tau 一阶导数做同样估计。剩余 |a|<<X^(.325+zeta)<p，故 p∤a。没有删实际频率尾而不付款。

## 3. 新的真实跨模数相消：加法互易、约分与素数逆元和

对 p∤b 且 gcd(a,b)=1，有准确互易
\[
e(Na\overline b/p)=e(-Na\overline p/b)e(Na/(bp)).
\tag{44.1.3}
\]
后一个相位沿 p 光滑，p∂p 导数大小 O(1+J)，因为 X L_f/(BH)~1。固定 N,a,b,tau=N/X，令
\(V_{ab,N}(p)=\nu_H(p) W_{ab}(p,\tau)e(Na/(bp))\)。
固定平滑 omega 及 (44.1.2) 给
\[
\sup|V|+\int_{H/2}^H|V'(u)|du\ll_A H^{-1} K²(\log X)^2 J^{-A}.
\tag{44.1.4}
\]
提高原 Schwartz 阶已支付相位变差。这个关键性质只适用于完整固定光滑原子和 p 无关的方向选择，不能直接应用于原好行选择器；因此先估全行，后减已付坏行。

对每个固定 N，g=(N,b)，q=b/g。取 G=X^(1/160)。先支付 g>G 的实际方向：每个 dyadic K 层
\[
\#\{b\ll B/K:(N,b)>G\}\le\sum_{d\mid N,d>G}\lfloor CB/(Kd)\rfloor
\ll_\epsilon (B/K)X^{-1/160+\epsilon}
\]
（tau(N)<<_epsilon X^epsilon）。乘 a 数、(44.1.2)、sum_p nu_H(p)<=1 及 X^-1，J,K 求和，总点值 O_eps(X^-1/160+eps)。这里没有假设 N 的因子分布，也没有把 gcd 约分丢掉。

对 g<=G，q>=c X^(27/40-9/50-1/160)=c X^(391/800) 且 q<=C X^(27/40)。注意 391/800=.48875> (13/20)*(3/4)=.4875；上界 .675<(13/20)*(4/3)=.866666...。故对 t∈[H/2,H] 的真实素数前缀有严格幂余量满足 t^(3/4)<=q<=t^(4/3)，同时 gcd(-Na/g,q)=1，因 gcd(a,b)=1。相位 e(-Na inverse(p)/b) 精确约为 e_q(-(Na/g) inverse(p))。原排除 p|b 而 q 只排除 p|q；可能多出的素数 p|b,p∤q 至多 O(1) 个（b<=C X^.675,p~X^.65），直接另付 O(1)。

实际核读 Fouvry–Shparlinski, On a ternary quadratic form over primes, Acta Arith.150 (2011), 285–314, DOI 10.4064/aa150-3-5, §3.2 Theorem 3 及其证明 (12)–(15)；PDF https://www.imo.universite-paris-saclay.fr/~etienne.fouvry/Fou-Shpar-Ternary-form.pdf 。证明 (14) 的第二项是 q^(1/4) t^(2/3)，网页文本的 Theorem 3 显示成 t^(3/2)，不采用此转录。另独立核对 Baker, Kloosterman sums with prime variable, Acta Arith.156 (2012), Eq.(1.3), DOI 10.4064/aa156-4-4, https://www.impan.pl/shop/en/publication/transaction/download/product/82065 ，以及 Korolev, Sbornik Math.209 (2018), (1.3) 对上述推广的记述，DOI 10.1070/SM8939。截图工具对这些 PDF 返回不可访问错误，故本轮的文献核对依据可读正文、证明 (14) 与独立公式交叉核对，并非声称已核原页面截图。
使用 Fouvry–Shparlinski 证明实际估计的 Lambda 前缀（其定义明确是 n<=t；t<=q 段由 Garaev 证明和合数模引理扩展，t>=q 段由 (12)–(15)）。在上述严格参数域，
\[
\left|\sum_{n\le t,(n,q)=1}\Lambda(n)e_q(A_0\bar n)\right|
\ll_\epsilon (t^{15/16}+q^{1/4}t^{2/3})q^\epsilon,\qquad (A_0,q)=1.
\tag{44.1.5}
\]
此处 H/2<=t<=H，因此所有前缀均在同一准入域。只需对 [H/2,H] 内前缀作差并去掉真高次素数幂（O(H^1/2 log²H)），再用 Abel 求和除 log p；不要求在 t 很小处也适用该定理。估计对任意合数 q 与单位 A_0 一致，包括随 N 移动的 A_0（并非固定剩余类 AP 定理）。相对 H 的省幂可取接近
\[
\min(13/320,\ (13/20)/3-(27/40)/4)=\min(.040625,.0479166\ldots)=.040625.
\]
吸收足够小 epsilon 后可取 1/30>.00625。额外 O(1) 素数无碍。对 (44.1.4) 使用 Abel 求和，得到每方向外模数和 O_A(K² log²X J^-A X^-1/30)，于是乘 X^-1 并对 K,J,a,b 求和，非异常方向点值 O_eps(X^-1/30+eps)。与 gcd 异常和频率尾合并，得到 (44.1.1) 第一式。这里是真实素数模数的逆元相消，不是随机相位或给原 mu 加独立性；也未使用 GRH。

## 4. 计数二阶与第四矩：原好行首次直接支付该子源

沿 R40.1 §2 的 primitive 角序计数，在同一 p,r 的固定 K,J 层
\[
\#\{(a,b)\}\ll 1+ B L_f J/(pK²).
\]
真实每方向 C^1 cap 为 O_A(K² log²X J^-A)，因此对于 K<=X^.18 的整个 O_short，原逐行正包络 P_r^sh 满足
\[
\sup_r P_r^{sh}\ll X^{9/25}(\log X)^3,\qquad
\sum_r P_r^{sh}\ll X(\log X)^3.
\tag{44.1.6}
\]
证明即 R40.1 (40.1.3) 的同一层求和，但以实际 K 上界替换 K²<=L_f²J²。max(2*.18,.35)=.36；不需要丢坏行或重定义 F。完整 Schwartz 尾包含在此正包络中。对 C^sh 及其 tau 一阶导数皆成立。故每 p 有 sum_r||C^sh||C1²<<X^(34/25) log^6 X。R43.1 (43.1.6) 的自足加法大筛与慢包络积分分解在全部行合法：
\[
\|Z_{\rm sh}\|_2^2\ll H²(\log H)X^{-2}\sum_p|\nu_H(p)|²\sum_r\|C^sh_{pr}\|_{C^1}²
\ll_\epsilon X^{13/20+34/25-2+\epsilon}=X^{1/100+\epsilon}.
\]
用 pointwise 平方乘计数二阶，1/100-2/160=-1/400，证得 (44.1.1) 第三式。原合成计数四阶没有换成平均。可取最终 epsilon<1/400。

## 5. 原 Q、好行分解、停止

原全行 Q 恢复 a=C^sh-ell_p，ell_p=Z_p^-1 sum C^sh/F。由于 C^sh 是真实子源，其正包络<=K_env F，R32/R42 的完整 F 与 Ramanujan 求和直接给秩一修正计数第四矩 O(X^-1/5)，即使不利用短 K 新 cap。这与 (44.1.1) 由 Minkowski 合并，原投影保持不变。Q=I 无修正。
若先固定原 G_p, B_p，则 C^sh=1_G C^sh+1_B C^sh 精确；R43.1 坏行零行列式 cap 对任意固定子集 O_short 仍成立（其上界是逐原子正包络，不是从完整有符号和取子集）。故 B 短方向物理第四矩 O(X^-51/800+eps)，由原线性 Q 的全行恢复和 Minkowski，可减去 B 短方向而支付原 G 短方向，仍为 (44.1.1)。不能把原 G 选择器直接插入 (44.1.4) 后声称 p 光滑。
仅支付声明域内 K<=X^(.18) 的真实零行列式物理输出，历史完整 SOURCE 同源、K 更长及非零 delta 主体（尤其好行）、额外复杂原掩码及原外部条件不动。当前方法的两个约束为 gcd 切口 G=X^eta，k<3/16-eta（保证 q>=H^.75）、eta>max(0,k-.175)（点值乘 L2）；因而同一绝对异常估计和原二阶 cap 不能免费越过 k=29/160=.18125。该边界仅是本次参数合成限制，不是所有逆元方法障碍。不重复已付短块，不把完整零行列式或主定理登记完成。后续重启针对长 K 的真实相消（例如更强的原物理二阶或按 b,a 联合求和），或非零 delta 主体/完整历史 SOURCE。保持 R43 停止信号不变。
有限 check.js 实际运行了互易、约分、异常 divisor 计数、primitive 盒及精确指数核验。该有限诊断不能证明 Fouvry–Shparlinski 或完整历史同源；无 Lean、独立第二审查或同行评审。NOT_PROVED。
