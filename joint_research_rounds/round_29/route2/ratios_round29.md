# Round 29 · Ratios：真实边权、粗糙层删项与最优观测耦合

日期：2026-12-08，Asia/Shanghai。R28 及以前文件冻结。本稿不改 Lean 或远程项目。

**结论。** 原真实纤维符号能量仍未证明为 \(o(\lambda_N)\)，强哥德巴赫仍未证明。本轮直接处理 R28 的同 N 纤维，而没有把未知符号换成独立模型。得到以下新增局部结果：

1. 用正式勘误后的 Henriot 正上界在两个明确素因子区间作局部正倾斜，得到真实活跃因子数的一致可积性，以及真实粗糙因子数的对数级集中。
2. 一致可积性补足 R28 只有单向比较的缺口：真实热浴边权与产品边权的总变差质量是 \(o(\lambda_N)\)。因此对所有有界测试，两种能量的差为 \(o(\lambda_N)\)。这里新增的是**边测度的反向控制**，不是再证明旧的状态 TV。
3. 对冻结的原 \(w,\kappa,\chi\)，粗糙余因子只有素数/半素数、甚至最多 \(a\log u\) 个素因子（固定 \(0<a<1\)）的部分，在原真实纤维能量中可以支付 \(o(\lambda_N)\)。剥去 \(\kappa\) 选中的一枚大素因子后，同样仍有约 \(\log u\) 个中粗因子；没有把至多3枚大标签误当成整个粗糙余因子只有3个因子。
4. 最优一维观测耦合有精确均值/形状分解。纯奇偶观测时，其总费用的小量条件与原能量等价；一般原幅度下则更强。弱重心耦合也仍需真实条件分布的凸序输入。一般输运定理没有自动供应这些算术比较。

## 1. 原源和本轮不变的目标

沿用 R28：
\[
L=\log N,\quad t=16\log L,\quad\delta=t/L,
\quad v=4\log t,\quad y=e^{v/\delta},\quad
u=\frac{L}{\log y}=\frac{t}{v},\quad z=\lfloor N^{1/8}\rfloor.
\tag{29.R1}
\]
充分大 N 时 \(y<z\)、\(u\to\infty\)。令
\[
P_N(m)=\frac{\log(N-m)f_\delta(m)}{h_N\delta N\mathfrak S(N)}
1_{\{N-m\in[8N/27,19N/27]\cap\mathbb P,\ \mu^2(m)=1,\ (m,N)=1\}},
\]
其中 \(h_N\to11/27\)，\(f_\delta(m)=\prod_{q\mid m}(1-q^{-\delta})\)。

原 \(0\le w_N\le1\)、\(1<D\le N^{2/3}\) 和全部联合切口固定：
\[
\kappa_N(m)=\sum_{\substack{q\mid m,\ q\in\mathbb P\\1<m/q\le D}}
\frac{\log q}{\log m}\chi_N(N-m,m/q,q),\qquad0\le\kappa_N\le1.
\]
本轮重读 R23 §1–§3、R24 §2、R27 §7 和 R28 §1–§7；没有找到额外的 w 或 \(\chi\) 正则性，因而不增加这一假设。

记完整小因子向量为 X，真实分布为 \(\pi\)，已付产品比较为
\(d_{\rm TV}(\pi,Q)=e_N=o(1)\)。活跃坐标是
\[
\mathcal P_C=\{\ell:e^{1/\delta}<\ell\le e^{C_N/\delta},\ \ell\nmid N\},
\quad C_N\to\infty,\quad C_N\le v,
\]
\[
a_\ell=\frac{\ell-1}{\ell(\ell-2)}(1-\ell^{-\delta}),
\quad q_\ell=\frac{a_\ell}{1+a_\ell},\quad
\lambda=\sum_{\mathcal P_C}q_\ell\to\infty.
\]
原有界观测和回归继续是
\[
U_N(m)=w_N(N-m)\kappa_N(m)\mu(B_y(m)),\qquad
F_N(x)=E_{P_N}[U_N\mid X=x].
\tag{29.R2}
\]
零概率状态协调置零。

本轮的目标准确为 R28 (28.R9)：
\[
\mathcal D_\pi(F_N)=
\sum_{\ell,r} C_r
\frac{\beta_\ell(A_1Z_0-A_0Z_1)^2}
{Z_0Z_1(Z_0+\beta_\ell Z_1)},\qquad
\beta_\ell=1-\ell^{-\delta},
\tag{29.R3}
\]
其中 \(m=r\ell^\epsilon b\)、\(p=N-r\ell^\epsilon b\) 必须为中央真素数，Z 为原正纤维和，A 保留原 \(U_N\)。任何一个 Z 为0时，该项为0。没有改成对所有 w 的统一主目标。

## 2. 实际正源上的两个局部矩

对一个素数集合 \(J\subset(2,z]\)，记
\(\Omega_J(m)=\#\{\ell\in J:\ell\mid m\}\)。以下使用不同素因子数；在原平方自由源上与按重数计数相同。对一般整数的扩张也只记录素因子是否出现。

### 引理 29.R1：区间局部倾斜的正上界

固定实数 \(s>0\)。若 \(J=J_N\subset(2,z]\)，则
\[
E_{P_N}s^{\Omega_J(m)}
\ll_s
\prod_{\substack{\ell\in J\\\ell\nmid N}}
\frac{1+s(1-\ell^{-\delta})/\ell}
{1+(1-\ell^{-\delta})/\ell}.
\tag{29.R4}
\]
隐常数与 N、集合 J 无关，但可依赖固定的 s。它是实际增长反射中心 N 下的正上界，不是小因子独立性的推论，也不对复数 s 作延拓。

**证明与源准入。** 使用 Henriot 正式勘误的 **New Theorem 5**；原稿的下界版本不参与本证明。[S1–S2] 对两线性多项式 \(n,N-n\)，中央区间由固定个数、长度与 N 可比的区间覆盖。选定固定的函数类参数以及判别式统一参数，例如后者取 \(1/2\)，则系数范数 \(O(N)\) 不妨碍适用域。

令
\[
r_z(a)=1_{P^-(a)>z},\qquad
g_{J,s}(b)=f_\delta(b)1_{(b,N)=1}s^{\Omega_J(b)}.
\]
中央素数被 \(r_z\) 上界；去掉平方自由限制只增加正和。每个素数幂上的新增因子最多 \(\max(1,s)\)，且与幂次无关。因此函数类 \(\mathcal M_2(A,B,\varepsilon)\) 的 A、B 可对所有 J、N 固定；具体使用
\(\max(1,s)^{\omega(b)}\le B_{s,\varepsilon}b^\varepsilon\)。对 \(0<s<1\) 也没有下界要求。

在正式勘误的跨坐标整除条件下，对 \(\ell\nmid N\)，两个线性因子不可能同时被 \(\ell\) 整除。单坐标精确赋值的全部素数幂贡献之和是其素数幂常值除以 \(\ell\)。因为 \(J\subset(2,z]\)，被改变的局部 Euler 因子恰为
\[
1+\frac{s(1-\ell^{-\delta})}{\ell},
\]
未倾斜时是 \(1+(1-\ell^{-\delta})/\ell\)。当 \(\ell\mid N\) 时，原 \((m,N)=1\) 与跨坐标条件使所有非平凡局部元组消失；该处局部和因子仍是1，不能随意保留一个伪独立因子。

R23 §2 已校准其余筛乘积、\(N/\varphi(N)\) 和原 \(\delta\mathfrak S(N)\) 归一化，给未倾斜上界 \(O(1)\)。新函数类的常数只多依赖 s，局部比值则正是 (29.R4)。使用 \(\log p\le L\)，再除以 \(h_N\)（有正下界），证明完成。此处比较的是两个**上界中的 Euler 乘积**，没有把上界比值误写成真实矩的等号。证毕。

### 2.1 活跃计数：真实一阶矩不会藏在小概率大值中

记 \(K_C(m)=\Omega_{\mathcal P_C}(m)\)。活跃素数的下端趋于无穷，故
\[
q_\ell=\frac{1-\ell^{-\delta}}\ell+O(\ell^{-2}),
\qquad
\log\frac{1+s(1-\ell^{-\delta})/\ell}
{1+(1-\ell^{-\delta})/\ell}
=(s-1)\frac{1-\ell^{-\delta}}\ell+O_s(\ell^{-2}).
\]
由 (29.R4)，对每个固定 \(s>0\)，
\[
\boxed{E_{P_N}s^{K_C}\ll_s e^{(s-1)\lambda}.}
\tag{29.R5}
\]
特别地
\[
\boxed{E_{P_N}K_C=(1+o(1))\lambda.}
\tag{29.R6}
\]

**(29.R6) 的证明。** 对固定 \(\epsilon>0\)，取 \(s=1+\epsilon>1\)。积分 Chernoff 上界给
\[
E[(K_C-(1+\epsilon)\lambda)_+]
\ll_\epsilon
e^{-[(1+\epsilon)\log(1+\epsilon)-\epsilon]\lambda}.
\]
所以一阶矩的 \(\limsup\) 至多 \(1+\epsilon\) 倍 \(\lambda\)。另一方面，对固定 \(M>1\)，函数
\(\min(K_C/\lambda,M)\) 有界。真实状态 TV 和产品 Bernoulli 方差界
\(\operatorname{Var}_QK_C\le\lambda\)
给其真实期望趋于1。因此 \(\liminf E K_C/\lambda\ge1\)。再令 \(\epsilon\downarrow0\)。隐常数不必对 \(\epsilon\) 一致；每次先固定它再取 N 极限。证毕。

### 2.2 粗糙计数：固定 P/S2 层实际上稀少

令
\[
R_N(m)=\Omega_{(y,z]}(m),\qquad J_N(m)=\Omega_{(z,\infty)}(m).
\]
在原支集 \(m\le19N/27\) 上，对充分大 N 有 \(J_N\le8\)，因此
\[
\Omega(B_y(m))=R_N(m)+J_N(m)=R_N(m)+O(1).
\tag{29.R7}
\]
这里 O(1) 是确定性界；例如9枚大于 \(z\) 的素因子之积最终已超过 N。

对 \(y<\ell\le z\)，\(1-\ell^{-\delta}=1+O(\ell^{-\delta})\)。Mertens 求和和一次分部积分给
\[
\sum_{y<\ell\le z}\frac{1-\ell^{-\delta}}\ell
=\log\frac{\log z}{\log y}+o(1)
=\log u-\log8+o(1).
\]
误差 \(\sum_{\ell>y}\ell^{-1-\delta}\ll e^{-v}/v\)；去掉 \(\ell\mid N\) 的费用至多 \(L/(y\log y)=o(1)\)。结合 (29.R4)、(29.R7)，对每个固定 \(s>0\)，
\[
\boxed{E_{P_N}s^{R_N}\ll_s u^{s-1},\qquad
E_{P_N}s^{\Omega(B_y)}\ll_s u^{s-1}.}
\tag{29.R8}
\]
\(s<1\) 时使用 \(s^{J_N}\le1\)；\(s>1\) 时只增加 \(s^8\)。

设
\[
I(a)=1-a+a\log a>0\quad(a>0,\ a\ne1).
\]
对固定 \(0<a<1<b\)，分别取 \(s=a\) 和 \(s=b\) 得
\[
\boxed{P_N\{\Omega(B_y)\le a\log u\}\ll_a u^{-I(a)},}
\tag{29.R9}
\]
\[
\boxed{P_N\{\Omega(B_y)\ge b\log u\}\ll_b u^{-I(b)}.}
\tag{29.R10}
\]
对每个固定整数 \(K\ge0\) 和固定 \(0<\varepsilon<1\)，直接在 (29.R8) 取 \(s=\varepsilon\) 还给出更方便的固定层界
\[
\boxed{P_N\{\Omega(B_y)\le K\}\ll_{K,\varepsilon}u^{-1+\varepsilon}.}
\tag{29.R10a}
\]
隐常数可以随 K、\(\varepsilon\) 变化；本稿不把这个陈述用作任意增长 K 的统一界。
同样的结论也对 R 成立，故
\[
\Omega(B_y)/\log u\longrightarrow1,
\qquad R_N/\log u\longrightarrow1
\quad\text{于真实正测度概率下。}
\tag{29.R11}
\]
本节是冻结正上界的局部应用，不是新的素数分布定理。特别是只关心 \(B_y=1\)、素数或半素数的固定层时，确有趋零正质量；这与“用固定阶截断覆盖整个粗糙源”方向相反。

## 3. 新的边测度比较及原能量中的合法删项

把活跃无向边 \((i,x_{-i})\) 的两种质量写为
\[
c_\pi=\frac{\pi_i^0\pi_i^1}{\pi_i^0+\pi_i^1},
\qquad c_Q=q_i(1-q_i)Q_{-i}.
\]
记
\[
\Lambda_\pi=\sum c_\pi,\quad\Lambda_Q=\sum c_Q,
\quad\Delta_N^{\rm edge}=\sum|c_\pi-c_Q|.
\]
这些是总质量约为 \(\lambda\) 的边测度，不是概率测度。

### 定理 29.R2：边测度的总变差质量为 \(o(\lambda)\)

\[
\boxed{\Lambda_\pi\sim\Lambda_Q\sim\lambda,
\qquad\Delta_N^{\rm edge}=o(\lambda).}
\tag{29.R12}
\]
因而对 \(|G|\le B\)，
\[
\boxed{|\mathcal D_\pi(G)-\mathcal I_Q(G)|
\le4B^2\Delta_N^{\rm edge}=o(\lambda).}
\tag{29.R13}
\]
对该有界类，误差一致。

**证明。** R28 已付的坏边估计给：若
\(E=\{\pi<(1-\tau)Q\}\)、\(d=Q(E)\le e_N/\tau\)，则
\[
\sum(c_Q-c_\pi)_+
\le\tau\Lambda_Q+2\lambda d+\sqrt{\lambda d}.
\tag{29.R14}
\]
在两端均非坏点的边上用 \(c_\pi\ge(1-\tau)c_Q\)；在其余边上只计算原产品跳率质量。选 R28 的 \(\tau_N\to0,d_N\to0\)，右侧为 \(o(\lambda)\)。这是引用已经支付的单向步骤。

新的反向输入是 (29.R6)：逐边 \(c_\pi\le\pi_i^1\)，故
\[
\Lambda_\pi\le E_{P_N}K_C=(1+o(1))\lambda.
\]
又 \(\Lambda_Q=\sum q_i(1-q_i)\sim\lambda\)，且 (29.R14) 给
\(\Lambda_\pi\ge\Lambda_Q-o(\lambda)\)。因此两质量都渐近于 \(\lambda\)。最后准确恒等式
\[
\sum|c_\pi-c_Q|
=\Lambda_\pi-\Lambda_Q+2\sum(c_Q-c_\pi)_+
\]
证明 (29.R12)。乘 \(|G_1-G_0|^2\le4B^2\) 即得 (29.R13)。

仅有状态 TV 并不保证 (29.R6)：稀有状态可能携带很大的因子数。这里由真实源局部矩明确支付了一致可积性，未直接假设反向 TV 能量比较。证毕。

### 推论 29.R3：真正稀少的算术层在原能量中也可删除

设 \(E_N\) 是实际 m 上任意事件，\(P_N(E_N)\to0\)，并令
\[
H_N(x)=E_{P_N}[U_N1_{E_N}\mid X=x].
\]
则
\[
\boxed{\mathcal D_\pi(H_N)=o(\lambda).}
\tag{29.R15}
\]
**证明。** \(|H_N|\le P_N(E_N\mid X)\le1\)，所以
\(E_Q|H_N|\le P_N(E_N)+e_N=o(1)\)。R28 的已付能量连续性给
\(\mathcal I_Q(H_N)=o(\lambda)\)，再用本轮 (29.R13)。更明确地，令 \(d_N=P_N(E_N)+e_N\)，同一证明给
\[
\mathcal D_\pi(H_N)\le4\lambda d_N+2\sqrt{\lambda d_N}
+4\Delta_N^{\rm edge}.
\tag{29.R15a}
\]
因此粗糙层的显式质量节省与上游状态/边误差都在预算中保留，没有把后两者也声称具有 \(u^{-I(a)}\) 的速率。证毕。

取原 \(U_N\) 不变，令
\(F_N^{\rm rem}=E[U_N1_{E_N^c}\mid X]\)。由能量半范数的三角不等式，以及所有有界回归的
\(\mathcal D_\pi\le4\Lambda_\pi=O(\lambda)\)，进一步有
\[
\boxed{\mathcal D_\pi(F_N)
=\mathcal D_\pi(F_N^{\rm rem})+o(\lambda).}
\tag{29.R16}
\]
特别地，可取 \(E_N=\{\Omega(B_y)\le a\log u\}\)，使用 (29.R9)。这是对 (29.R3) 的真实删项，不是仅对原线性均值的删项。它不声称剩余能量已经小于 \(\lambda\)。

## 4. 原 \(\kappa\) 的大标签不会消除剩余的中粗奇偶

每个原选择 q 满足
\[
q\ge m/D\ge(8/27)N^{1/3}>z.
\tag{29.R17}
\]
原平方自由源上同时满足条件的 q 至多3个：四个这样的不同素数之积最终超过 N。此已有粗结构仍不足以把 \(B_y\) 限到 P/S2；本轮 (29.R11) 恰给出相反的正质量结论。

对任意选中的 q，写 \(b=qc\)。准确有
\[
R_N(c)=R_N(b)=R_N(m),\qquad \mu(b)=-\mu(c).
\]
所以删除任意一枚所选大标签，并不改变约 \(\log u\) 枚中粗因子的计数。对固定 \(0<a<1\)，原 \(\kappa\) 加权的坏质量满足
\[
E_{P_N}\!\left[\sum_{q\ {m selected}}
\frac{\log q}{\log m}\chi_N(p,m/q,q)
1_{\{\Omega(B_y/q)\le a\log u\}}\right]
\ll_a u^{-I(a)}.
\tag{29.R18}
\]
因为该事件蕴含 \(R_N\le a\log u\)，而正权和至多1。这里原 \(\chi\) 保留，没有把其值替换为1；只在正上界中使用其总权界。

更具体地，每条真实纤维的原 A 可准确展开为
\[
\begin{aligned}
A_\epsilon(r)=-\sum_{c,q}&\log p\,f_\delta(c)(1-q^{-\delta})
w_N(p)\frac{\log q}{\log(r\ell^\epsilon qc)}
\chi_N(p,r\ell^\epsilon c,q)\mu(c),\\
&p=N-r\ell^\epsilon qc\in I_N\cap\mathbb P,
\quad q\in\mathbb P,\quad 1<r\ell^\epsilon c\le D,
\end{aligned}
\tag{29.R19}
\]
其中 c 为 y-粗糙平方自由整数，q 不整除 c；原互素、平方自由及全部联合切口照旧。q 选择可以重复表示同一个 b，这正是 \(\kappa\) 中原来有意求和的重数，不可再除去。

这是一个同 N、两条真素数线性条件的明确算术和。BV 的已付单素数剩余类输入没有直接控制这里 \(\mu(c)\) 的带符号比较，尤其没有控制两个相邻 r、\(r\ell\) 的乘积差 \(A_1Z_0-A_0Z_1\)。若提议对该式使用双线性或相关估计，必须保留其原 \(\chi_N\) 和当前 c 的长粗糙支集。

## 5. 最优一维观测耦合的确切收益和限度

固定一条两个端点都非空的真实边。令 \(P_0,P_1\) 为原两条算术纤维的条件律，\(\eta_\epsilon=(U_N)_\#P_\epsilon\) 为 \([-1,1]\) 上的观测律，均值为 \(F_\epsilon=A_\epsilon/Z_\epsilon\)。N 固定时这些都是有限支撑分布。

### 5.1 观测最优耦合可提升回真实素数支持

任一 \(\eta_0,\eta_1\) 间耦合 \(\gamma\)，按
\[
\Gamma(dm_0,dm_1)
=\sum_{a,b}\gamma(a,b)
P_0(dm_0\mid U_N=a)P_1(dm_1\mid U_N=b)
\]
可提升为真实纤维耦合。因此
\[
\inf_{\Gamma\in\Pi(P_0,P_1)}E_\Gamma|U_N(m_1)-U_N(m_0)|^2
=W_2^2(\eta_0,\eta_1).
\tag{29.R20}
\]
这个等号没有要求两个粗糙整数相等，也没有离开反射素数支集。

在一维，用共同均匀参数的分位数耦合给
\[
W_2^2(\eta_0,\eta_1)=\int_0^1|Q_0(s)-Q_1(s)|^2ds.
\]
此处可直接证明：对 \(a\le b,c\le d\)，交叉匹配比顺序匹配的平方费用多
\(2(b-a)(d-c)\ge0\)。逐次解交叉得到有限分布的单调匹配，或细分质量后取极限。我们不依赖未读到的历史补遗来承担这一有限证明。

令 \(\eta_\epsilon^c\) 为减去自身均值后的分布。交叉项积分为0，准确得到
\[
\boxed{W_2^2(\eta_0,\eta_1)
=(F_1-F_0)^2+W_2^2(\eta_0^c,\eta_1^c).}
\tag{29.R21}
\]
因此最优耦合仍至少支付原目标，而且可能多付一个条件形状差。例
\(\eta_0=\delta_0,\eta_1=(\delta_{-1}+\delta_1)/2\)
有均值差为0而 \(W_2^2=1\)。这是一般概率比较的严格性反例，不是本原源的反例。

### 5.2 纯奇偶时并没有更弱的新门

若暂只诊断纯观测 \(U=\mu(B_y)\in\{-1,1\}\)，记其两端均值差为 d。最优耦合把尽可能多的相同符号配在一起，故
\[
W_2^2=2|d|.
\]
把它乘真实边权求和，记 \(\mathcal T=\sum c_\pi W_2^2\)，则
\[
\mathcal D_\pi(F)\le\mathcal T
\le2\sqrt{\Lambda_\pi\mathcal D_\pi(F)}.
\tag{29.R22}
\]
由 \(\Lambda_\pi\sim\lambda\)，
\(\mathcal T=o(\lambda)\) 当且仅当原 \(\mathcal D_\pi(F)=o(\lambda)\)。它仍然是原平均符号差门，不能把“最优耦合存在”当作新相消。原 \(w\kappa\) 并非常数时，应使用 (29.R21)，不能擅自套纯奇偶公式。

### 5.3 弱重心输运和条件投影：仍要实际条件分布输入

核读 Gozlan–Roberto–Samson–Tetali 的重心费用定义、Theorem 2.11 与 Strassen 的 Theorem 3.1 后，[S3] 本题可考虑
\[
\overline T_2(\eta_1\mid\eta_0)
=\inf E|U_0-E[U_1\mid U_0]|^2.
\]
Jensen 给
\((F_1-F_0)^2\le\overline T_2\le W_2^2\)。要在第一不等式取等号，条件漂移必须恒等于均值差；等价于存在中心化观测间的鞅耦合，即
\[
\eta_0^c\preceq_{\rm cx}\eta_1^c.
\tag{29.R23}
\]
有限有界分布上的该条件可通过全部折线凸测试 \((x-a)_+\) 检验。正质量 Z 和粗糙因子计数集中，没有提供这个包含原 \(w\kappa\mu\) 的条件凸序。相反方向的重心费用也不能随意互换。

同样，若选择粗信息 T 并写 \(U=E[U\mid T]+V\)，条件投影只能给 \(E|E[V\mid X]|^2\le EV^2\)。只有**另证** \(EV^2=o(1)\) 且正的 T-回归已有低能量，才能结合 (29.R13) 和 R28 连续性支付这个残差。计数 \(R/\log u\to1\) 不意味着奇偶 \((-1)^R\) 是低误差的常函数，原未知 w/\(\chi\) 也没有被证明具有这种正则性。

## 6. 为什么正集中不能偷偷延拓成奇偶相消

这项反模型仅检查工具的逻辑边界。令 \(Z\sim\mathrm{Poisson}(m)\)，然后条件化到 Z 为偶数。则对每个 \(s>0\)，
\[
E[s^Z\mid Z\text{ 偶}]
=\frac{e^{m(s-1)}+e^{-m(s+1)}}{1+e^{-2m}}
\le2e^{m(s-1)}.
\tag{29.R24}
\]
它满足与 (29.R8) 相同形式的全部固定正参数矩上界，且 \(Z/m\to1\)，但是 \((-1)^Z\equiv1\)。所以对所有固定正 s 的正矩和 Chernoff 集中都不足以控制负参数 \(s=-1\)。

本模型不满足本题全部算术约束，因而不证明原符号大或原目标不可能。它只反驳“正矩覆盖任意固定正 s，所以可免费取 s=-1”的嫁接步骤。Henriot 正上界的函数类本来要求非负，不能通过形式解析延拓移除这个限制。

## 7. 已支付范围、停止信号和可重开的原目标

- **已支付 S29-EDGE。** 真正局部矩加上 R28 的单向步骤，给两种边测度的 \(o(\lambda)\) 总变差及有界能量双向比较。没有把它标成原符号能量的小量。
- **已支付 S29-RARE。** 原粗糙低因子层（包括 P/S2、包括 \(\Omega(B_y)\le a\log u\)）在原 \(\mathcal D_\pi\) 中可删除。冻结的原 w、\(\kappa\)、\(\chi\) 不变。
- **停止 S29-W2。** 最优观测耦合等于原均值差费用加形状费用；纯奇偶的总小量门与原能量等价。只有给出保留真素数支集及原幅度的定量耦合，才重开此路。
- **停止 S29-BARY。** 弱重心输运需实际条件凸序或条件漂移上界。一般鞅存在定理、凸对偶或投影收缩不提供其算术前提。
- **停止 S29-SIGNED。** 本轮缩小后的唯一目标仍是 (29.R3)，但允许先删除 \(\Omega(B_y)\le a\log u\)。其余项可用 (29.R19) 展开；必须实证相邻纤维的带符号交叉差，不能仅使用已证明的正 Z、正矩或宏观分箱。

## 8. 一手来源、实际读取和修正检查

本稿新增有限算术结论仅调用已经用于冻结上游的正式修正正上界；输运恒等式在本稿给有限支撑自足证明。

- **[S1] Kevin Henriot**, *Nair–Tenenbaum bounds uniform with respect to the discriminant*, 2012 正式论文；本轮实际读 [arXiv:1102.1643v1](https://arxiv.org/pdf/1102.1643) §1 的函数类 \(\mathcal M_k\) 定义，配合正式勘误使用，不直接使用未修正的 Theorem 6。
- **[S2] Kevin Henriot**, *Nair–Tenenbaum uniform with respect to the discriminant—ERRATUM*, 2014, pp.375–377。[正式全文](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nairtenenbaum_uniform_with_respect_to_the_discriminanterratum.pdf)。实际读全部3页，重点是跨坐标条件 (0.1)–(0.2)、函数类修正和 New Theorem 5；本文固定一次其参数，没有调用错误旧下界。
- **[S3] N. Gozlan, C. Roberto, P.-M. Samson, P. Tetali**, *Kantorovich duality for general transport costs and applications*, JFA 273 (2017), 3327–3405。[作者站正式版](https://perso.pages.math.cnrs.fr/users/cyril.roberto/Articles/Gozlan-Roberto-Samson-Tetali-JFA-17.pdf)。实际读 §2.2、§2.4.2 的 (2.9)–(2.10)、Theorem 2.11、§3 Theorem 3.1。这里有限有界的观测律满足其拓扑/矩条件；缺少的是实际条件凸序，而不是一般输运定理的可用性。

另反向检索 Vallender 的一维 Wasserstein 原文时，实际发现后续 [Addendum, DOI 10.1137/1126051](https://epubs.siam.org/doi/10.1137/1126051)；SIAM 记录为 1982、MathNet 俄文原刊记录为1981，不矛盾。原文和补遗的全文访问未成功，本稿没有猜测补遗内容，也没有声称已完整核读；(29.R20)–(29.R22) 采用上面的直接有限证明。[原文记录](https://www.mathnet.ru/php/archive.phtml?jrnid=tvp&option_lang=eng&paperid=4387&wshow=paper)、[补遗记录](https://www.mathnet.ru/php/archive.phtml?jrnid=tvp&option_lang=eng&paperid=2546&wshow=paper)。

实际执行完整题名加 correction/erratum 查询；Henriot 已落实正式勘误，Vallender 已记录补遗；未检得其它特定修正不被解释成全文正确性的认证。来源 refs、URL 和冻结输入哈希见伴随 sources JSON。

有限证书检查：局部精确赋值因子、无向边质量恒等式、能量比较、实际反射素数有限纤维及其观测最优匹配、均值/形状分解、原 \(\kappa\) 逐标签展开。它们用于排除代数实现错误，不承担 Henriot 定理、渐近正矩或原符号相消的证明。

证书中的素数反射、平方自由及互素支集是真实整数支集；为做精确有理核验，输运数例的正权取 \(\delta=1\)，以 p 替代 \(\log p\)，并使用明示的有理诊断幅度。这些数例不冒充已冻结的原 w/\(\chi\)。另一个独立的逐 q 检查把所有 \(\log p,w,\log q/\log m,\chi\) 保留为形式标签，并把 \(f_\delta\) 保留成 \(\prod(1-X_\ell)\) 的形式多项式，因而核验的是通用的准确剥因子恒等式。
