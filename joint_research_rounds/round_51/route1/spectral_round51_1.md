# 51.1 谱线：完整公共频率倍数的 Poisson 相消，进入自然频率子源

日期 2026-12-09。数学/Git 基线 5919c18a622ca62d9f8a2ca7ddad578b46bcd621。60/40 为研究重点，不是实测算力。导子、P5/P7、四元数按 R37.3–37.5 原条件冻结。NOT_PROVED。

## 1. 原域与新物理付款

严格继承 R32 (32.1–4) 明确完整 canonical pre-matching、共同 ND、固定可分离光滑窗、原真实 Lambda(d)mu(n)、原 F/Q/Z_p、R42 恢复固定平滑非负 nu_H(p)、R49 无额外 log 的加法大筛。H=X^(13/20),B=X^(27/40),T=X^(7/40),M=X^(1/2),L_f=X^(13/40),L=log X；各侧固定比例，H_i~L_i~L_f，tau=N/X。原 b_alpha=z1 z2/(p tau)，物理外权 nu_H(p)/X，外相位 e(Nr/p)。历史完整同源绑定 OPEN。

每个非零频率对唯一写 h1=u h, h2=v h，u>0,v!=0,gcd(u,v)=1，h 为非零带符号整数。原 p∤h1 h2 D1 D2。给定 1<=U<=X^(9/100)，取真实非零匹配原子中 max(u,|v|)<=U 的完整子源 S_U（不在 h 或 delta 上加额外硬窗），记未投影物理输出 Z_U。证明
\[
\|Z_U\|_\infty\ll X^{-3/10}U^2 L,\qquad
\|Z_U\|_2^2\ll X^{1/20}U^2 L^3,
\qquad
\boxed{\sum_{X\le N\le2X}|Z_U(N)|^4\ll X^{-11/20}U^6 L^5.}\tag{51.1.1}
\]
原完整 Q 恢复后第四矩另加 O(X^-1/5)。因此 U=X^(9/100) 时有 O_epsilon(X^(-1/100+epsilon))。同一证明在 U<=L_f、U<p 的一般固定幂域给上式未投影费用，严格省幂门 U<=X^kappa,kappa<11/120；端点 log 费用尚未付。此处选 9/100 留严格余量。包含两侧均自然频率的高公共频率内容支路，不要求任何 gcd(h_i,D_i) 或有效 Möbius 长度下界，也不限制 delta；不能将它解释为任意自然频率对都已付。没有证明该子源占全部非零原子质量的非小量比例。没有重开 R45 零源或 R50 低频盒。

## 2. 原整数条件与完整倍数求和的分离

令 D_i=d_i n_i。原非零行列式为
\[
h_1D_2-h_2D_1=h(uD_2-vD_1)=p\delta\ne0.
\]
因 p∤h,u,v，准确等价于
\[
uD_2-vD_1=pj,\quad j\in\mathbb Z\setminus\{0\},\qquad \delta=h j .
\tag{51.1.2}
\]
固定 p,u,v,D_i 与真实 d_i,n_i 后，该条件完全不依赖 h（除 h 非零 mod p）。原行 r=h u inverse(D1) mod p。故外相位准确为 e(h theta)，theta=N u inverse(D1)/p mod1。原 d_i,n_i 的 Lambda 与 mu 标签完全保留且不随 h 变化。

记 q=max(u,|v|),Y=L_f/q>=1。原 R32 (32.2) 的振幅可写
\[
z_i=\Lambda(d_i)\mu(n_i)\rho_i(d_i/T_i)\eta_i(n_i/M_i)H_i\widehat g_i(h_i/L_i;d_i/T_i,n_i/M_i,\tau).
\]
由固定光滑窗及 H1H2/p~1，固定整数标签后除 Lambda,mu 外的整个原 b_alpha 振幅为 W(h/Y;tau)，其每个固定阶 Schwartz 半范数一致有界（tau∈[1,2]）。说明：两个 Fourier 自变量为 (uY/L1)x,(vY/L2)x；二者系数有固定上界，至少一个绝对值有固定正下界，故乘积及任意固定阶 x 导数一致 Schwartz；固定 rho,eta,1/tau,H1H2/p 不改结论。符号 v<0 也成立。

对完整 h∈Z 作一维 Poisson，
\[
\sum_h W(h/Y;\tau)e(h\theta)
=Y\sum_{m\in\mathbb Z}\widehat W(Y(m-\theta);\tau).
\]
由统一 Schwartz 衰减，对于任意固定 A>2，
\[
\left|\sum_{h:p\nmid h} W(h/Y;\tau)e(h\theta)\right|
\ll_A 1+Y(1+Y\|\theta\|)^{-A}.
\tag{51.1.3}
\]
这里明确减去所有 p 倍 h，包括 h=0；其总绝对价 O(1)，因为 Y<=L_f<<p。全 Fourier 和的非最近整数尾 O_A(Y^{1-A}) 可由右侧吸收。没有对 h 截断，也没有把实际 Poisson 振幅替换成非光滑替身；这次相消来自真实物理外相位，非 Möbius 随机性。若先加入依赖 h 或 r 的额外任意掩码，该完整和不再合法，本证明不能直接用于它。

## 3. 每个固定 N 的跨标签点值小量

先考虑 p∤N。因为 p∤u，D1 在单位剩余类上变化时 N u inverse(D1) 精确排列所有非零剩余类。故
\[
\sum_{a=1}^{p-1}[1+Y(1+Y\|a/p\|)^{-A}]\ll p+Y\ll p
\]
（对距离 m/p 排序，积分估计 sum_{m>=0}(1+Ym/p)^-A <<1+p/Y）。每个 D1 剩余类在实际正比例 B 窗内至多 O(B/p) 个整数，因为 B/p~X^(1/40)→∞。固定 D1 后，D2≡v inverse(u) D1 mod p，实际 D2 也至多 O(B/p) 个；j!=0 只是减少该 D2 集合，不改变 h 选择。每个 D 的实际 Lambda(d) 标签重数 O(1)（R38 §5，完整素数幂仍保留），每对标签的 Lambda 乘积至多 O(L²)，mu 绝对值<=1。先在真实完整 h 和使用 (51.1.3)，再对 D,d,n 作绝对上界，得到固定 p,u,v 的物理内和
\[
\left|\sum_{\alpha\text{ in direction}} b_\alpha(\tau)e(Nr/p)\right|
\ll (B/p)^2 p L²=(B²/p)L².
\tag{51.1.4}
\]
方向个数 O(U²)。R42 恢复权 nu_H(p)<<H^-1，真实 prime 模数的 Chebyshev 计数给 sum_p nu_H(p)<<1/L，故 p∤N 分支原物理点值
\[
\ll X^{-1}(B²/H)U²L=X^{-3/10}U²L.
\]
对于 p|N，不能用上述排列。R43 已证明 p~H>sqrt(2X)，每个 N 至多一枚该模数；R32 全匹配 C1 正总质量 W<<B²（对真实子集同样成立），故原物理点值 O(X^-1 H^-1 B²)=O(X^-3/10)，可直接吸收。未改变原 N 或将其平均。两分支合并即 (51.1.1) 首式。

## 4. 原计数二阶与合成

定义 P_pr 为此真实子源原子 C1 正范数和。固定方向 q=max(u,|v|)，h 的 Schwartz 正和 O(Y)=O(L_f/q)，tau 一阶导数同界。每 p 的 D1 数 O(B)，每 D1 的 D2 同余伙伴 O(B/p)，原 Lambda 标签重数 O(1)，故方向总正质量 <<B²/p * L_f/q * L²。固定 r 后对每个 h，两侧 D_i 在确定 mod p 剩余类，各 O(B/p) 个，故方向逐行 cap <<(B/p)^2 * L_f/q * L²。两式均可计入所有 h 频率尾。由于每个整数 q 的方向个数 O(q)，sum_{directions<=U} 1/q<<U，得到
\[
\boxed{\sum_r P_{pr}\ll X^{41/40}U L²,\qquad
\sup_rP_{pr}\ll X^{3/8}U L².}\tag{51.1.5}
\]
没有在真实二阶和中插入 p|N 或其它 N 依赖掩码；这两项直接控制完整 Z_U 的 C1 慢包络。于是 sum_r ||C^S_pr||C1²<<X^(7/5)U² L^4。

R49 (49.1.6) 的无额外 log 加法大筛及 C(N/X)=C(1)+int_1^2 C'(t)1_(t<=N/X)dt 的 Minkowski，给
\[
\|Z_U\|_2²\ll (H²/X²)(HL)^{-1}X^{7/5}U²L^4
=X^{1/20}U² L³.
\]
这里用实际 prime 模数 sum_p nu²<<1/(HL)，保留 R42 原权，不重归一化。结合 §3 点值平方，计数第四矩为 X^(-11/20)U^6 L^5。U=X^.09 时幂指数 -0.55+0.54=-.01，吸收任意固定小 epsilon。证 (51.1.1)。

## 5. 原行选择器、原 Q 及停止

完整源在实际非零匹配上的正包络 <=K_env F，原全行 Q 恢复 a=C-ell_p, ell_p=Z_p^-1 sum_r C/F，R39/R42 Ramanujan 消费者给计数第四矩 O(X^-1/5)，Minkowski 接原 Q。不重新定义 F/Q/Z。Q=I 无修正。若要限制到原固定好行，先用 R37.1 的原坏行 #<<X^(183/800+epsilon)，(51.1.5) 的逐行 cap a=3/8+.09=.465，以及 R43 (43.1.7) 的稀疏行物理消费者，坏行第四矩 <<X^(-643/800+epsilon)。因为 .65+3*(183/800)+4*.465-4=-.80375。坏行估计只用正 cap，不要求其选择器在 h 上光滑。再由完整源减坏行，支付原好行，且 Q 在选择后按原全行恢复；不在 Q 恢复后再次删 r。不免费把任意未知掩码移进 §2 的完整 h Poisson。

该源包含 h1,h2 同时处于 L_f 尺度、频率的公因数 |h| 至少 L_f/U 量级的方向（例如 h1=h2）。原 k_i=gcd(h_i,D_i) 仍可能为1；未证明实际质量比例，有限诊断确有双侧本原非零样本。自然频率上 q~L_f 的一般互素频率对未付；当 q 变大，(51.1.1) 的 U^6 费用不够，不能以本轮外相位相消冒充真实全主体双 Möbius 协方差。保持 R45–50 的停止/重启，不重复已付零源、小 delta、有效长度及低频盒，不围绕 U 截点微调。下一实质门仍是一般频率比的真实算术相消或历史同源 SOURCE 的直接核销。完整历史 SOURCE、原全部条件输入、最终逐偶数正性 OPEN。没有新外部黑箱；Poisson 和加法大筛为 R32/R49 同一分析工具，新的使用点是原非零条件对公共频率倍数不变。有限 check.js 只核频率分解、整数匹配、置换、行剩余类和指数；未独立复审全部继承输入。无 Lean、独立第二审查、同行评审。NOT_PROVED。
