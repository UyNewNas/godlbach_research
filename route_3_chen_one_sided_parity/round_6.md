# Round 6 — 固定幂粗糙度与 Dickman 修正

> 归档类型：会话研究记录（根据本次会话逐轮整理，非逐字转录）。本轮的“已推导/已核验”指会话中给出的推导与核验声明，**尚未独立审稿或形式化验证**；不能视为强哥德巴赫猜想已证。

## 参数固定
为避免截断参数随 \(N\) 变化导致正、负质量分别发散，改取
\[
X=N^a,\quad a=1/4-\theta,\quad W=N^\eta,\quad
\delta=\theta,\quad \eta=\theta/[4\log(1/\theta)].
\]
先固定 \(\theta,\delta,\eta\)，再令 \(N\to\infty\)。会话比较旧截断下的 \(D_X^\pm\)：正、负调和质量分别可达 \(\asymp\log\log\log N\)，带符号和却很小。

## 固定幂缩减
小最小素因子部分出现 Dickman 主项
\[
\mathfrak d(a,\eta)
=\left(1+\frac{1-2a}{\eta}\right)\rho(a/\eta)
-\int_{a/\eta}^{\infty}\rho(v)\,dv.
\]
结合基本筛误差 \(O(H_Ne^{-\delta/\eta}/\delta)\) 及边缘体积，提出
\[
\mathcal Q_a=R_2+R_3+M_1^{>N^\eta}
+M_{2,\mathrm{core}}^{>N^\eta}+E_N,
\quad |E_N|\le\epsilon H_N
\]
（对任意给定 \(\epsilon\)，适当先选固定参数）。

## 意义与缺口
固定 \(\eta\) 后 \(\Omega(s)<1/\eta\)，符号核变成有限子集和超平面分区。余下 \(-1.63H_N\) 单侧界仍未证。
