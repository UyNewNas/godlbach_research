# 50.2 Ratios：共同 core 最大公因子切换及均匀 Titchmarsh/方差准入审查

日期 2026-12-09。基线 de1c353513fe84aa1055616b70571fd10f685b66。固定每个充分大偶数 N；严格保留 R36/R38–49 原 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,m_c,a_c^*,D<=N^(2/3)、完整小因子历史、原 ABS 与 signed fiber energy。其它三线冻结。NOT_PROVED。

## 1. 直接攻击原 T4^sep，而非增加必要条件

R49 已停止固定 c,r,r' 的同支撑联合筛系数优化。本轮改为在真实反射素数端点上交换共同 core。原 T4^sep 中 m=crs,m'=cr's' 均平方自由，c 与两个粗素数对互素，四粗素数全异。于是有精确恒等式
\[
c=(m,m')=(N-P,N-P')=(N-P,P'-P),\quad P=N-m,\ P'=N-m'.
\]
这里 gcd 取正，P!=P'。令 u=m/c=rs,v=m'/c=r's'，h=v-u≠0，则 (u,v)=(u,h)=1, P-P'=ch。反过来，真实 P,P' 的该 gcd 唯一确定 c，若 u,v 均为原合法平方自由恰 E2、满足原短长分离、core 窗口和其余全部过滤，则准确恢复原有序四全异项。权仍为 a_c^* omega_m omega_m'，不将原任一项替换成参考权。该 reindex 不自动给算术估计，且不作为新必要门或付款。

对 dyadic c~C 的实际源，|h|<<N/C。尝试以较短差值 h 替换长模数 c；尤其 C>N^1/2 时 h<N^1/2（固定比例常数无碍有严格幂余量时）。但实际交换后仍须同时保留
\[
u=rs,\quad u+h=r's',\quad
N-cu\in\mathbb P,\quad N-c(u+h)\in\mathbb P,
\]
以及 (u,h)=1、原 core 权和短长角色。若固定 c,h 后对 u 求和，反射素数的差是 ch 而非 h，两个 E2 槽位与两个反射真素数槽位仍共同约束 u。若平均 h，也没有证明真实带权原变量在例外差值中质量小。差值 h 变短不等于实际反射素数的 AP 模数 c 被 h 替代。若固定 u,v 后对 c 求和，两个真实反射形式依 c 平行，且原 c 权不能免费因式分离。此次真正尝试以此进入 Titchmarsh 与方差法，未取得匹配上界。

## 2. 核对具有移动反射参数的均匀除数问题

实读 Assing–Blomer–Li, Uniform Titchmarsh divisor problems, Adv. Math. 393 (2021) 108076, arXiv:2005.13915, §1 Theorem 1.1 周围的可读正文，以及 §2.1 Theorem 2.1 后的参数说明（部分公式在网页抽取中省略，未完整复核精确 AP 条件或证明）。这里与 R44 固定剩余类直接调用不同：其 Theorem 1.1 确实包括 sigma=-1, f>X 的 dual Titchmarsh 问题，能处理 N-P 型移动反射的除数函数；不能把它错说成只适用于固定移位。无条件误差允许强对数节省；GRH 下的幂误差不采用。

但是原 theorem 是一个真素数端点与普通除数权的相关。即使授予其整个无条件主项，也没有把共同 gcd 上的两份原恰 E2 quotient 与两枚反射素数的乘积作为结论。原 u=rs 与 v=r's' 的真素数要求不能由 tau(N-P) 或固定小导子字符卷积替代。将共同 c 的 gcd 权换成可分离除数和时，原 quotient 指示仍依赖 c，不能将其免费移到误差之外。若对每个 c 放宽恰 E2，整数 quotient 密度相对于原参考恰二粗因子密度约 log N/ell（仅为按 R36/R38 原参考尺度的比较，不是实际素数密度下界）；两侧放宽均丢失所需精确主项。原正上界要求 T4^sep<=2 gamma Z_N+o(Z_N)，D=N^(2/3) 时为 4Z_N/3+o(Z_N)，不是任意常数倍或额外 log。未找到保留全部原条件的 divisor switching 供应。

另读 arXiv:2611.12756, On the higher-order Titchmarsh divisor problem, Theorem 1.1、§6.2 可读正文。该 2026 预印本声称每个固定 k 与固定非零 shift 的高阶除数渐近；固定 shift 不能直接用于本题移动反射，tau_k 也不是两个实际 quotient E2 指标。即使暂授其结论，仍没有第二枚真实反射素数与共同 core。未复审该预印本及其依赖，未将其声明登记为已核供应。

## 3. 尝试 Barban–Davenport–Halberstam 型方差

读 Harper, Simple Barban–Davenport–Halberstam type asymptotics for general sequences, arXiv:2412.19644, §1.1 Theorem 1 的 Progressions/Non-concentration/Hereditarily Sparse 条件与 §1 讨论的方差对象。该工具对一般稀疏序列的模数及剩余类方差有实际价值，不应以密度不足简单否定；但本题若置 a_m=omega_m 1_{m∈Omega_N}，原 B_c 不是通常的同余类质量 sum_{c|m}a_m，而是再限制 m/c 为原恰二粗素因子及短长窗口。对每个 c 变换序列 a_{cu} 后，还需要对真实反射素数及该 c 依赖 quotient 的分布条件，不能在尚无证明时假定 theorem 的条件。若改在反射 P 的原素数序列应用普通方差，原只取移动 a=N mod c，并非平均所有 a，且同样没有 quotient 指示。所有 a 的方差非负上界可以覆盖选定 a，但现有预算没有供给此原权下的匹配常数，不能除以 phi(c) 当作该特定 a 的平均。未获得合法换序、匹配上界或新 V^- 估计。

## 4. 停止与重启

NEW_PAID_ABS=0。保持 R42–49 原停止/重启，停止直接用一阶除数相关或全剩余类方差代替真实共同 core 二阶相关。仅当得到原逐 N 加权 B 覆盖、原 T4^sep/V^- 或 ABS 的足够直接估计才计核心进展。这里未证明所有 divisor switching/dispersion 方法均不可能。原 signed fiber energy 独立开放。不增加新必要条件或替代目标。有限 check.js 以真实有限反射素数、core、粗因子、整数替身权和有限分离规则检验有序四全异与 gcd 重组的一一对应及差值恒等式；不是原渐近权或素数相关验证。文献依据 arXiv 可读正文，部分公式抽取不完整，未完整复核证明。无 Lean、独立审查或同行评审。NOT_PROVED。
