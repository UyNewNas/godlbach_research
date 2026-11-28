# Round 28 — 固定幂近小素因子 Dickman 中心及一小因子层

> 归档类型：会话研究记录（根据本次会话逐轮整理，非逐字转录）。本轮的“已推导/已核验”指会话中给出的推导与核验声明，**尚未独立审稿或形式化验证**；不能视为强哥德巴赫猜想已证。

## 近小素因子中间区
为处理 \(w<P^-(j)\le N^\eta\)，固定 \(0<\eta\ll1\) 并选择筛级 \(\delta>0\)，要求 \(\eta+\delta<.00398\)。粗糙 Möbius 调和和出现非零 Dickman 主项，不能延续前轮的直接任意对数消去。最小素因子配对后的闭式中心：
\[
D_\eta(s)=
\left(\frac{s-.32}{\eta}+1\right)\rho(.18/\eta)
-\int_{.18/\eta}^{\infty}\rho(v)\,dv.
\]
由阶乘尾界 \(\rho(v)\le1/\lfloor v\rfloor!\)，这一中心随 \(\eta\downarrow0\) 快速减小。基本筛误差为 \(O(H\delta^{-1}e^{-\delta/\eta})\)，亦可任意小。

## 总带符号删项
会话给出参数顺序
\[
\lim_{\eta\downarrow0}\limsup_{N\to\infty}
|\mathcal T_G(P^-(j)\le N^\eta)|/H=0,
\]
用于两条实际分支。这里不是固定 \(\eta\) 时一律为 \(o(H)\) 的断言。

## 新的正层成本
当 \(j=pv\)、\(p\le U/E=N^{.04}\) 为唯一 \(E\)-小素因子时，精确系数非负：
\[
\vartheta_{U,E}(pv)
=\sum_{\substack{q\mid v\\U/p<q\le U}}\log(v/q).
\]
按 Buchstab 完成剩余素因子，粗略有理估计得到其实际贡献
\[
\mathcal P_1\le(80\kappa_uW_0/7+o(1))H,\quad
\kappa_u=\log(9000/8999)\log(17000/16999).
\]

## 本轮边界
将 \(D_U(d)\) 的完整符号合并后再取正部，是必要的；若对 \(\mu(h)\) 逐项丢负号，上界密度至少按 \(\log(.04/\eta)\) 增长。剩余有限正部常数与全局数值预算仍未闭合。
