# 49.2 Ratios：原四全异相关的联合 Selberg 矩形二次型准入

日期 2026-12-09。基线 2660fe3d9fac54715b35ddbec32f8388c9713161。固定每个充分大偶数 N；严格保留 R36/R38–48 的 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,m_c,a_c^*,D<=N^(2/3)、完整小因子历史、原 ABS 和 signed fiber energy。其它三线冻结。NOT_PROVED。

## 1. 本轮实际尝试

不再新增必要条件或截断。直接攻击 R40 的原剩余 T4^sep 匹配上界。固定合法 c,r,r'，y<r,r'<=R=N^(exp(-sqrt ell))，|loglog r-loglog r'|>sqrt ell。两侧实际长素数 s,s' 在原中央比例窗，反射 P=N-crs,P'=N-cr's' 皆真素数。R40 (40.2.3) 已保证短长角色跨界及不同长角色自动互异：r<r' 定向时 s/s'>=(alpha/beta)(r'/r)>1。故对合法分离的 r,r'，原四全异配对质量精确为 B_c(r)B_c(r')，保持原平方自由、互素、真实反射与 f_delta 权；对 c 的 a_c^* 仍须保留。未把不同 c 的供应独立化。

尝试在同一个固定 c,r,r' 上用任意联合实系数 Selberg 筛同时上界四个真素数槽位，目标是改善两次独立二线性筛相乘的常数，而非只给已有 O(Z_N) 结果。结论：在下面明确的矩形除数支撑、同一平方筛主二次型中，这个联合优化不能改善单侧最优值的乘积。不是所有筛法的普遍不可能性，也不排除联合 c 平均、新 dispersion 或其他真正算术权。

## 2. 原局部根数与精确张量积

F_1(s)=s(N-crs), F_2(s')=s'(N-cr's')，(crr',N)=1（无合法原子时略去）。对任意素数 q，单侧根数 nu_i(q)=1 若 q|cr_i N，否则2；尤其 q=2 时为1。对平方自由 d 令 a_i(d)=prod_{q|d}nu_i(q)/q，g_i(d)=prod_{q|d}a_i(q)/(1-a_i(q))。这些根数的二维条件独立是因为两个整数坐标自由，精确有限 CRT 计数，不是真素数概率独立假设。对任意平方自由 d,e，主密度 of {d|F1(s),e|F2(s')} 为 a1(d)a2(e)。若额外真实平方自由/互素条件不在此 F1/F2 中，只在非负上筛时放宽；真实 T4 左侧不改。

取两个有限向下封闭平方自由除数集合 D1,D2（例如所有 d<=z1, e<=z2）。z_i 小于两侧实际最小素数，故任一合法真实双边 prime 解上，联合权
\[
\left(\sum_{d|F_1(s),\,e|F_2(s'),\ (d,e)\in D_1\times D_2}
\lambda_{de}\right)^2
\]
在 lambda_11=1 下等于1，即可作非负上界。允许 lambda_{de} 为任意联合实系数，不要求乘积分解。主二次型精确为
\[
Q(\lambda)=\sum_{d,d',e,e'}\lambda_{de}\lambda_{d'e'}
a_1([d,d'])a_2([e,e'])
=\lambda^T(M_1\otimes M_2)\lambda ,
\quad M_i(d,d')=a_i([d,d']).
\tag{49.2.1}
\]
原每侧区间主长度因子只在 Q 外；实际 CRT 区间误差仍须另付，绝不以此主项替代有限真实筛和。

## 3. 联合任意权的最小值与独立最优乘积完全相同

R36 (36.6–7) 的有限单侧 Selberg 二次型证明适用于每个上述 D_i：M_i 正定，因 Y_r=sum_{r|d} a_i(d)lambda_d 的可逆三角变换将其化为 sum_r Y_r²/g_i(r)。令 G_i=sum_{d in D_i}g_i(d)，e_i 为 d=1 的单位向量。约束 e_i^T lambda=1 的最小值为 1/G_i；最优向量为 M_i^-1 e_i/(e_i^T M_i^-1 e_i)，故 e_i^T M_i^-1 e_i=G_i。
原 joint 矩形 Q 的正定矩阵逆为 M1^-1 tensor M2^-1，约束向量 e=e1 tensor e2，故
\[
\boxed{\min_{\lambda_{11}=1}Q(\lambda)=
\frac{1}{e^T(M_1^{-1}\otimes M_2^{-1})e}
=\frac1{G_1G_2}.}\tag{49.2.2}
\]
最优向量本身等于两个独立最优向量的 tensor。证明也可由正定内积中的 Cauchy 直接得到。故允许任意联合系数不会比独立单侧最优乘积更小；若限制到同一矩形内的非矩形子支撑，补零嵌入后最小值不可能更低。不能由此比较具有不同更大支撑预算、不同余项、含 c 变量或不同筛结构的优化。

在原分离短标签域，f_delta(crs)=f_delta(c)(1-r^-delta)(1-s^-delta)，原合法平方自由且互素。因 r,s>y 且 y^-delta=t^-4，log(N-crs)=L+O(1)，这些逐真实原子正权为 (1+o(1))L f_delta(c)，一致于合法 r,s,c。这解释为何固定 c,r,r' 的长度主项中原权不提供额外非乘积相消。它只用于比较此次上筛主项的常数预算；原 T4^sep 仍精确保留两份权。

结论：本次把两条独立筛作联合矩形二次型优化，不会仅靠联合系数改善原主项常数。原 R38 的单侧上筛只有 O(m_c/r) 的 cap，不是所需渐近，(49.2.2) 不提供匹配常数或更小误差。即使每侧有统一常数 K>1 的上界，以参考自然局部尺度比较时，简单乘积仍带 K²；不能因此证明 T4^sep<=2 gamma Z_N+o(Z_N)。未证明 K² 是真实相关下界，未否定原 ABS 成立。

## 4. 文献及停止

重查 Green–Tao, Restriction theory of the Selberg sieve, DOI 10.5802/jtnb.538 的期刊摘要/索引，以及 Maynard, Variants of the Selberg sieve, and bounded intervals containing many primes, arXiv:1407.4897 的期刊公开摘要/正文检索片段。后者的多维权方法有不同的目标函数及素数主项；并非上述同时筛四枚真素数的矩形主二次型已被改良。没有全面重审文献，不把其有条件或至多若干素数结论移植为原逐 N 双反射供应。本轮有限张量结论使用自足线性代数与 R36 的有限 CRT/正定二次型，而不是新的外部黑箱。Lichtman arXiv:2309.08522 检索摘要的 Goldbach 上界改进也不是这里同 c 两反射的匹配常数；不重复 R44 的移动模数准入。

NEW_PAID_ABS=0；T4^sep、V^-、原条件奇偶供应和 signed fiber energy 均 OPEN。严格保留 R42–48 停止/重启，不增加原必要门或替代目标。停止在固定 c,r,r' 的同一矩形支持中仅优化联合 lambda 的接法；需要真实 c 上的加权相关、不同 sieve 算术结构和已付误差，或直接原 ABS/V^- 实际供应才能计核心进展。本轮并未证明所有 Selberg 型方法都不能达到原目标。有限 check.js 对真整数局部根数、精确有理的单侧与 tensor 最优驻点以及正扰动做诊断，不是渐近 prime 相关验证。无 Lean、独立第二审查或同行评审。NOT_PROVED。
