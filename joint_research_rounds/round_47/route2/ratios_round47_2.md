# 47.2 Ratios：多项式素数解的秩准入及原固定 core 的直接覆盖

日期 2026-12-09。基线 8b5592f12a7270d0d8a1fb9bab4b508a26ab8c3d。原固定每个充分大偶数 N，继承 R36–46 的真实 Omega_N, omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^(2/3)、完整小因子历史，原 ABS 和 signed fiber energy 不变。三条冻结路线不动。NOT_PROVED。

本轮尝试真正的多项式素数解理论，而不重复 R45 渐近筛、R46 平均移位。原 B_c 的素数槽位恰为 r,s,P=N-crs，原 T4^sep 是同一固定 c 的两组 r,s,P 与 r',s',P'，目标仍为原加权覆盖或 T4 匹配上界，不用某个存在解替代坏标签质量。

## 1. 多变量非线性圆法的实际准入

核读 Shuntaro Yamagishi, Prime solutions to polynomial equations in many variables and differing degrees, Forum Math. Sigma 6 (2018), e19, DOI 10.1017/fms.2018.21, https://arxiv.org/abs/1703.03332 的可读正文 Overview/Introduction 的 Birch rank 定义及 Theorem 1.2 的条件，以及该证明的 §4 明示常数依赖原多项式系统。期刊页面只给摘要，使用 arXiv 可读正文，不分析 PDF。该理论可处理非同次方程的全素数解及带 log 权渐近，要求各度的最高次形式系统的 Birch rank 足够大。它比直接把固定 r 的两条平行线性形式送入 Green–Tao 更贴近本题。

固定 N,c 的实际方程为
\[
F(P,r,s)=P+crs-N=0.
\]
最高次项 Q=crs，梯度 (0,cs,cr)，其临界集 r=s=0 在三变量空间的余维恰为2。对应六素数槽位的两方程最高次项 Q1=crs, Q2=cr's'，Jacobian 在各自不交块中。秩<2 当且仅当 r=s=0 或 r'=s'=0，临界并集余维仍为2。等价地，任取一方程单独保留便有一个秩2二次型。这个精确计算不能将六个素数槽位视为高秩六变量系统。没有验证上述定理的高秩准入，且没有从其证明得到秩2 特例；例如 Zhao 的九秩二次型素数结果（参考 https://doi.org/10.1016/j.jnt.2025.04.006 的摘要中对既有结果的叙述）也不能据此直接调用于混合次式。不能用未验证的大常数假设替代原实际算术。

增加独立哑变量不会提高 Jacobian 降秩集的余维。若尝试将多个原 B 问题拼接，固定 c 的 k 个独立块最高次 cr_j s_j 的 Jacobian 降秩集为某一块 r_j=s_j=0 的并集，最小余维始终2；若将方程加总成一个高秩单式，则只保持总和，不保证各反射等式逐一成立，已改变原算术目标。若让 c 自身变成变量，原最高次 c r s（及 c r' s'）具有 c=0 的低秩分支，梯度的单方程临界集含 c=r=0 等余维2集合；同时原 c 是任意平方自由 core，不能把它要求为真素数。对全部 c 求和后仍需保留实际未知坏权，而不是只取无权正总量。

原变量尺度也高度不平衡：r<=N^{o(1)}, s~N/(cr), P~N，c可至 N^(2/3)；多项式本身随 N,c 变化，定理的固定系数常数及标准箱不能免费转成逐 N 的原窗口与实际任意选择权。未验证所需均匀性。

## 2. 其它多项式模式及随机方程方法

查 Tao–Ziegler Polynomial patterns in the primes, https://arxiv.org/abs/1603.07817（摘要，期刊 HTML 打开失败），其模式为 n+P_j(m) 的公共平移并有最高次系数条件，不能把 N-crs 的固定反射中心替换为自由公共平移。再查 Random Diophantine equations in the primes II, DOI 10.1112/jlms.70574, https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70574 的摘要/搜索摘录，关于随机/几乎所有系数系统的局部整体结论不能转给每个固定 N,c 的稀疏特殊系数族或原实际坏 core 权。未全面审查这些论文证明，也不声称任何低秩专门定理不可能。

本轮新 ABS 正付款=0；未得到实际 B_c/A_c 下界、真实 T4^sep/V^-、条件奇偶联合供应或 signed energy。秩计算只用于定理准入失败说明，不新增替代证明目标或原必要门。保留 R42–46 原停止/重启条件：只有实际固定-N 原权供应或真实原下亏损/相关/ABS 的估计才计核心进展。停止上述高秩/随机系数直接调用；若出现保持全部原方程的低秩特殊估计及原权均匀性，才可重开。没有额外有限替身枚举，无 Lean、独立审查或同行评审。NOT_PROVED。
