# Round 35 — 秩一投影核、平滑 gcd 短除数覆盖与阈值改善

> **路线**：主攻 1「真实方向谱界」。  
> **证明状态**：有限维代数引理与平滑整数引理可直接证明；改善数论截断的推论明确以 Round 34 的标记行界 (H) 为前提。该行界及真实 Poisson 权仍待独立验收。**没有证明强哥德巴赫猜想。**

## 1. 保持相同的谱算子和原子

对固定素数 p 的活跃行 r，设

\[
\omega_\alpha=\|b_\alpha\|_{C^1[1,2]},\quad
F_{pr}=\sum_{\alpha:r_\alpha=r}\omega_\alpha>0,\quad
C_{pr}(t)=\sum_{\alpha:r_\alpha=r}b_\alpha(t).
\]

此前行算子是

\[
A_p=\operatorname{diag}(F_{pr})-\frac1{p-1}vv^*,\quad
v_r=\sqrt{F_{pr}}.
\]

因此它相对正对角阵仅有秩一负更新；低于最小对角元的谱模至多一个。当前固定的高谱投影只有两种形式：

\[
Q_p=I\quad\text{或}\quad Q_p=I-u_pu_p^*,\ \|u_p\|_2=1.
\]

该投影不依赖 t。对标签 \(N_\alpha\mid D_{1,\alpha}D_{2,\alpha}\)，定义

\[
\Phi_{p,\alpha}(t)=Q_p e_{r_\alpha}
\frac{b_\alpha(t)}{\sqrt{F_{p,r_\alpha}}},
\quad
F_{pr,d}=\sum_{\substack{\alpha:r_\alpha=r\\d\mid N_\alpha}}\omega_\alpha.
\]

## 2. 引理：任意固定除数的绝对谱配对

**引理 35.1（直接可证）** 对任意正整数 d，

\[
\boxed{\sum_{\substack{\alpha,\beta\in\mathcal A_p\\d\mid N_\alpha,\ d\mid N_\beta}}
\left|\langle\Phi_{p,\alpha},\Phi_{p,\beta}\rangle_{H^1_t}\right|
\le4\sum_r\frac{F_{pr,d}^2}{F_{pr}}.}
\tag{35.1}
\]

证明：由 Q 自伴、幂等，且 \(|b_\alpha|,|b_\alpha'|\le\omega_\alpha\)，

\[
|\langle\Phi_\alpha,\Phi_\beta\rangle_{H^1_t}|
\le2\frac{\omega_\alpha\omega_\beta}{\sqrt{F_{pr_\alpha}F_{pr_\beta}}}
|Q_{r_\alpha r_\beta}|.
\]

因为 \(|Q_{rs}|\le\mathbf1_{r=s}+|u_r||u_s|\)，对两个行指标求和至多

\[
2\left\{\sum_r\frac{F_{pr,d}^2}{F_{pr}}+
\left(\sum_r |u_r|\frac{F_{pr,d}}{\sqrt{F_{pr}}}\right)^2\right\}.
\]

由 Cauchy–Schwarz，第二项不超过第一项，得证。若 Q=I，则只需第一项。

注意这**没有**把原来的 Möbius 符号删除：先对完整真实向量取绝对谱配对，再利用秩一结构建立上界。

## 3. 引理：大平滑 gcd 必有一个受控大小的公共除数

**引理 35.2（直接可证）** 若 \(G\ge H\ge1\) 且 \(P^+(G)<R_0\)，则存在 \(d\mid G\) 满足

\[
\boxed{H\le d<HR_0.}
\tag{35.2}
\]

将 G 的素因子按重数列出，逐个相乘；首次达到 H 的乘积为 d，最后乘入的素因子小于 R0，因此 d<HR0。素数平方不影响证明。

对所有满足

\[
G_{\alpha\beta}:=\gcd(N_\alpha,N_\beta)\ge H,\qquad
P^+(G_{\alpha\beta})<R_0
\]

的配对，先逐对取绝对值，再使用 (35.2) 的正除数覆盖与 (35.1)，得到

\[
\boxed{
|\mathcal E_{\mathrm{smooth},\ge H}|
\le4\sum_{p\asymp Q}|w_p|^2
\sum_r\sum_{H\le d<HR_0}\frac{F_{pr,d}^2}{F_{pr}}.
}
\tag{35.3}
\]

这一步必须按上述顺序。对任意有符号 Gram 二次型，不能直接用逐项掩码不等式代替绝对值估计。

## 4. 接入尚未独立验收的 Round 34 数论输入

下面的改进**以** Round 34 提出的真实复合因子标记行界为前提：

\[
\boxed{
F_{pr,d}\ll \tau(d)\sigma_{-1}(d)
\left(\frac{P\sqrt K\,L^4}{\sqrt d}
+\frac{PK^2L^3}{d}+K^4L^8\right),\qquad d\mid N_\alpha\mid D_1D_2.
}
\tag{H}
\]

令 \(T_X=\max_\alpha\tau(N_\alpha)\)，

\[
B_H=\frac{P\sqrt K\,L^4}{\sqrt H}
+\frac{PK^2L^3}{H}+K^4L^8.
\]

只要 \(F_{pr,d}\ne0\)，就有 d|某个 Nalpha，因此 \(\tau(d)\le T_X\)，并且
\(\sigma_{-1}(d)\le\sum_{j\le d}1/j\ll L\)。所以

\[
\sup_{H\le d<HR_0}F_{pr,d}\ll T_X LB_H.
\]

另一方面，

\[
\sum_{H\le d<HR_0}F_{pr,d}
=\sum_{\alpha:r_\alpha=r}\omega_\alpha
\#\{d\mid N_\alpha:H\le d<HR_0\}
\le T_XF_{pr}.
\]

代入 (35.3)，并用 \(|w_p|\ll1\)、
\(\sum_{p\asymp Q}(p-1)\ll Q^2/L\)，得到

\[
\boxed{|\mathcal E_{\mathrm{smooth},\ge H}|
\ll Q^2T_X^2 B_H.}
\tag{35.4}
\]

相对上一轮通用 Möbius 反演，这里只损失最大约数函数的平方 \(T_X^2\)，不再付 \(T_X^3\)；代价是结论仅适用于平滑大 gcd 的具体事件。

## 5. 新的渐近截止

因为 \(N_\alpha\mid D_1D_2\ll X^{27/20}\)，Wigert 的最大阶给出

\[
\log T_X\le\left(\frac{27}{20}\log 2+o(1)\right)\frac L\ell,
\quad L=\log X,\ \ell=\log(2L).
\]

数值上 \((27/10)\log2\approx1.8715<1.9\)，故对充分大 X，

\[
T_X^2\le\exp(1.9L/\ell).
\]

取

\[
\boxed{H_{\mathrm{new}}=K^3\exp(4L/\ell),\quad
K=X^{1/20},\quad P=K^7,\quad PQ=X.}
\tag{35.5}
\]

将 (35.4) 除以预算 \(XQ/(KL)\)，得

\[
\frac{|\mathcal E_{\mathrm{smooth},\ge H_{\mathrm{new}}}|}{XQ/(KL)}
\ll
e^{1.9L/\ell}\left(
L^5e^{-2L/\ell}+L^4e^{-4L/\ell}+K^{-2}L^9
\right)=o(1).
\tag{35.6}
\]

所以 **在 (H) 成立前提下**，与前轮共有大素数 \(R_0=K^2L^3\) 的截断合并，剩余的本原基底相关可以进一步限制到

\[
\boxed{
P^+\!\bigl(\gcd(V_1V_2,V_1'V_2')\bigr)<K^2L^3,\qquad
\gcd(V_1V_2,V_1'V_2')<K^3e^{4L/\ell}.
}
\tag{35.7}
\]

这里的 \(V_i\) 指本原物理列分母，与谱矩 \(\mathcal V\) 不同。

## 6. 独立核对外部好频率大筛输入

已核对 Henryk Iwaniec, *The large sieve with prime moduli*, Rev. Mat. Iberoam. 38 (2022), DOI [10.4171/RMI/1381](https://doi.org/10.4171/RMI/1381) 的第 2343 页 (2.9)：
它是排除近似例外后的 **good-fraction** 部分，对该部分不要求系数满足无小素因子条件。例外由 \(|\ell|\le\log Q\)、\(c\le(\log Q)N/Q\) 参数化。不能将这一式误写成对所有素数分母频率、任意系数都成立的 \(Q^2/\log Q\) 大筛。

## 7. 仍未闭合

- (35.1)–(35.3) 是可以独立核验的有限维与整数论引理；(35.4)–(35.7) 依赖 (H) 的真实 Poisson 权计数，**不是新证明的无条件 Goldbach 估计**。
- 必须逐项补齐 \(W_\alpha(t)\) 的定义、支持、导数及 (H) 的一致性证明。
- 小 gcd 的真实双 Möbius 本原基底相关仍缺 \(O(XQ/(KL))\) 的正部上界。
- 这仍只是固定临界盒，不等于全局严格负部第四矩闭合。

