# 第六轮：原导子窄矩形可直接支付；密集可分门槛与三轴 16 块

**日期：2026-12-06，Asia/Shanghai。状态：局部逐中心上界；强哥德巴赫未证。**

本轮修正第五轮的研究优先级：对既定极窄矩形，要求任意对数消去过强。保留原 \(b_qT_q\)，先完成全部小素因子的带符号重求和，再分别控制其正、负两部分，可用普通整数上的 Selberg 上筛直接支付：
\[
 \boxed{\limsup_{\substack{N\to\infty\\2\mid N}}
 \frac1{Q_N}\left|\sum_{q=spr}b_qT_q[A_{\rm rem}]\right|
 \le \frac{100e^{-\gamma}}3
       \log\frac{.20001}{.19999}
       \log\frac{.30131}{.30129}
 <1.262\cdot10^{-7}.}                                      \tag{1}
\]
所有 \(s\) 均包括在内，仍是指定偶数的结论。它只支付这个矩形，不是整个中等导子余项。不能把其微小费用推广到宽区域，也没有证明第五轮更强的 \(O_A(x\log^{-A}x)\) 目标。

另两项结果：Polymath 的密集可分 Type I/II 定理在这些模数上直接不准入；三轴精确余项可从 60 个等值块改写成 16 个不交累计块，支持与误差预算不变。

## 1. 对象与范围

取
\[
 x=2N/3,\quad L=\log x,\quad I_x=(x/2,x],\quad
 w=e^{L^{1/10}},\quad S=e^{L^{1/5}}.
\]
记
\[
 \mathfrak S(N)=2C_2\!\prod_{\ell\mid N,\ell>2}\frac{\ell-1}{\ell-2},
 \quad C_2=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right),
 \quad Q_N=\mathfrak S(N)x/(2L).
\]
原模数为平方自由 \(q=spr\le x\)，其中
\[
 P^+(s)\le w,\quad (spr,N)=1,\qquad
 p\in(x^{.19999},x^{.20001}],\quad
 r\in(x^{.30129},x^{.30131}],
\]
\(p,r\) 为真素数。原核与原系数不变：
\[
 T_q[F]=\sum_{t\in I_x,(t,q)=1}F(t)
   \prod_{\ell\mid q}\left(1_{\ell\mid N-t}-\frac1{\ell-1}\right),
\]
\[
 b_q=\mu(q)\sum_{\substack{j\le x/q\\(j,qN)=1}}
       \frac{\mu(j)}{\varphi(j)}\log\frac{x}{qj}.
                                                               \tag{2}
\]
下述估计事实上适用于所有
\[
 0\le F(t)\le 1_{t\in I_x}\,1_{P^-(t)\ge x^{1/7}}.              \tag{3}
\]
实际 \(A_{\rm rem}\) 满足 (3)。其两／三素因子条件只在做正上界时放宽成 (3)；不是把新包络当作与原源相等，也没有删除原反射浅筛。

记两个素数窗分别为 \(\mathcal P,\mathcal R\)，只保留与 \(N\) 互素的素数，且
\[
 H_p=\log(.20001/.19999),\qquad H_r=\log(.30131/.30129).
\]
这是常数宽度的指数窗口；不让其端点随 \(N\) 变化。

## 2. 原 \(b_q\) 的统一主项：没有剩余的 \(j\) 振荡可免费利用

### 2.1 一致于整个 \(s\le S\) 族的渐近式

对任意固定 \(\delta>0,A>0\)，偶数 \(K\le x^2\)、\(y\ge x^\delta\) 一致有
\[
 \sum_{\substack{j\le y\\(j,K)=1}}
 \frac{\mu(j)}{\varphi(j)}\log(y/j)
 =\mathfrak S(K)+O_{\delta,A}(L^{-A}).                         \tag{4}
\]
这里 \(\mathfrak S(K)\) 按上面的偶数奇异因子定义。它既允许 \(K\) 有大量小素因子，也允许其有增长的大素因子。

证明与原 PRIME_CONDUCTOR_LOG_MOMENT.md 的素数导子论证同源，但本页把统一参数核对到一般 \(K\le x^2\)。写
\[
 \sum_{(j,K)=1}\frac{\mu(j)}{\varphi(j)j^s}
 =\zeta(1+s)^{-1}\sum_{n\ge1}\frac{c_K(n)}{n^s}.
\]
局部系数为
\[
 c_K(\ell^a)=
 \begin{cases}
 \ell^{-a},&\ell\mid K,\\
 -\{\ell^a(\ell-1)\}^{-1},&\ell\nmid K,
 \end{cases}\qquad a\ge1.                                  \tag{5}
\]
因 \(2\mid K\)，第二行没有 \(\ell=2\) 的特殊零因子。于是
\[
 \sum_n|c_K(n)|\ll K/\varphi(K)\ll\log L,\qquad
 \sum_nc_K(n)=\mathfrak S(K).                                \tag{6}
\]
经典零点自由域给
\[
 M(u):=\sum_{k\le u}\frac{\mu(k)}k\log(u/k)
 =1+O_B((\log u)^{-B}),\qquad M(u)=O(1)\quad(u\ge1).
\]
所用的是无条件 \(\sum_{k\le u}\mu(k)\ll u e^{-c\sqrt{\log u}}\)，再分部求和；主常数由 \(1/\zeta(1+s)=s+O(s^2)\) 决定。来源见 §8。

令 \(\eta=1/\log L\)。对充分大的 \(x\)，
\[
 \sum_n|c_K(n)|n^\eta\ll L^C                                \tag{7}
\]
一致于 \(K\le x^2\)：不整除 \(K\) 的局部绝对尾为 \(O(\ell^{-2+\eta})\)；整除 \(K\) 的素数按 \(\ell\le L^2\) 与 \(\ell>L^2\) 分开，前者欧拉积为 \(L^{O(1)}\)，后者至多 \(O(L/\log L)\) 枚，每枚贡献 \(O(L^{-2+2/\log L})\)。故
\[
 \sum_{n>\sqrt y}|c_K(n)|\ll y^{-\eta/2}L^C
 \ll \exp(-c_\delta L/\log L)L^C.
\]
将 \(\sum_nc_K(n)M(y/n)\) 分成 \(n\le\sqrt y\) 与其余部分，即得 (4)。

在本矩形 \(q\le Sx^{.50132}<x^{.51}\) 最终成立，故 \(K=Nq\le x^2\)、\(y=x/q\ge x^{.49}\) 可统一应用。定义平方自由奇数上的
\[
 g(d)=\prod_{\ell\mid d}\frac{\ell-1}{\ell-2}.
\]
由于 \((q,N)=1\)，得到
\[
 \boxed{b_{spr}=\mu(s)\mathfrak S(N)g(s)g(p)g(r)+O_A(L^{-A}).}
                                                               \tag{8}
\]
两枚大素数使 \(\mu(pr)=+1\)。这里的主项符号是 \(\mu(s)\)，不能将其换成任意模数符号。

### 2.2 对原总和支付 \(s>S\) 及主项误差

对一切 \(q\le x\)，同一卷积及 \(M(u)=O(1)\) 给
\[
 |b_q|\ll Nq/\varphi(Nq)\ll\mathfrak S(N)g(q).               \tag{9}
\]
在 (3) 上所有 \(\ell\le w\) 均不整除 \(t\)。令 \(m=N-t\)，
\(\psi_\ell(m)=1_{\ell\mid m}-1/(\ell-1)\)。取
\(\xi=1/\log w=L^{-1/10}\)，则
\[
 \sum_{\substack{s>S\\P^+(s)\le w\\(s,N)=1}}\!
 g(s)|\psi_s(m)|
 \le e^{-L^{1/10}}
 \prod_{\substack{\ell\le w\\\ell\nmid N}}
 \{1+g(\ell)\ell^\xi|\psi_\ell(m)|\}.
\]
若 \(\ell\nmid m\)，局部因子是 \(1+\ell^\xi/(\ell-2)\)；若 \(\ell\mid m\)，它是 \(1+\ell^\xi\le1+e<4\)。因此全积
\[
 \ll L^C\tau(m)^2.
\]
大素数窗满足逐整数
\[
 \sum_{p\in\mathcal P}g(p)|\psi_p(m)|
 \ll \omega_{\mathcal P}(m)+\sum_{p\in\mathcal P}1/p\ll1,
\]
\(r\) 窗同理；常数只依赖固定端点。由 \(\sum_{m\le x}\tau(m)^2\ll xL^3\)，(9) 给
\[
 \sum_{s>S,p,r}|b_{spr}T_{spr}[F]|=O_A(xL^{-A}).           \tag{10}
\]
这里包括原来的 \(q\le x\) 限制；扩大到全部小素数组合只用于正上界。

在 \(s\le S\) 上，同样的绝对核总量是 \(xL^{O(1)}\)。故 (8) 的一致 \(O_A(L^{-A})\) 误差可一次合计为任意对数小量。这一步没有按 \(\#\{s\le S\}\) 支付。其后，将奇异主项重新补到全部 \(s\mid\prod_{\ell\le w,\ell\nmid N}\ell\)，仍由上述 Rankin 估计支付。

## 3. 完成小素数重求和，显露四个正计数

定义
\[
 P_N(w)=\prod_{\substack{\ell\le w\\\ell\nmid N}}\ell,\qquad
 V_N(w)=\prod_{\substack{\ell\le w\\\ell\nmid N}}
                  \frac{\ell-2}{\ell-1}.
\]
每个局部因子有精确恒等式
\[
 1-g(\ell)\left(1_{\ell\mid m}-\frac1{\ell-1}\right)
 =\frac{\ell-1}{\ell-2}(1-1_{\ell\mid m}).
\]
所以
\[
 \boxed{\sum_{s\mid P_N(w)}\mu(s)g(s)\psi_s(m)
       =V_N(w)^{-1}1_{(m,P_N(w))=1}.}                       \tag{11}
\]
这一步消费了原 \(\mu(s)\) 的全部符号，并保留一个实际反射浅筛；不是用随机独立性估计 \(T_q\)。

在 \(F\) 支撑上，若 \(\ell\le w\) 且 \(\ell\mid N\)，则 \(\ell\nmid t\) 自动保证 \(\ell\nmid m\)。因此 (11) 的浅筛在此等价于 \(P^-(m)>w\)。

大标签的 \(g(p)g(r)=1+O(x^{-.19999})\) 可以去掉。原 \((t,pr)=1\) 遮罩也可去掉并支付幂次误差：若 \(p\mid t\)，因 \(p\nmid N\) 必有 \(p\nmid m\)，相应核只为 \(-1/(p-1)\)；而每个 \(t\le x\) 至多有 \(O(1)\) 枚本窗口因子。合计误差为
\[
 O(x^{.80001}L^C).
\]
上述估计可在 (11) 前按绝对核进行，因此未假定被删点满足反射浅筛。

令
\[
 F_w(t)=F(t)1_{P^-(N-t)>w},\quad
 A_p(m)=\sum_{p\in\mathcal P}1_{p\mid m},\quad
 A_r(m)=\sum_{r\in\mathcal R}1_{r\mid m},
\]
\[
 h_p=\sum_{p\in\mathcal P}\frac1{p-1},\qquad
 h_r=\sum_{r\in\mathcal R}\frac1{r-1}.
\]
则原总和 \(\mathcal C_N(F)\) 有
\[
 \mathcal C_N(F)
 =\frac{\mathfrak S(N)}{V_N(w)}
 \{J_{11}-h_rJ_{10}-h_pJ_{01}+h_ph_rJ_{00}\}
 +O_A(xL^{-A})+O(x^{.80001}L^C),                           \tag{12}
\]
其中
\[
 J_{ij}=\sum_{t\in I_x}F_w(t)A_p(N-t)^iA_r(N-t)^j,
 \qquad i,j\in\{0,1\}.                                    \tag{13}
\]
四个 \(J_{ij}\) 都非负；\(J_{00}\) 不含任何标记。无需证明抵消就有
\[
 -h_rJ_{10}-h_pJ_{01}\le
 J_{11}-h_rJ_{10}-h_pJ_{01}+h_ph_rJ_{00}
 \le J_{11}+h_ph_rJ_{00}.                                 \tag{14}
\]

普通素数调和定理给
\[
 h_p=H_p+o(1),\quad \sum_{p\in\mathcal P}1/p=H_p+o(1),
\]
\(r\) 同理，一致于偶数 \(N\)：删去 \(p\mid N\) 的总调和质量为 \(O(x^{-.19999})\)，因为此类素数至多有固定个数。

## 4. 同一个不等筛限 Selberg 上界控制四项

取
\[
 z=x^{3/25}=x^{.12},\qquad R=x^{6/25}=x^{.24},
 \qquad D=R^2=x^{.48}.                                    \tag{15}
\]
有 \(w<z<x^{1/7}\)，且所有大标签均大于 \(z\)。

令 \(a\) 为 \(1,p,r,pr\) 中的一种。将 \(m=N-t=ah\) 参数化。原端点给反射区间 \(m\in I_x^*:=[x/2,x)\)，所以 \(h\in I_x^*/a\) 的区间长度恰为
\[
 X_a=x/(2a).
\]
实际原记录满足 \(P^-(h)>w\) 和 \(P^-(N-ah)\ge x^{1/7}>z\)。正上界中只要求后者大于 \(z\)。

对每个 \(\ell\le z\)，筛去的 \(h\bmod\ell\) 类数为
\[
 \nu_N(\ell)=
 \begin{cases}
 2,&\ell\le w,\ \ell\nmid N,\\
 1,&\ell\le w,\ \ell\mid N,\\
 1,&w<\ell\le z.
 \end{cases}                                             \tag{16}
\]
因为 \((a,\prod_{\ell\le z}\ell)=1\)，此类数与 \(a\) 无关。\(2\mid N\) 保证 \(\nu_N(2)=1<2\)，所有局部密度都合法。CRT 的余项是 \(O(\nu_N(d))\)。

设
\[
 W_N(z,w)=\prod_{\ell\le z}(1-\nu_N(\ell)/\ell),\qquad
 P_1(z)=\prod_{\ell\le z}(1-1/\ell).
\]
逐素数比较得到**精确**消去：
\[
 \boxed{W_N(z,w)=V_N(w)P_1(z).}                            \tag{17}
\]
这正是保留反射浅筛的重要性；若在 (12) 前丢掉它，就会多出一个增长的 \(\log w\) 因子。

应用 Selberg 上筛，令
\[
 u(\ell)=\frac{\nu_N(\ell)}{\ell-\nu_N(\ell)},\qquad
 G(R)=\sum_{\substack{d\le R\\d\mid P(z)}}u(d).
\]
完整正和为 \(G(\infty)=W_N(z,w)^{-1}\)。归一化成独立素因子选择的概率测度后，
\[
 \mathbb E(\log d)
 =\sum_{\ell\le z}\frac{\nu_N(\ell)\log\ell}{\ell}
 \le\log z+\log w+O(1).
\]
Markov 不等式给
\[
 G(R)\ge
 \left(1-\frac{\log z+\log w+O(1)}{\log R}\right)G(\infty)
 =\left(\frac12-o(1)\right)G(\infty).                      \tag{18}
\]
这是对**筛分母的正测度**使用概率，不是假定原素性独立。

Selberg Theorem 30 的余项可用
\[
 \sum_{d\le R^2}\tau_3(d)\nu_N(d)
 \le\sum_{d\le R^2}\tau_6(d)
 \ll R^2(\log R)^5
\]
控制；平方自由支撑上 \(\tau_3(d)\nu_N(d)\le6^{\omega(d)}=\tau_6(d)\)。因此一致于所有实际 \(a\)，
\[
 \#\{h\in I_x^*/a:P^-(h)>w,\ P^-(N-ah)>z\}
 \le(2+o(1))\frac{x}{2a}V_N(w)P_1(z)
       +O(x^{.48}L^5).                                   \tag{19}
\]

分别在 \(a=1,p,r,pr\) 上求和，(19) 控制四个 \(J_{ij}\)；它们的主项具有相同结构，双标签时乘 \((H_p+o(1))(H_r+o(1))\)，单标签时乘相应一个因子。最坏取整总费用来自 \(pr\)：
\[
 \#\mathcal P\,\#\mathcal R\,x^{.48}L^5
 \ll x^{.50132+.48}L^5=x^{.98132}L^5.                     \tag{20}
\]
乘回 \(\mathfrak S(N)/V_N(w)\ll L^C\)，仍有固定幂节省。四个实际计数没有要求任何超半级分布定理。

## 5. 原矩形的支付常数与回传至第五轮主和

将 (19) 代入 (14)，正部两项、负部两项的上界相同。由
\[
 LP_1(z)=\frac{25e^{-\gamma}}3+o(1)
\]
得到
\[
 \boxed{
 |\mathcal C_N(F)|
 \le\left(\frac{100e^{-\gamma}}3+o(1)\right)H_pH_rQ_N
 +O(x^{.98132}L^C)+O_A(xL^{-A}).}                         \tag{21}
\]
最后两个误差可吸收到 \(o(Q_N)\)。所有常数一致于指定偶数 \(N\) 及满足 (3) 的实际 \(F\)。

\(100e^{-\gamma}/3<19\)，且精确有理对数界给
\[
 19\log\frac{20001}{19999}\log\frac{30131}{30129}
 <1.262\cdot10^{-7}.                                      \tag{22}
\]
因此对 \(F=A_{\rm rem}\) 得 (1)。第五轮桥
\[
 \mathcal C_N(A_{\rm rem})
 =\mathfrak M_N+O(x^{.80001}L^4)+O_A(xL^{-A})
\]
还将同一归一化界传给其完整频谱 \(\mathfrak M_N\)。

**范围边界：**

1. 第五轮的强目标 \(\mathfrak M_N=O_A(xL^{-A})\) 仍未证明，但这个固定矩形无需等待该强目标，已可按 (21) 收费。
2. \((0.04268+o(1))Q_N\) 是整个尚余中等导子族的目标，不是本矩形的已分配独立余额。本页没有把全局缺口改写成 \(0.04268-1.262\cdot10^{-7}\)：还需确认完整覆盖、重叠及其他家族费用。
3. 把宽区域任意细分不会使总费用趋零。各矩形费用含 \(H_pH_r\)，求和趋向非零的二维调和积分。窗口趋零只缩小这一块的实际算术质量。
4. 多于两枚非小素因子的导子，以及端点接近 \(q=x\) 的族，未包含在 (21)。
5. 没有新的素数对下界，也没有绕过全局奇偶性障碍。

### 5.1 一般固定矩形、有限覆盖及费用积分

上述证明的宽度依赖可以完整保留。令两个固定、互不相交且有次序的标签窗为
\[
 p\in(x^{a_0},x^{a_1}],\quad r\in(x^{b_0},x^{b_1}],
 \qquad 0<a_0<a_1\le b_0<b_1,
 \quad \Gamma=a_1+b_1<1.
\]
仍只取两枚 \(>w\) 的大素因子，并保留同样的小 \(s\)、原 \(b_q,T_q\) 与单位条件。取固定参数 \(\sigma,\rho\) 满足
\[
 0<\sigma<\min\{1/7,a_0,b_0\},\qquad
 \sigma<\rho,\qquad 2\rho+a_1+b_1<1.                     \tag{23a}
\]
此处 \(z=x^\sigma,R=x^\rho\)；\(\rho\) 是筛权截点指数，不是源的粗度 \(1/7\)。对任意满足 (3) 的正源 \(F\)，记本矩形的原有符号和为 \(\mathcal C_N(F;B)\)。则
\[
 \boxed{\limsup_{2\mid N\to\infty}
 \frac{|\mathcal C_N(F;B)|}{Q_N}
 \le C(\sigma,\rho)
     \log\frac{a_1}{a_0}\log\frac{b_1}{b_0},\qquad
 C(\sigma,\rho)=\frac{2e^{-\gamma}}
 {\sigma(1-\sigma/\rho)}.}                               \tag{23b}
\]
陈述也允许 \(F=F_N\)，因为证明只用 (3)，隐常数与 \(F\) 无关。

证明只改变 §4 的三个参数位置。原系数渐近可取任意固定
\(\delta<1-\Gamma\)，因为 \(S=x^{o(1)}\)；Rankin 小因子尾不变。筛分母现在有
\[
 G(R)\ge(1-\sigma/\rho-o(1))W_N(z,w)^{-1}.
\]
四个正计数的最坏取整总误差为
\[
 O(x^{2\rho+\Gamma}L^C),
\]
小于 \(x\) 一个固定幂。大标签局部权和单位遮罩的误差为
\(O(x^{1-\min(a_0,b_0)}L^C)\)。每个正／负部分各含两项，故除以 \(Q_N\) 后的系数是
\(2LP_1(z)/(1-\sigma/\rho-o(1))\)，即 (23b)。所有极限均对固定矩形、固定参数先取 \(N\to\infty\)，没有让渐近常数随网格大小暗中变化。

**允许确定的标签剪裁。** 同一界也适用于在原和中乘上任意
\(0\le\theta_N(p,r)\le1\)，只要求它依赖于 \(N,p,r\)，不依赖于 \(s,t\)。记所得和为
\[
 \mathcal C_N(F;B,\theta)
 =\sum_{\substack{q=spr\le x\\
          (\log_xp,\log_xr)\in B}}
       \theta_N(p,r)b_qT_q[F],
\]
其余平方自由、互素及 \(P^+(s)\le w\) 条件仍按原定义保留。先对每一对 \((p,r)\) 完整求 \(s\)，(11) 不变；(8) 的误差、Rankin 尾和单位遮罩误差也一致，因为 \(|\theta|\le1\)。设 \(\delta_p(m)=1_{p\mid m}\)、\(\lambda_p=(p-1)^{-1}\)，完成小素数后剩下
\[
 \sum_{t\in I_x}F_w(t)\sum_{p,r}\theta_N(p,r)
 [\delta_p(m)\delta_r(m)-\lambda_r\delta_p(m)
       -\lambda_p\delta_r(m)+\lambda_p\lambda_r].
\]
四个计数的权均非负，符号依次为 \(+,-,-,+\)。其正部两项分别不超过全矩形的
\(J_{11}\) 与 \(h_ph_rJ_{00}\)，其负部的绝对值分别不超过
\(h_rJ_{10}\) 与 \(h_pJ_{01}\)。因此仍使用 (14) 的两组上界，得到与 (23b) 完全相同的费用和误差，且一致于这类 \(\theta_N\)。这并非对带符号总和使用绝对值的单调性；也没有允许 \(s\)-依赖的剪裁破坏小素数重求和。

**有限不交覆盖。** 设 \(B_1,\ldots,B_J\) 是有限个两两不交的半开指数矩形，各自满足 (23a)，并有各自合格的实际正源 \(F_j\)。每个 \(q=spr\) 的有序大素数对 \(p<r\) 唯一，所以这种覆盖不重复收费。由三角不等式，
\[
 \limsup_{2\mid N\to\infty}
 \frac{\left|\sum_{j=1}^J\mathcal C_N(F_j;B_j)\right|}{Q_N}
 \le\sum_{j=1}^J C(\sigma_j,\rho_j)
       \log\frac{a_{1j}}{a_{0j}}\log\frac{b_{1j}}{b_{0j}}.
                                                               \tag{23c}
\]
若所有矩形均满足
\(\min(a_{0j},b_{0j})>.12\)、\(a_{1j}+b_{1j}<.52\)，则可统一取
\(\sigma=.12,\rho=.24\)，得到粗而安全的
\[
 \boxed{\text{覆盖费用}<19\sum_j
       \log\frac{a_{1j}}{a_{0j}}\log\frac{b_{1j}}{b_{0j}}.} \tag{23d}
\]
对数面积正是 \(\iint_{\cup B_j}d\alpha\,d\beta/(\alpha\beta)\)；细分不会使它消失。

**局部最优常数的条件。** 对固定 \(\rho\)，\(\sigma(1-\sigma/\rho)\) 在 \(\sigma=\rho/2\) 取得最大值 \(\rho/4\)。若
\[
 \frac{1-\Gamma}{4}<\min\{1/7,a_0,b_0\},                 \tag{23e}
\]
便可依次取固定 \(\rho\uparrow(1-\Gamma)/2\)、\(\sigma=\rho/2\)，得到 (23b) 常数的下确界
\[
 \frac{16e^{-\gamma}}{1-\Gamma}.                          \tag{23f}
\]
所有单次应用仍保留 \(2\rho+\Gamma<1\) 的严格余量。因为左侧同一个 limsup 与参数选择无关，才可在得到每个固定参数的上界后取下确界。若 (23e) 不成立，就必须在源粗度或标签下端处截住，不能使用 (23f)。

在有统一正距离的紧区域内，固定有限网格上逐块应用，再让网格加细，可得到候选连续费用密度
\[
 \frac{16e^{-\gamma}}{1-\alpha-\beta}
      \frac{d\alpha\,d\beta}{\alpha\beta},               \tag{23g}
\]
但仅限 \((1-\alpha-\beta)/4<\min(1/7,\alpha,\beta)\) 且
\(\alpha+\beta<1\) 有固定余量的区域。若区域尚有边界余块，必须用有限外覆盖将其对数面积及费用一起支付，不能把边界相关直接设为零。

**一个包含原窄矩形的较宽具体候选。** 取
\[
 \Omega_0=(.199,.2005]\times(.3008,.3014].                 \tag{23h}
\]
它满足最大指数和 .5019<.52；因此对任何合格正源 \(F\)，包括完整原两／三素数正源 \(A\)，已有
\[
 \limsup\frac{|\mathcal C_N(F;\Omega_0)|}{Q_N}
 <19\log\frac{401}{398}\log\frac{1507}{1504}
 <2.844\cdot10^{-4}.                                    \tag{23i}
\]
最后一界由精确有理对数区间核验。这首先是 (23b) 的已证正源应用；完整符号源 \(H=A-B+R_{\rm sq}\) 的回传在本节末按明确的继承输入完成。保留完整 \(A\)：第五轮 \(G_1,G_2\) 的消去窗针对旧模数范围选择，扩大模数后不自动把 \(A\) 换成原 \(A_{\rm rem}\)。

**进入 .04268 总预算的准入式。** 必须先有原实际余项的无重叠恒等分解
\[
 \mathcal R_N^{\rm middle}
 =\sum_{j=1}^J\mathcal C_N(F_j;B_j)
   +\mathcal R_N^{\rm uncovered}+o(Q_N),                 \tag{23j}
\]
其中 \(o(Q_N)\) 的全部源桥已经证明，且未覆盖部分包括其他比例、多于两枚大素数等实际家族。若再独立证明
\[
 \limsup\mathcal R_N^{\rm uncovered}/Q_N\le C_{\rm other},
 \quad
 C_{\rm other}+\sum_j C(\sigma_j,\rho_j)
    \log(a_{1j}/a_{0j})\log(b_{1j}/b_{0j})<.04268,
                                                               \tag{23k}
\]
才能关闭该总预算。下面 §5.2 给出基准实际支持的一次完整分类和相应分解，但没有供应 \(C_{\rm other}\)，也没有给出覆盖全部余项且总费用满足 (23k) 的界。\(\Omega_0\) 只是具体的局部支付区。

#### 继承输入下的 Ω0 完整符号源推论

本小节只核对现有输入的接口。原对象及其精确中心化见
[第一轮 conductor_continuation.md §0](sandbox:/workspace/scratch/616cb235e960/restored/round1/goldbach-continuation-20261206/conductor_continuation.md)；原行权与碰撞说明见
[TWO_LAYER_SEMIPRIME_BAND.md §3](sandbox:/workspace/scratch/616cb235e960/restored/round1/goldbach-continuation-20261206/original/TWO_LAYER_SEMIPRIME_BAND.md) 及
[AUDIT_300152.md §1、§7](sandbox:/workspace/scratch/616cb235e960/restored/round1/goldbach-continuation-20261206/original/AUDIT_300152.md)。使用 \(v=.498,z_0=x^{1/7}\)，保留
\[
 K_v(n)=\frac{1_{\{\mu^2(n)=1,\ P^-(n)\ge z_0,
                       \ \Omega(n)\in\{1,2\}\}}}
                  {1+\omega_{\le x^v}(n)},\qquad
 A_{\rm row}(t)=\sum_{\substack{z_0\le\ell\le x^v\\
                              \ell\mid t,\ \ell\ {\rm prime}}}
                              K_v(t/\ell),
\]
以及原 \(c_\ell=M_\ell/J_\ell\) 的 \(B\)。在平方自由 \(t\) 上，分母正好是可选标记数，故 \(A_{\rm row}=A\)；其余差额保持为
\[
 H=A_{\rm row}-B=A-B+R_{\rm sq}.                         \tag{23l}
\]
这里 \(A\) 是完整的平方自由二／三素因子源，全部素因子至少 \(z_0\)、最小素因子不超过 \(x^v\)，没有使用 \(G_1,G_2\)。每行有限和的中心化仍给 \(T_1[H]=0\)。

**平方碰撞在全导子上的费用。** 设
\[
 E_{\rm sq}=\{t\in I_x:\ \exists\ell\ge z_0,
                       \ell\ {\rm prime},\ \ell^2\mid t\}.
\]
上述原行公式给 \(0\le R_{\rm sq}(t)\le7\,1_{E_{\rm sq}}(t)\)，且
\(\#E_{\rm sq}\ll x\sum_{\ell\ge z_0}\ell^{-2}\ll x^{6/7}\)。为将这项真实支持界传到本页的全部原核，对 \(m=N-t\in[x/2,x)\) 和平方自由 \(q\) 使用
\[
 |\psi_q(m)|\le
 \sum_{\substack{a\mid q\\a\mid m}}\frac{\varphi(a)}{\varphi(q)}.
\]
[TWO_LAYER_CONDUCTOR_TAIL.md 式 (6)](sandbox:/workspace/scratch/616cb235e960/restored/round1/goldbach-continuation-20261206/original/TWO_LAYER_CONDUCTOR_TAIL.md) 的统一 \(|b_q|\ll\log L\)，以及该页的倒欧拉函数调和界，给出
\[
 \sum_{\substack{q\le x\\\mu^2(q)=1,\ (q,N)=1}}
       |b_q|\,|\psi_q(m)|
 \ll (\log L)\sum_{a\mid m}\sum_{b\le x/a}\frac1{\varphi(b)}
 \ll L^C\tau(m).                                         \tag{23m}
\]
删除外层 \((t,q)=1\) 只是在这条正上界中扩大求和。故 Cauchy 与
\(\sum_{m\le x}\tau(m)^2\ll xL^3\) 给
\[
 \boxed{\sum_{\substack{q\le x\\\mu^2(q)=1,\ (q,N)=1}}
       |b_qT_q[R_{\rm sq}]|
 \ll L^C\sum_{t\in E_{\rm sq}}\tau(N-t)
 \ll x^{13/14}L^C.}                                      \tag{23n}
\]
这是一个足够的固定幂节省，因而可用于任意导子子族及上述 \(0\le\theta\le1\)。此核费用核对没有把原来的 \(A_{\rm row}\) 与 \(A\) 声称为逐整数相等。

**对照 \(B\) 的完整小因子范围。** 继承
[第一轮 conductor_continuation.md 引理 B](sandbox:/workspace/scratch/616cb235e960/restored/round1/goldbach-continuation-20261206/conductor_continuation.md)，亦即
[第一轮主报告 §3.1、式 (3.1)](sandbox:/workspace/scratch/616cb235e960/restored/round1/goldbach-continuation-20261206/goldbach_continuation_20261206.md)：对每个固定 \(\varepsilon,D>0\)，
\[
 \sum_{\substack{1<q\le x^{.502-\varepsilon}\\
                  \mu^2(q)=1,\ (q,N)=1}}
      |b_qT_q[B]|\ll_{D,\varepsilon}xL^{-D}.
\]
取 \(\varepsilon=1/20000=.00005\)。当 \(s\le S\) 且
\((\log_xp,\log_xr)\in\Omega_0\) 时，
\[
 q\le Sx^{.5019}=x^{.5019+L^{-4/5}}
                  \le x^{.50195}=x^{.502-\varepsilon}
\]
对充分大 \(N\) 成立。余下 \(s>S\) 不能凭此截点略去：原
\(B(t)\ll L^{-1/2}1_{P^-(t)\ge Y}\)，其中 \(Y=e^{\sqrt L}>w\)，所以 (10) 的绝对 Rankin 证明原样适用。那一步只要求源有界、避开 \(\le w\) 的素数及固定标签窗，不要求它达到 \(x^{1/7}\)-粗度。也可直接引用
[PRIME_CONDUCTOR_SMALL_FACTORS.md 式 (4)](sandbox:/workspace/scratch/616cb235e960/restored/round1/goldbach-continuation-20261206/original/PRIME_CONDUCTOR_SMALL_FACTORS.md) 的原尾界。于是包括全部实际 \(s\)、仍有 \(q\le x\) 时，
\[
 \boxed{\sum_{q=spr\in\mathcal Q_N(\Omega_0)}
       |b_qT_q[B]|\ll_D xL^{-D}.}                         \tag{23o}
\]
这里 \(\mathcal Q_N(\Omega_0)\) 表示原平方自由、\((q,N)=1\)、
\(P^+(s)\le w\) 及两个标签在 \(\Omega_0\) 的完整导子族；所有这类 \(q>1\)。本小节核对了引理 B 的适用范围，没有重新证明该解析输入。

由 (23l)、(23n)、(23o)，对全矩形及任意上述标签选择都有
\[
 \mathcal C_N(H;\Omega_0,\theta)
 =\mathcal C_N(A;\Omega_0,\theta)
       +O_D(xL^{-D})+O(x^{13/14}L^C).
\]
结合已证的正源上界，得到继承输入下的完整符号源推论
\[
 \boxed{\limsup_{\substack{N\to\infty\\2\mid N}}
  \frac{|\mathcal C_N(H;\Omega_0,\theta)|}{Q_N}
 \le\frac{100e^{-\gamma}}3
        \log\frac{401}{398}\log\frac{1507}{1504}
 <2.844\cdot10^{-4}.}                                    \tag{23p}
\]
正源筛余项为 \(O(x^{.9819}L^C)\)，标签单位遮罩误差为
\(O(x^{.801}L^C)\)，此外分别保留上述平方项与任意对数小量；它们都为 \(o(Q_N)\)，且一致于 \(\theta_N\)。

最后，[TWO_LAYER_CONDUCTOR_TAIL.md 式 (5)](sandbox:/workspace/scratch/616cb235e960/restored/round1/goldbach-continuation-20261206/original/TWO_LAYER_CONDUCTOR_TAIL.md) 本来就在同一原权下给
\[
 E^\circ(N)=\sum_{\substack{q\le x\\\mu^2(q)=1,\ (q,N)=1}}
                 b_qT_q[H]+O_D(xL^{-D}).
\]
因此 (23p) 是该原总和中指定导子子族的费用，既不换源，也不换系数。它没有重证这一原全和恒等式的解析误差链，更没有重证第五标记数值账本所用的分布输入。

### 5.2 原剩余支持、未覆盖族与整域收费的停止信号

**固定使用 .04268 的基准支持。**
[QUARTER_PACKET_JOINT.md 开头](sandbox:/workspace/scratch/616cb235e960/restored/round1/goldbach-continuation-20261206/original/QUARTER_PACKET_JOINT.md) 定义已处理并集
\[
 \mathcal U=\{q\le x:\mu^2(q)=1,\ (q,N)=1,\quad
  \omega_{>w}(q)\le1\ \text{或没有 }w<p\le x^{1/4}
                                      \text{ 整除 }q\}.
\]
故在原全部平方自由、与 \(N\) 互素导子中的精确补集是
\[
 \boxed{\mathcal D_{\rm rem}=
 \{q\le x:\mu^2(q)=1,\ (q,N)=1,\quad
     \omega_{>w}(q)\ge2,\quad
     \exists p\mid q:\ w<p\le x^{1/4}\}.}                \tag{23q}
\]
[FOURTH_MARK_SEVENTH_ROOT.md 最后一节“第五枚真实标记的独立增量”](sandbox:/workspace/scratch/616cb235e960/restored/round1/goldbach-continuation-20261206/original/FOURTH_MARK_SEVENTH_ROOT.md) 更新的是这个四次根并集的上界和同一来源预算：已处理部分采用 .42611，剩余充分线为 .04268；没有把 (23q) 换成另一个支持。这些全局价格与标记分布转移在本轮仍为继承输入。

**使用原低 \(d\) 删除后的精确分类。** 将每个原 \(q\) 唯一写成
\[
 q=sd,\quad s=\prod_{\substack{\ell\mid q\\\ell\le w}}\ell,
 \quad d=\prod_{\substack{\ell\mid q\\\ell>w}}\ell,
 \quad J=\lfloor(\log L)/10\rfloor.
\]
同一原稿“余下导子的两个素数如何分布”式 (5) 允许删除
\[
 \mathcal D_{\rm low}=\{q\in\mathcal D_{\rm rem}:
                     d\le\sqrt x,\ \omega(d)\le J\},
 \qquad \sum_{q\in\mathcal D_{\rm low}}b_qT_q[H]=o(Q_N).
                                                               \tag{23r}
\]
原文还允许按 \(d\) 选定任意子集；此处保留其“先合计所有小素因子符号”的口径，不把它改成每个 \(s\) 项的绝对界。本页只引用该删除，不另行重证。对充分大 \(N\) 有 \(J\ge2\)，此后支持准确分为两个不交族：
\[
\begin{aligned}
 \mathcal D_2={}&\{q=spr:\ \mu^2(q)=1,\ (q,N)=1,\ q\le x,
       \ P^+(s)\le w,\\
     &\hspace{37mm}w<p\le x^{1/4}<r,\quad pr>\sqrt x\},\\
 \mathcal D_{\ge3}={}&\{q=sd\in\mathcal D_{\rm rem}:\quad
       \omega(d)\ge3,\quad[d>\sqrt x\ \text{或}\ \omega(d)>J]\},\\
 \mathcal D_{\rm rem}\setminus\mathcal D_{\rm low}
       ={}&\mathcal D_2\ \dot\cup\ \mathcal D_{\ge3}.
\end{aligned}                                                \tag{23s}
\]
二大素因子情形若两个因子都不超过 \(x^{1/4}\)，便落在被删的 \(pr\le\sqrt x\) 中，故这里必有 \(r>x^{1/4}\)。三枚以上的族仍要求至少一枚因子在 \((w,x^{1/4}]\)，包含随 \(N\) 增长的因子个数；它不是一个二维标签域。

对 \(\mathcal D_2\)，写 \(\alpha=\log_xp,\beta=\log_xr\)，实际指数限制为
\[
 L^{-9/10}<\alpha\le1/4,\qquad \beta>1/4,\qquad
 \alpha+\beta>1/2,\qquad
 \alpha+\beta\le1-\log_xs.                              \tag{23t}
\]
这不是具有统一内距的固定紧域：它逼近 \(\alpha=0\) 与
\(\alpha+\beta=1\)。§5.1 单个固定参数的矩形证明不能直接取这两个端点；它也没有覆盖 \(\mathcal D_{\ge3}\)。后续局部源消去还可能缩小这些候选族，(23s) 只是接受原 (23r) 后的基准精确分类，不声称每个候选都在此前每个局部操作后仍有贡献。

**\(\Omega_0\) 的剪裁与一次真实分解。** 整个 \(\Omega_0\) 位于基准 \(\mathcal D_{\rm rem}\) 的二标签形状内，但其下角指数和
\(.199+.3008=.4998<.5\)，不能声称它全在 \(\mathcal D_2\) 内。取
\(\theta_N(p,r)=1_{pr>\sqrt x}\)。这是上节允许的确定标签选择，故 (23p) 直接支付
\(\mathcal Q_N(\Omega_0)\cap\mathcal D_2\)，无需对带符号总和作单调性推断。也可以按原 (23r) 对所选 \(d=pr\) 的低区作有符号删除，两种回传的支持相同。

于是，在明确继承 (23r) 时，基准剩余和有实际分解
\[
\begin{aligned}
 \sum_{q\in\mathcal D_{\rm rem}}b_qT_q[H]
 ={}&\mathcal C_N(H;\Omega_0,1_{pr>\sqrt x})\\
 &+\sum_{\substack{q=spr\in\mathcal D_2\\
              (\log_xp,\log_xr)\notin\Omega_0}}b_qT_q[H]
   +\sum_{q\in\mathcal D_{\ge3}}b_qT_q[H]+o(Q_N).
\end{aligned}                                                \tag{23u}
\]
已支付的是第一项；另外两项没有由本页给出足以关闭 .04268 的界。

**不能混用巨素因子负信用账本。** .04268 保留基准剩余中的巨素因子分支。若先使用真实短素数负信用删除某些巨素因子族，余下阈值和集合一起改变；
[第一轮主报告 §2](sandbox:/workspace/scratch/616cb235e960/restored/round1/goldbach-continuation-20261206/goldbach_continuation_20261206.md) 明确登记的 .00271 与 .00030 属于这种不同账本。不能把其支持删除借给 (23q)，却继续保留 .04268 全部额度；也不能把并行 .02497 账本叠加进来。

**本轮绝对收费法的具体整域停止信号。** 在基准二大素因子指数域中取
\[
 B_*=(.18,.22]\times(.33,.37].
\]
它有 \(.51<\alpha+\beta\le.59\)，且小标签在四次根以下、大标签在四次根以上；对 \(s\le S\)，原 \(spr\le x\) 最终自动满足。所以该固定内盒确实位于 (23t) 的基准候选域内。任何符合 (23a) 且与 \(B_*\) 有正面积交集的定价矩形，其 \(\Gamma=a_1+b_1\ge.51\)。无论源粗度是否允许达到局部最优值，总有
\[
 \sigma(1-\sigma/\rho)\le\rho/4,\qquad
 C(\sigma,\rho)\ge\frac{16e^{-\gamma}}{1-\Gamma}
                       \ge\frac{16e^{-\gamma}}{.49}.
\]
因此，若只用 (23b) 的矩形价格及 (23c) 的费用求和去覆盖整个 \(B_*\)，即使容许重叠、标签剪裁或任意精细的有限细分，总报价也至少为
\[
 \frac{16e^{-\gamma}}{.49}
       \log\frac{11}{9}\log\frac{37}{33}.                \tag{23v}
\]
这里检验的是 (23b) 的正源收费方案；(23p) 的 \(B\) 回传只在 \(\Omega_0\) 核准，不能外推到 \(B_*\)。即使其它回传不另花预算，该正源报价仍有上述下限。所用的是各收费矩形对数面积之和至少为被覆盖区域的对数面积；与 \(B_*\) 不相交的收费块只会增加报价。这个下限约为 .42。无需依靠小数计算：\(\gamma<1\) 且 \(e<3\) 给
\(e^{-\gamma}>1/3\)，而 \(\log(1+u)>u/(1+u)\) 给
\[
 (23v)>
 \frac{16}{3\cdot .49}\,\frac2{11}\,\frac4{37}
 =\frac{12800}{59829}>.2139>.04268.                       \tag{23w}
\]
**这是这套已证上界的费用下限，不是实际带符号和的下界。** 若 \(B_*\) 中全部实际源尚未被独立删除或更强估计覆盖，仅把本轮粗度包络矩形定理铺满，必然超过当前总预算，应在这里停止单纯细分并转向源敏感的相关估计或额外删除。若此前某个消去定理已覆盖 \(B_*\) 的全部或一部分，必须先把它的原源、原权、模数范围和误差逐项映射，再对真正剩余区域重算费用；本页没有核准这种整盒删除，也没有由 (23w) 宣称所有后续组合路线都不可能。

## 6. 另一候选：Polymath 的密集可分模数直接不准入

本轮精读 Polymath, New equidistribution estimates of Zhang type，Definition 2.1 与 Theorem 5.1。

\(y\)-密集可分要求：每个 \(1\le T\le yq\) 都存在 \(d\mid q\) 满足
\(T/y\le d\le T\)。对 \(q=spr\)、\(s\le S\)、\(s<p<r\)，开区间
\[
 (s,p)
\]
不含任何 \(q\) 的约数：不含 \(p,r\) 的约数至多为 \(s\)，其余至少为 \(p\)。令 \(T\uparrow p\)，得到必要条件
\[
 y\ge p/s\ge x^{.19999-o(1)}.                             \tag{23}
\]
故 \(y=x^\delta\) 必须有 \(\delta\ge.19999-o(1)\)。小因子光滑并没有把整个模数变成很密集可分。

Theorem 5.1 的四种输入条件分别包含
\[
 54\varpi+15\delta+5\sigma<1,\quad
 56\varpi+16\delta+4\sigma<1,
\]
\[
 (160/3)\varpi+16\delta+(34/9)\sigma<1
 \quad\text{及 }64\varpi+18\delta+2\sigma<1,
\]
或
\[
 68\varpi+14\delta<1.
\]
每种至少要求 \(\delta<1/14\)，与 (23) 不相容。这是具体定理的参数否决，未否定所有有限域／\(q\)-van der Corput 方法。不能把其“分布超过 \(1/2\)”的标题直接当作本模数族输入。

同理，原 actual_source_extension.md 已列出 Lichtman 5.2 的全部未展开因子分组可行窗；仅把 .3014、.3999 向端点作很小调整是已有开窗的应用，本轮不把它另报成新机制。

## 7. 三轴余项：60 个等值块压为 16 个累计块

第五轮的真实余项是
\[
 M_5=M_3\,
 1_{S_{\mathcal V}\le2}\,1_{S_{\mathcal U}S_{\mathcal V}=0}\,
 1_{S_{\mathcal W}\le3}.
\]
令 \(a=K_{\mathcal U}(u),b=K_{\mathcal U}(v)\)，
\(c=K_{\mathcal V}(u),d=K_{\mathcal V}(v)\)，
\(e=K_{\mathcal W}(u),f=K_{\mathcal W}(v)\)。

旧帽精确等于以下四个不交、非负的轴乘积：
\[
\begin{aligned}
 1_{c+d\le2}1_{(a+b)(c+d)=0}
 ={}&1_{c=0}1_{d=0}\\
 &+1_{a=0,c=0}1_{b=0,\,1\le d\le2}\\
 &+1_{a=0,c=1}1_{b=0,\,d\le1}\\
 &+1_{a=0,c=2}1_{b=0,\,d=0}.
\end{aligned}                                               \tag{24}
\]
新帽无需逐个等值对列出十项：
\[
 1_{e+f\le3}=\sum_{i=0}^3 1_{e=i}1_{f\le3-i}.             \tag{25}
\]
两式相乘得到 **16 个不交可分块**，每块仍乘原 \(M_3\)、Möbius 对数权与母窗。累计计数帽的有限 Newton 展开仍有固定层数；已有有限带 SW 输入允许这些权，但本页没有重证那些输入。

在自由计数变量层面，(24) 的矩阵秩为 4，(25) 的矩阵秩为 4，乘积矩阵秩为 16。因此允许有符号可分项也不能仅靠这一计数表，把普适分离数继续压到 16 以下。这个秩结论只说明计数函数的分离复杂度，不是原算术支持的非空性或谱抵消定理。

此次归并没有删除任何新的整数，也不提高分布指数；它减少待估系数类型，避免把 60 块当作 60 个独立障碍。原支持中 \(u,v\) 为长素数的部分仍然存在。

## 8. 来源、证据和停止信号

原始来源已核对正文：

- Terence Tao, 254A Notes 1, Theorems 13、15、26：
  https://terrytao.wordpress.com/2014/11/23/254a-notes-1-elementary-multiplicative-number-theory/
  使用第一、第二、第三 Mertens 定理，分别控制筛分母对数均值、素数窗调和质量与 \(P_1(z)\) 的常数。
- Terence Tao, 254A Notes 2, Complex-analytic multiplicative number theory, Exercise 41：
  https://terrytao.wordpress.com/2014/12/09/254a-notes-2-complex-analytic-multiplicative-number-theory/
  使用经典零点自由域的 Möbius 求和误差；(4) 的一致 \(K\) 扩展由本页证明，不冒称原文已印有本页形式。
- Terence Tao, 254A Notes 4, Lemma 29、Theorem 30、Remark 31：
  https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/
  使用完整 Selberg 分母、系数 \(|\rho_d|\le1\)、余项 \(\tau_3(d)|r_d|\)。本页不等筛限的概率分母估计与局部乘积消去为实际代入。
- D. H. J. Polymath, New equidistribution estimates of Zhang type, Algebra & Number Theory 8 (2014), Definition 2.1、Theorem 5.1：
  https://msp.org/ant/2014/8-9/ant-v8-n9-p03-p.pdf
  仅作准入检验；(23) 与其四组条件明确冲突，未消费其分布结论。
- Jared Duker Lichtman, Proposition 5.2：
  https://arxiv.org/pdf/2309.08522
  本轮重查已知源窗边界；没有将边界内的小幅扩窗记作新消去。

conductor_round6_certificate.py 使用精确有理数验证：(5) 的卷积系数、(11) 的完整局部重求和、(17) 的局部乘积、有限 Selberg 二次型与系数界、两轴双中心式、(22) 的数值上界、(24)–(25) 的分块和秩，以及密集可分缺口的有限实例。代码不证明 PNT、Mertens 或 (4) 的渐近一致性；这些依赖正文证明与指定经典输入。

| 尝试 | 本轮判定 | 停止／继续条件 |
|---|---|---|
| 从原 \(j\) 和找额外振荡 | 已归并成 (8)，无须继续把同一主项当振荡源 | 原 \(s\) 符号须整体重求和，不能逐项取绝对值 |
| 完整小素数重求和 + 正上筛 | 准入；已给 (21) 的窄矩形支付 | 不把本地小费用外推为全区域总界 |
| 密集可分／Polymath 直接移植 | 否决具体代入 | 必须有避开大约数缺口的新分模机制 |
| 60 块累计归并 | 完成 16 块恒等式 | 归并未提供新算术抵消，仍需真实分布输入 |
| 继续追求此窄矩形任意对数节省 | 暂缓作为闭合预算的优先任务 | 只有全局预算确需更小费用时才重开 |

本轮最高价值的后续检查应转为**完整中等导子剩余区域的无重叠覆盖与费用积分**，先判断哪些正体积区域能按类似 (21) 支付，再把真正超预算的区域留给相关估计；不能继续把已经可低价支付的任意窄矩形当作全局核心障碍。

