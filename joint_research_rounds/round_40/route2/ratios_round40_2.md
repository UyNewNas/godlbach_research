# 40.2 Ratios：原短长四全异相关的对数尺度近对付款

2026-12-09. 数学/Git 基线 231948348380a4a72de531a4bb51c59b1a8de8a0；原固定每个充分大偶数 N，R36/R37.2/R38.2/R39.2 的真实反射素数、平方自由、core、原权 w,chi,omega_m,Z_N,a_c^*,原 ABS、原 signed energy 不变。NOT_PROVED。仅 Ratios，不改冻结路线。

## 1. 实质新付款与范围

沿用 R36 定义 L=log N,t=16log L,delta=t/L,v=4log t,y=N^(v/t),u=t/v,ell=log u。原 1<c<=D<=N^(2/3)，m_c,rho_c,J_c,sigma_c,a_c^*=rho_c/(J_c m_c)。R38.2 短因子截断 R=N^(exp(-sqrt ell))，原 E_c^S={(r,s):y<r<s, r<=R, crs∈Omega_N}，二阶真实原权 b_{c,e}=omega_crs。R39.2 已证 1/2<=gamma=log D/L<=2/3 的 T1^S 主项，R38.2 已付双大素因子；不重算。此次直接支付 T4^S 中短因子在 loglog 尺度接近的区域。对任意 H_N>=1 且 H_N=o(ell)，令 T4^{sep} 保留原 T4^S 的四全异、两枚真实反射素数与所有权，仅另要求
\[
|\log\log r-\log\log r'|>H_N .
\]
证明
\[
\boxed{0\le T4^S-T4^{sep}\ll Z_N (1+H_N)/\ell=o(Z_N).}\tag{40.2.1}
\]
取 H_N=sqrt ell，则对保留的原配对（交换次序后）r'>r^{exp(sqrt ell)}，长素因子相应极强分离。此为真实 T4 的非负删项支付，非独立模型。并没有证明 T4^{sep} 匹配上界、原 ABS 或 signed energy。只是将原二阶硬域进一步限制；不再围绕此截断重复优化。

## 2. 从已证真实逐短因子上界支付实际四全异带

定义 B_c(r)=sum_{s:(r,s)∈E_c^S}omega_crs。R38.2 (38.2.4) 对所有原 c,r 一致给
\[
0\le B_c(r)\ll m_c/r.
\]
这使用真实两枚反射/长素数的统一 Selberg 正上界；此处不重新假定其渐近。由 T4^S 的有序四全异配对是 B_c(r)B_c(r') 中的子集，直接
\[
0\le T4^S-T4^{sep}
\ll \sum_c a_c^* m_c²
\sum_{y<r\le R,\ r\in P}\frac1r
\sum_{\substack{y<r'\le R,\ r'\in P\\
|\log\log r-\log\log r'|\le H_N}}\frac1{r'}.
\tag{40.2.2}
\]
所有原反射素数与原权在左侧仍保留；只在非负上界删四全异等限制。由 Mertens prime reciprocal sum，内区间为 [max(y,r^{e^-H_N}),min(R,r^{e^H_N})]，非空时两端 loglog 差<=2H_N；素数倒数和 O(1+H_N) 一致，包括端点和移动截点。外和<=ell+O(1)，因 log(log R/log y)=ell-sqrt ell<=ell。R37.2 (37.2.6) 的原完整参考质量 sum rho_c m_c/J_c<<Z_N/ell² 一致 D，故得 (40.2.1)。无 N 平均。若 H_N 是正比例 ell，则此证明只得 O(Z_N)，不允许免费删除。

## 3. 原余下真实算术条件

对固定 c 的同一四全异配对，真实 m=crs,m'=cr's' 都在 [alpha N,beta N]（alpha=8/27,beta=19/27）。若按 r<r' 定向，r'>r^{e^H_N}，则
\[
r'/r>y^{e^{H_N}-1},\qquad
\frac{\alpha}{\beta}\frac{r'}r\le s/s'\le
\frac{\beta}{\alpha}\frac{r'}r.
\tag{40.2.3}
\]
因 R38.2 的短长分离，四个粗素数跨角色自动互异，短角色的互异在新范围自动成立，长角色亦由上述强分离成立（但在原求和定义仍保留全部限制）。反射真素数 p=N-crs 与 p'=N-cr's' 的值并不因长短素因子强分离而远离；m/m' 仍只受中央窗控制，不能误称 p,p' 具有大间距。原 \(\omega_{crs}\omega_{cr's'}\) 与 a_c^* 全部不变。

继承 R36 D0+D1=o(Z_N)、R38.2 T4-T4^S=o(Z_N)、R39.2 T0,T1 主项，得到
\[
V_N=T4^{sep}-2\gamma Z_N+o(Z_N),\qquad 1/2\le\gamma\le2/3 .
\]
特别 D=N^(2/3)，所需充分门仍是 T4^{sep}<=4Z_N/3+o(Z_N)，或直接较弱的原 V^-_{N,S}=o(Z_N)。现有上筛只能给 O(Z_N)，没有匹配常数。较小 D 的 T1、额外 1/t 误差、原 signed fiber energy 保持开放。此次二阶删项不自动成为单侧供应 B_c 的删项，因为它删除的是一对边之间的关系，不是某个单独边集。

## 4. 实际新工具尝试及停止

查询 Lichtman https://arxiv.org/abs/2309.08522 的 Goldbach beyond square root 及其双线性分布描述（本轮只重查摘要/索引；R36 的原文参数准入审查继承），以及 Tao 的 general parity obstruction https://terrytao.wordpress.com/2014/11/21/a-general-parity-problem-obstruction/ 的公开说明。短长角色分离确实适合分层求和，却并没有使同一固定 c 的两对线性形式 s,N-crs 和 s',N-cr's' 变为可直接套用有限复杂度素数定理的形式。若直接将 cr,cr' 看作 AP 模数，父 core 可达 N^(2/3)，r,r' 仍为 N^o(1)；普通 BV 不能覆盖，亦没有验证移动大模数 well-factorable 系数及真实双反射相关。若先冻结短因子并在 c 上平均，则仍需原 c 权和两枚真实反射素数，不能用对几乎所有 N 的结果。谱矩阵、随机抽样和独立短尺度模型亦不能从单个 B_c(r) 上界推出该 off-band 相关的匹配常数。此次未找到可以合法进入该剩余算术门的文献；不是声称穷尽所有定理。

停止重复 T0/T1 已付区间、重合项、双大素因子及本轮 loglog 近对截断；不再增加同一类域缩减来代替真实下亏损。只有实际同 N、原 core 权的 T4^{sep} 匹配上界、原 V^- 或 ABS 小量出现才计作核心进展。若需要额外 1/t 速率须重新支付本轮及 R38.2 的 o(1) 误差。原 signed energy 独立开放。其它三线冻结条件未改。

有限诊断 check.js 实际执行，使用真反射素数、有限 core 和正整数替身权，验证有序四全异带分割、双边正包络与分离的长因子比例。不模拟渐近 delta，不以有限样本代替 Mertens 或渐近相关。无 Lean、独立第二审查或人类同行评审。NOT_PROVED。
