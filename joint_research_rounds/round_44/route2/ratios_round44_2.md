# 44.2 Ratios：新多线性大模数素数分布与实际坏 core 权的准入审查

日期 2026-12-09。数学/Git 基线 d6acea9f3d3c07e8a97c0c4e3372b30ce3e0facd。固定每个充分大偶数 N，继承 R32、R36–43 原 Omega_N, omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^(2/3)、完整小因子历史、原 ABS 和原 signed fiber energy。NOT_PROVED。三条冻结路线不动。

## 1. 本轮只尝试原真实供应

原 G_bad=sum_{B_c<eta A_c} A_c^kappa/J_c，所求 G_bad=o(Z_N/ell²)。不再增加一阶矩、尺度截断或新的必要门。尝试的方向是：把实际坏 core 选择器作为任意有界权留在 c 变量上，将短因子 r 及后续 sieve d 与 c 的乘积作多线性模数分布。这比 R43 的 well-factorable switching 要求更贴近实际任意坏 core 权。试图从真实反射素数 N-crs 中供应恰二粗素因子，而不把 prime/semiprime 混为同一类。未得到新 ABS 正付款。

## 2. 新文献核对：任意除数有界多线性权

本轮实读 arXiv:2611.29075, Primes in arithmetic progressions to large moduli with multilinear weights, https://arxiv.org/abs/2611.29075 ，§1.2 Theorem 1.1 的 (I)–(IV)、Table 1、Corollary 1.2、§1.3 Theorem 1.3 和 Notation 的可读 HTML 正文。该预印本主定理以固定非零剩余类 a 为前提，不是自动对移动 a=N 一致。它允许实际因子上的任意 divisor-bounded 多线性权，比只允许 well-factorable weights 更接近坏 core 选择器；这是本次实际尝试的理由。正文表中列有双线性 8/15、13/24（不同因子域），绝对值 10/19；更多因子且有特定大小条件时表中最高可逼近 5/8。没有核完整论文证明，不把预印本的声明当作无条件已核原供应。

原筛实际模数仍为 crd，剩余类 N mod crd，x~N。若仅 c 是一个任意选择权因子，短 r 与 d 组成另一因子，记 Q1=N^gamma,Q2=N^z。Theorem 1.1(II) 的明示条件含 Q1²Q2<=x^(1-eps), Q1^16 Q2^107<=x^(41/2-eps), Q1Q2<=x^(8/15-eps)。即使免费给出移动剩余类一致性，gamma>=1/2 时第一项就不可能，z>=0。交换因子角色，则 107gamma>41/2，不可能。其它 bilinear regions：III 明确 theta1<1/3,theta2<1/5；IV theta2<1/4,6theta1+theta2<2；均无法把未分解的 c>=N^1/2 当其中任一因子。I 的 2theta1+theta2<1 及 7theta1+12theta2<4 也失败。即使将 c 分成多个大小合适因子，原任意坏选择器依赖完整 c，不能假设它在这些新因子上可乘分离，且当前整个 c 域到 2/3，超过表中最大 5/8，尚未计 r,d 的额外费用。这里并非断言所有实际坏权不可分离，只是没有证明合法分解与总费用。原 c 的高域是实际目标，不能删去非小量参考壳层。

此外，即使对某个小 core 区域具备所需模数分布，它只是反射真素数上的 divisibility 计数，仍需让 s 本身为真素数（不是至多若干素因子），或从原实 A+B 下界严格扣除 A。现有新论文未供应本题的恰二因子原覆盖，不能由新分布指数直接领取原 ABS。

## 3. 近期 Chen 权改进的适配审查

本轮亦读 arXiv:2612.04863（稿件日期 2026-12-02），https://arxiv.org/abs/2612.04863 ，摘要、§2 Counting reduction、§3 marked sieves、§4 positive prime products、§6 correction 的可读正文相关段落。该稿声称 1.98819H_N 的至多二素因子计数下界与 1+1.745928 结论，使用二次标记修正与四标记上界。本轮没有完整复核该论文、形式化证书或外部定理；仅审查即使授予其结论能否进入本题，不能将新预印本的结论登记为本项目已验证供应。
原论文的结论是整 N 的 at-most-two 计数与 r=1 仍准入的不平衡半素数结论，不是 N-c r s 的固定 c 条件，且没有原 w,chi 选择器。将 c 视作已标记乘积并强行移入其 quadratic weight，会改变标记数、需要新的全部 core 依赖和筛分布误差；不能直接复用该数值系数。即使有整体 1+1.745928 正下界，也可能来自 r=1，不直接给真实恰二因子下界。此接法停止。
另查 arXiv:2609.24347 的 shifted primes largest prime factor 结果，其原对象是 p-1 和最大素因子，不是 N-p 完整条件纤维，未提供剩余恰一真素数条件。只作对象审查，不引作原供应。

## 4. 停止与重启

本轮直接尝试多线性权替换严格 factorable 权与新 quadratic Chen 权接入，均未通过原算术参数、量词和精确素因子数条件。没有真实 B_c/A_c 下界、原条件少数奇偶质量、T4^sep 匹配上界或原 signed fiber energy 的新供应。NEW_PAID_ABS=0；不增加替代充分/必要条件，不重做有限替身权枚举。R43/R42 的停止和重启原样保留；若以后出现移动剩余类一致性及真实原权合法多线性分解并能给实际恰二因子覆盖，或原真实 V^-/T4^sep/ABS 的直接估计，才计作核心正进展。不能由上面准入失败断定所有可能定理或方法均不行。无 Lean、独立第二审查或同行评审。NOT_PROVED。
