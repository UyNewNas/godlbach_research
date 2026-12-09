# 54.1 谱线：完整原物理匹配的退化 Jacobi 扇区

日期 2026-12-09。基线 aab8cd47ad02ce02ec2fe3d21c36ee125ced6bca。60/40 为研究重点非实测算力。导子/P5/P7/四元数维持 R37.3–37.5 冻结。NOT_PROVED。

## 1. 同一真实物理对象

继承 R32 (32.1–4)、R41 (41.1.2) 完整固定可分离 canonical 块和 R42 恢复的原权（完整历史绑定仍 OPEN）。H=X^(13/20),T=X^(7/40),M=X^(1/2),B=TM,H_i~X^(13/40),p~H,tau=N/X。原 lambda_i(m;tau)=sum_{dnk=m} Lambda(d)mu(n)rho_i(d/T_i)eta_i(n/M_i)chi_i(k/H_i)f_i(m/(X tau)); 原 A_i(s)=sum_{m≡s(p)}lambda_i(m;tau)，P_i=sum_m lambda_i；A_i(0)=0 因各因子正且 <p。原 S_p(N)=sum_s A_1(s)A_2(N-s), S_p^nz=S_p-P_1P_2/p，物理外权 nu_H(p)/N。与原频率侧 b_alpha/(X) 归一化一致。此处分解完整未投影非零 Fourier 行的物理合成，包含零行列式及非零行列式，绝不能免费在任意原硬掩码、未知历史 SOURCE 或仅非零 determinant 子集上调用。

本轮不再优化特殊频率盒，尝试有限域 multiplicative Fourier/Jacobi 变换。对 p∤N，将原 S_p^nz 准确分成退化扇区 E_p(N) 与一般扇区 G_p(N)：至少一个主字符或字符乘积为主字符的并集（含扣除 P1P2/p），其余均非主。证明退化物理输出（并把 p|N 的完整原源列为已付例外）
\[
\boxed{\sum_{X\le N\le2X}\left|N^{-1}\sum_{p\sim H}\nu_H(p)\left[1_{p\nmid N}E_p(N)+1_{p\mid N}S_p^{nz}(N)\right]\right|^4
\ll_\epsilon X^{-1/5+\epsilon}.}\tag{54.1.1}
\]
不限制原 h_i、k_i、delta。此为完整源内的精确线性分解与一个退化扇区估计，并非与 R45–53 各原子子源不交的新质量；主字符交叉与 R41 中心化修正、p|N 与 R43 已付域有重合。不得重复扣款或声称全部非零行列式关闭。真正一般三非主扇区仍 OPEN。

## 2. 精确退化扇区恒等式

令 m_p=p-1，字符全体延拓到 0 时取 0（包括主字符）。a_chi=sum_{s!=0}A1(s)overline{chi(s)}, b_psi 同理。乘法 Fourier 逆给 A_i(s)=1/m_p sum_chi a_chi chi(s)。对 p∤N，令 s=N t，有
\[
 S_p(N)=m_p^{-2}\sum_{\chi,\psi}a_\chi b_\psi(\chi\psi)(N)J(\chi,\psi),\quad
 J(\chi,\psi)=\sum_t\chi(t)\psi(1-t).
\]
逐项由有限群正交。J(1,1)=p-2，J(1,psi)=-1 (psi!=1)，J(chi,1)=-1，J(chi,chi^-1)=-chi(-1) (chi!=1)，最后一式令 t/(1-t) 遍历 F_p^* \ {-1}。这些身份对复值原振幅无额外假设。注意主字符在零处的约定。设 S_p(0)=sum_s A1(s)A2(-s)，则 inverse-character 对的贡献为
\[
 -m_p^{-2}\sum_{\chi\ne1}a_\chi b_{\chi^{-1}}\chi(-1)
 =-S_p(0)/m_p+P_1P_2/m_p^2.
\]
由精确逆变换，两个单主字符扇区分别为 -P1 A2(N)/m_p+P1P2/m_p² 及对称项。双主字符与原零 Fourier 行扣除合并为 ((p-2)/m_p²-1/p)P1P2=-P1P2/(p m_p²)。因此
\[
\boxed{E_p(N)=
-\frac{P_1A_2(N)+P_2A_1(N)+S_p(0)}{p-1}
+\frac{3P_1P_2}{(p-1)^2}
-\frac{P_1P_2}{p(p-1)^2}.}\tag{54.1.2}
\]
没有把 inverse-character 扇区当成 determinant=0，也没有用主字符条件替代原频率行条件。

## 3. 实际物理费用

原固定窗及 lambda_i 三因子除数上界 |lambda_i(m;tau)|<<L d_3(m)1_{m<=CX}，由标准逐点 divisor bound d_3(m)<<_epsilon X^epsilon（吸收 L，随意调 epsilon），一致于 tau。每 residue 有 O(X/p) 个整数，故 |A_i(s)|<<_eps X^(1+eps)/p，|P_i|<<_eps X^(1+eps)，|S_p(0)|<<_eps X^(2+eps)/p。代入 (54.1.2) 得 |E_p(N)|<<_eps X^(2+eps)/p²。使用原 nu_H(p)<<1/H 且 sum_p nu_H<=1，统一退化物理点值 <<X^(1+eps)/H²=X^(-3/10+eps)。p|N 时由于 H/2>sqrt(2X)，至多一枚实际素数模数；|S_p^nz(N)|<<X^(2+eps)/p，原单模数权 nu_H(p)/N 给同一点值。计数第四矩 X * X^(-6/5+eps) 即 (54.1.1)。此处 p|N 是旧 R43 已付支路的独立校核，不作新付款。

R39/R42 原完整 Q 恢复的常值秩一修正 O(X^-1/5) 仍作为完整源的独立项支付。这里 Jacobi 扇区是物理侧变换，并非原逐原子子集，不能假设它单独具有原 F 包络或对它再次应用 Q 投影。正确合成是完整未投影源=退化+一般，再加原完整 Q 修正；P4 原三项修正也保持独立且不重复计算。历史 SOURCE 未绑定，不能把本式扩展为全部历史消费者。

## 4. 一般扇区的实际尝试与停止

令 G(chi)=sum_x chi(x)e(x/p)。当 chi,psi,chi psi 皆非主，J(chi,psi)=G(chi)G(psi)/G(chi psi)，由 Gauss 双和按 x+y 分组，零和项因 chi psi 非主消失；|G(chi)|=sqrt(p) 由加法正交。因此对 xi!=1，定义 alpha_chi=a_chi G(chi)1_(chi!=1), beta 同理，有
\[
 G_p(N)=m_p^{-2}\sum_{\xi\ne1}\frac{\xi(N)}{G(\xi)}
     \sum_\chi \alpha_\chi\beta_{\xi\chi^{-1}}.
\]
这是同一完整真实系数的字符卷积。一般扇区保留两份真实 Mobius 及 Lambda；不能把 Gauss 相位或字符系数看成独立随机。单用绝对 Jacobi bound sqrt(p) 与 Cauchy/Parseval 给
\[
 |G_p(N)|\le \sqrt p\,\|A_1\|_{\ell^2(G_p)}\|A_2\|_{\ell^2(G_p)}
 \ll_\epsilon X^{2+\epsilon}p^{-1/2},
\]
原物理归一化后仍是正幂 X^(27/40+eps)，远不够逐点或计数四阶；甚至直接完整正卷积点值界更好。原 additive/multiplicative 正交的改变本身不能供应真实 character convolution 相消。没有取得新双 Mobius 协方差、一般扇区第四矩或最终正性。不能把已付特殊原子子源直接从这一字符卷积中删掉而假设分离仍成立。

文献检索 Jacobi 身份见 https://openmaths.org/courses/NOE-ABS/NOE-ABS-05.html 的搜索摘录（仅作定位）；本稿有限身份自证，不调用新外部黑箱。保留 R45–53 停止与重启，不反复调特殊子域或退化字符截点。只接受实际一般带符号物理估计、原历史同源及剩余消费者的支付。有限 check.js 在辅助素域精确核对字符代数、Gauss/Jacobi 乘积、完整卷积及退化公式，非复值渐近估计的认证。无 Lean、独立第二审查或同行评审。NOT_PROVED。
