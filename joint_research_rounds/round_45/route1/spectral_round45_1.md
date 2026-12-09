# 45.1 谱线：长本原倍数的真实 Möbius 相消与有理频率加法能量；完整光滑零行列式付款

日期 2026-12-09。数学/Git 基线 c35c6e23a27dd0cb7e25fd23d559981c6c6745cf。只推进谱线/Ratios，60/40 为研究重点而非实测算力。导子/P5/P7/四元数按 R37.3–37.5 原条件冻结。NOT_PROVED。

## 1. 原声明域及新结果

严格继承 R32 (32.1–4)、R40.1、R42.1、R43.1、R44.1 的明确 canonical matching 完整可分离固定光滑窗口、共同 ND、真实 Lambda(d)mu(n)、原 F,Q,Z_p、原恢复的固定平滑非负权 nu_H(p)=c_H H^-1 omega(p/H)。H=X^(13/20), T_i~X^(7/40), M_i~X^(1/2), B_i~B=X^(27/40), H_i,L_i~L_f=X^(13/40), tau=N/X. log X 另记 L。历史完整同源绑定 OPEN。原零行列式唯一分解 (h_i,D_i)=k_i(a,b)，a≠0,b>0,(a,b)=1,k_i>0，K=B/b，k_i~K。令 C^long 为原全部零行列式原子中 K>X^(9/50) 的带符号行和，原 b_alpha 含 1/(p tau)。保留物理输出
\[
Z_{\rm long}(N)=X^{-1}\sum_{p\sim H}\nu_H(p)\sum_{r\ne0}C^{\rm long}_{pr}(N/X)e(Nr/p).
\]
本轮证明任意固定 A>0：
\[
\boxed{\sum_{X\le N\le2X}|Z_{\rm long}(N)|^4\ll_A(\log X)^{-A}.}\tag{45.1.1}
\]
与 R44.1 (44.1.1) 的短块互补，故完整零行列式原物理输出
\[
\boxed{\sum_{X\le N\le2X}|Z_0(N)|^4\ll_A(\log X)^{-A}.}\tag{45.1.2}
\]
此结论对固定原 Q 的全行恢复也成立；可由 R43.1 已付坏行零块相减得到原好行完整零块。这里没有直接在跨模数和中插入可能不规则的好行掩码。不宣称历史额外非分离删点下的零块已付，不宣称历史 SOURCE、非零 delta、真实最终负部或全部外部条件已关闭。计数测度未改。

## 2. 在长倍数阈值 .18 处接入 R40 的真实符号估计

使用 R44.1 §2 与 R40.1 §4 的原
\[
S_i(a,b;p,\tau)=\sum_{k_i:\,bk_i\asymp B_i}\sum_{d_i\mid bk_i}
\Lambda(d_i)\mu(bk_i/d_i)\rho_i(d_i/T_i)\eta_i(bk_i/(d_i M_i))
\widehat F_i(ak_i/p;bk_i,\tau),\qquad W_{ab}=S_1S_2/(p\tau).
\]
对固定 d_i~T_i,g_i=(d_i,b)，整除 k_i=(d_i/g_i)j，n_i=(b/g_i)j。准确保留 mu(n_i)=mu(b/g_i)mu(j)1_(j,b/g_i)=1，其中最后 1 是互素指示；非平方自由 b/g_i 时两边均零。R40.1 (40.1.5) 的统一互素 Mertens 估计适用于 Y_i~K g_i/d_i>>X^(9/50-7/40)=X^(1/200) 的正比例倍数区间。R40 当时选 .25 并非必要；证明只需要固定正幂的 Y_i。此处明确以 c=1/400（吸收固定窗常数）准入，b/g_i≤X^C。固定 p、tau，用原光滑权及 tau 导数的 j 变差和任意固定 Schwartz 阶 Abel 求和，最后 sum_{d~T} Lambda(d)(b,d)/d<<log X，原 R40 证明保持成立。由 H1H2/p~1，对每个固定 A,M>0 有
\[
\|W_{ab}(p,\cdot)\|_{C^1[1,2]}\ll_{A,M}K^2L^{-A}(1+|a|K/L_f)^{-M}.
\tag{45.1.3}
\]
没有把 mu 符号随机化，也未使用 GRH。此处需要原完整可分离的固定 k_i 光滑窗口；若另有耦合 k_1,k_2 的硬掩码，不能免费分离。原 d_i,n_i 均小于 p，故 p∤D_i=b k_i；只在 p∤ab 的实际原子域使用表达式。

## 3. 互易后有理频率重新分组，保留实际系数

固定 dyadic K 层（K 指该层代表值）、J~1+|a|K/L_f≥1，及实际 K>.18 截点。b~U=B/K，0<|a|<<L_f J/K。先将 J>X^ζ, ζ=1/1000 的完整尾以 R44.1 §2 的逐方向正 cap 支付任意幂：每层方向数 O(B L_f J/K²)，乘 K² L² J^-M、sum_p nu≤1、X^-1，按 K,J 求和即可。这个尾不需要 Mertens；所有负频率保留。留下的层因 a≠0 必有 K<<L_f X^ζ，故
\[
X^{349/1000}\ll U\ll X^{99/200},\qquad U=o(H),\qquad U^4\gg X .
\tag{45.1.4}
\]
固定比例常数不改变这些严格幂比较。尾内外分解都在原同一符号源；截尾物理误差可取得任意负幂，原投影尾亦可用原 F_min,Z 界或 §5 的整个源低模统一支付。

R44.1 的准确互易 e(Na inverse(b)/p)=e(-Na inverse(p)/b)e(Na/(bp))。令 j≡-a inverse(p) mod b。因 (a,b)=1,p∤b，(j,b)=1。将实际完整层的物理和准确改写为
\[
Z_{K,J}(N)=\sum_{b\asymp U}\sum_{\substack{1\le j<b\\(j,b)=1}}c_{b,j}(N/X)e(Nj/b),
\quad
c_{b,j}(\tau)=X^{-1}\sum_{\substack{a,p\ {\rm in\ actual\ layer}\\ j p\equiv-a\bmod b}}\nu_H(p)W_{ab}(p,\tau)e(X\tau a/(bp)).
\tag{45.1.5}
\]
此处所有原真实条件、负 a、p∤ab 与实际素数 p 都留在系数内。对固定 b,j,a，p 仅有一个互素剩余类，p~H 的整数个数 O(H/b+1)=O(H/b)，无须素数分布或独立性。导数作用于最后慢相位的代价 O(1+J)，由 X L_f/(BH)~1 和 (45.1.3) 提高 Schwartz 阶吸收。由 nu_H(p)<<H^-1，a 数 O(L_f J/K)（若上界过小则空层），得
\[
\|c_{b,j}\|_{C^1}
\ll_{A,M} X^{-1}H^{-1}(H/b)(L_f J/K)K^2 L^{-A}J^{-M}
\ll_{A,M} U^{-2}L^{-A}J^{-M+1}.
\tag{45.1.6}
\]
最后利用 B L_f=X 与 b~U=B/K。没有改变原物理外权，未假设所有 AP 有相同真素数数目；仅在绝对 cap 中用整数计数。这个分组消除的是逐方向 prime inverse sum 的准入限制，而非新的均匀素数分布结论。

## 4. 新自足有理频率四阶合成：只有固定对数损失

固定 U≥2，集合 R_U={(j,b): b≤CU,0≤j<b}，对真实源只取 b~U、(j,b)=1。计数有序四元组 j1/b1+j2/b2=j3/b3+j4/b4 mod 1。对固定分母 b1,...,b4，l=lcm(b1,b2,b3,b4)。同余映射
\[
\prod_{i=1}^4\mathbb Z/b_i\mathbb Z\longrightarrow\mathbb Z/l\mathbb Z,\qquad
(j_i)\mapsto (l/b_1)j_1+(l/b_2)j_2-(l/b_3)j_3-(l/b_4)j_4
\]
是满射：gcd(l/b1,...,l/b4)=1（每个素数的 l 最大幂至少在某 b_i 取到）。故核的大小准确为 prod b_i/l≤(CU)^4/l。去掉 reduced 条件只用于正上界。固定 l 的分母元组数≤d_2(l)^4。R41.1 §4 的分拆注入给 d_2(l)^4≤d_16(l)。于是
\[
\mathcal E(R_U)\le (CU)^4\sum_{l\le(CU)^4}d_{16}(l)/l
\ll U^4(\log(2U))^{16},
\tag{45.1.7}
\]
最后以 16 因子和扩大到各因子≤(CU)^4 并逐个调和求和。这一步避免常见 U^epsilon 损失，后者不能被 Mertens 的任意固定对数节省吸收。

对静态任意复系数 v_{b,j}，|v|≤D_U U^-2，令 f(N)=sum v e(Nj/b)。平方后按模1相同的和频率 θ 合并为 d_θ。由逐项绝对上界与 (45.1.7)，sum|d_θ|²≤D_U^4 U^-8 E(R_U)<<D_U^4 U^-4 log^16(2U)。每个 θ 的约分分母≤(CU)^2，任意两个不同 θ 在圆上的间距≥(CU)^-4。R43.1 (43.1.6) 的几何级数矩阵行和论证，直接将间距参数从 H^-2 改为 (CU)^-4，得
\[
\sum_{X\le N\le2X}|f(N)|^4
=\sum_N|\sum_\theta d_\theta e(N\theta)|^2
\ll (X+U^4\log(2U))D_U^4U^{-4}\log^{16}(2U)
\ll D_U^4 \log^{17}(2U).
\tag{45.1.8}
\]
最后用 U^4>>X。注意这里是 pair-sum 的精确碰撞计数和静态平方的二阶估计，不是假设近碰撞均匀分布，也不需要更强的素数大筛。

慢包络用 c(N/X)=c(1)+int_1^2 c'(t)1_(N/X≥t)dt，Minkowski 对 ell^4；固定 t 的 N 子集直接以全计数静态范数上界。由 (45.1.6) 取 D_U=L^-A J^-M（重新选 Schwartz 阶），(45.1.8) 给每层 ell^4≤C L^(-A+17/4) J^-M。K dyadic 层 O(L)，J 的 dyadic 衰减和有界；取 A 足够大，合计任意所需固定对数节省，证 (45.1.1)。这是真实长零块的物理计数四阶，不是抽象 Gram 1.3 门的改变。R44.1 短块使用的 prime reciprocal 估计依旧继承；本轮长块不再依赖它或新外部 L 函数定理。

## 5. 接原投影、好坏行与真实停止

原全行恢复 a=C-ell_p，ell_p=Z_p^-1 sum_r C/F_r；R32/R42 的原正包络支配与 Ramanujan 和给整个零源及两个子块的秩一物理四阶 O(X^-1/5)。与本轮四阶由 Minkowski 合并。Q=I 无修正。将完整原零块与 R43.1 的原固定坏行零块 O(X^-51/800+eps) 相减，原好行零块同为 o(1)，选择器先于同一线性 Q 且恢复后保持所有非零 r。无需假设原选择器关于 p 光滑。

在明确完整可分离 canonical 物理接口内，完整 delta=0 已付，不再重复短/长截点或优化已付款。若历史原额外 k 耦合掩码、删行、不同权或 SOURCE 不满足该接口，须核销而不能免费领取。其余非零 delta（尤其好行真实带符号输出以及坏行远窗）、历史 SOURCE、全局正性及外部条件仍 OPEN。R44 原停止/重启保持，已付零块可停止。完整强 Goldbach NOT_PROVED。

文献检查：重新读 Baker 2012 Eq.(1.3), Thm 1/2, https://www.impan.pl/shop/en/publication/transaction/download/product/82065 和 Korolev 2018 Thm, https://www.mathnet.ru/links/773516eb2c3834048a042453ddd33e9a/sm8939_eng.pdf 。它们的短区间改进不能直接免费延伸到长块所需的 H/q 区域；本轮长块不调用这些改进。截图工具均访问失败。实际新证明为自足有限群计数、原 R40 Mertens、原 R43 几何级数和慢包络；未复审全部继承输入。check.js 实际执行精确 lcm 核、Farey 能量、剩余类分组及除数不等式与指数。无 Lean、独立第二审查或同行评审。NOT_PROVED。
