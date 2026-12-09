# 55.2 Ratios：原中心化纤维方差的对角与短差值费用

日期 2026-12-09。基线 3ce0eb635d532965ac9e37c3f92ade42753d4386。固定每个充分大偶数 N；原 Omega_N,omega_m,Z_N,A_c,B_c,A_c^kappa,w,chi,eta,J_c,rho_c,D<=N^(2/3)、完整历史 X、ABS 和 signed fiber energy 全部保持。NEW_PAID_ABS=0, NOT_PROVED。

## 1. 原表达式
继承 R53–54。L=log N,w=log L,t=16w,delta=t/L,v=4log t,y=exp(v/delta),u=L/log y,ell=log u。A_x 为完整小素因子历史乘积，Z_x=Z_N pi(x) 为含 f_delta(A_x) 的原纤维总质量。R(m)=#prime r|m with y<r<=N^(1/8)，由 R29 E R/ell=1+o(1)，且 R/ell 一致可积。原 W(b)=mu²(b)f_delta(b)1_{P^-(b)>y,(b,N)=1}，H_{x,r}(b) 为 R53 原真实提取权，包含反射 P=N-A_xrb 真素数及全部 w,kappa,chi 和原合法条件；0<=H<=L。L_x(b)=sum_r H_{x,r}(b)；t_x=f_delta(A_x)/(ell Z_x) 对 Z_x>0。原 t_x sum W L_x=E[(R/ell) w kappa|X=x] <=E[R/ell|X=x]。不替换真实权。

典型历史 A_x<=N^(1/20) 上，R54 对实际 b 所交 dyadic I 给参考符号均值小量，并以 C_b（中心化表达式截到 [-1,1]）保持 D_pi(F)=D_pi(C_b)+o(lambda_N)。本轮不重复支付均值。对每个 I 记 W_I=sum_{b in I}W(b)>0，mean_I H_r=sum W H_r/W_I（W_I=0 时该块置零）。定义
\[
K_{x,I}(r,s)=\sum_{b\in I}W(b)H_r(b)H_s(b)
-\frac{(\sum W H_r)(\sum W H_s)}{W_I}.
\]
R54 中心化表达式 C(x) 的 Cauchy 上界为
\[
|C(x)|^2\le t_x^2 W_{\rm tot}(x)\sum_I\sum_{r,s}K_{x,I}(r,s),\quad W_{\rm tot}=\sum_I W_I ,
\tag{55.2.1}
\]
由在所有 I 上合并 Cauchy、sum W |mu-bar_mu_I|²<=W_tot（方差恒等式，mu²<=1）。总 covariance sum 非负，不声称每个 K 非负。

## 2. 真实典型历史的归一化
R28 TV e_N=dTV(pi,Q)=o(1)，Q 是冻结 Bernoulli 律，a_l=(l-1)/(l(l-2))(1-l^-delta)。原 Q(x)=prod_{l<=y,l∤N}(1+a_l)^-1 times prod_{l|A_x}a_l。因 N 偶，所有 l>=3，a_l<=1/l+O(1/l²)，prime Mertens 给 prod(1+a_l)<<log y；prod_{l|A_x}a_l>=f_delta(A_x)/A_x。故
\[
Q(x)\gg f_\delta(A_x)/(A_x\log y).
\]
定义 good histories T={A_x<=N^(1/20), pi(x)>=Q(x)/2, pi(x)>0}。由 R54 小 A_x 的原 TV 论证、Q{pi<Q/2}<=2e_N 及 pi 与 Q 的 TV，pi(T^c)=o(1)。这里没有把逐点 TV 当相对误差，也不给 e_N 一个未经证明的速率。R36 Z_N>>delta N，因此在 T 上
\[
t_x\ll A_x\log y/(\ell\delta N).
\tag{55.2.2}
\]
R54 的 dyadic I 只取与实际支持 b 相交者。因 b<=beta N/(A_x y)，所有这些 I 的上端 <=2 beta N/(A_x y)；W(b)<=1，故 W_tot<<N/(A_x y)。若无实际支持则 C=0。由此
\[
t_x W_{\rm tot}\ll \log y/(\ell\delta y).
\tag{55.2.3}
\]
该估计的关键是原真实纤维分母在典型历史上的可用下界，而非假设所有纤维有渐近式。

## 3. 对角与短距离配对的实际中心化费用
令 J=floor(sqrt y)。对每个 r，|r-s|<=J 的整数 s 至多 2J+1（只取实际素数更少）。由非负 H_s<=L，同一 I 上
\[
|K_{x,I}(r,s)|\le 2L\sum_{b\in I}W(b)H_r(b).
\]
这里正乘积项和减去的均值积分别有此一倍上界，不能仅把负项丢掉后声称绝对值小。定义原 (55.2.1) 内的近配对费用
\[
V_{\rm close}(x)=t_x^2 W_{\rm tot}(x)
\sum_I\sum_{|r-s|\le J}|K_{x,I}(r,s)|.
\]
由 (55.2.3) 与原提取正质量，
\[
V_{\rm close}(x)\ll
\frac{(2J+1)L\log y}{\ell\delta y}
 E[R/\ell|X=x]\quad(x\in T).
\]
于是
\[
\boxed{E_\pi[1_T V_{\rm close}]\ll
\frac{L\log y}{\ell\delta\sqrt y}(1+o(1))=o(1).}\tag{55.2.4}
\]
最后 y=exp(v L/t) 超过任意固定 L 的幂，delta=t/L，ell→∞；全部固定 N，原权与分母保留。包括 r=s 的对角和不同真素数的短差值。这个结论不是 R36 的 T4 重合项：这里是 R54 原 signed fiber extraction 的 covariance 二阶上界。尚未支付原 ABS 或 signed fiber energy。实际 C_b 可在 T^c 置零而保持原能量差 o(lambda_N)，由有界性、pi(T^c)=o(1)、R28/R29 能量连续性。没有假设未截断 C 有界。

在 T 上 (55.2.1) 可用 V_close + [t_x² W_tot sum_I sum_{|r-s|>J}K]_+ 上界；近配对已付期望小量，但远配对未付。远配对中的实际 H_r,H_s 仍含两枚真反射素数、原 w,kappa,chi 和历史。若 r/s 超过窗口比例 beta/alpha，则同一个 b 的支持不交，covariance<=0，可在上界中略去（直接来自中央窗口，不登记为另一个付款）。仍有大量可共同支持的远配对；没有证明其匹配主项或剩余小量。

## 4. 真实算术尝试及停止
检索 Green–Tao, Restriction theory of the Selberg sieve, https://www.numdam.org/item/JTNB_2006__18_1_147_0/（摘要），及 Lichtman–Teravainen 平均 Hardy–Littlewood–Chowla 的期刊可读摘录（https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/on-the-hardylittlewoodchowla-conjecture-on-average/C19085D31D180641DCE8C6208B5061DA）。前者上界筛相关、后者平均平移不直接提供原固定 N、A_x、r,s 的真实中心化差；没有调用为新供应。本次实际利用 support/graph degree 消去近 covariance；其余伸缩关联不能由同阶正上界替代。保留 R42–54 停止/重启，不重复参考均值、近配对截点、一般上筛或平均平移；仅实际原 fixed-N 算术相关或原 B/ABS/V^-、signed energy 足够估计方可登记核心进展。无新 ABS 付款。有限诊断为整数权替身 covariance 分解与近对费用，非原渐近或素数相关验证。无 Lean、独立审查、同行评审。NOT_PROVED。
