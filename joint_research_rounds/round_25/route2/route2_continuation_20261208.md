> 补充审计说明：本文件接续远程分支的旧编号 Round31；随后找到本地更新的全路线 Round24。真正的本轮主线推进及优先结论请见同目录 ratios_round25.md。本文件的有限保形反例不推翻 R24 的渐近产品比较。

# Ratios 路线续研：真实算术选择的 Rayleigh 障碍与有符号误差预算

日期：2026-12-08。状态：**没有得到强哥德巴赫的无条件证明；本轮完成一个跨领域迁移的严格否证和可复现有限证书。**

## 1. 已读取版本与继续位置

实际读取仓库 `UyNewNas/godlbach_research` 的分支 `research/route-2-goldbach-ratios-20261128`。分支头为 `b46776eaa11ae4706b917e74bbc9a66dcb9570e5`，提交信息为 “round 31 finite Mangoldt expansion of reciprocal Ratios”。递归树只有 01–31 轮；读取了 INDEX、STATUS、round_30 与 round_31。STATUS 作为检索索引使用，不对其中所有历史“已证明”逐条背书。

- [Round 31 固定版本](https://github.com/UyNewNas/godlbach_research/blob/b46776eaa11ae4706b917e74bbc9a66dcb9570e5/route_2_goldbach_ratios/round_31.md)
- [Round 30 固定版本](https://github.com/UyNewNas/godlbach_research/blob/b46776eaa11ae4706b917e74bbc9a66dcb9570e5/route_2_goldbach_ratios/round_30.md)

最新断点并非 Euler 系数展开，而是同一个偶数 N 上实际 `p+dq=N` 的有符号相关。沿用

\[
L=\log N,\quad t=16\log L,\quad \delta=t/L,\quad
B_\delta(d)=(-1)^{\omega(d)}F_\delta(d)
\left(\frac d{\operatorname{rad}(d)}\right)^{-\delta}.
\]

第 31 轮已经完成

\[
B_\delta=\exp_*(-c_\delta),\qquad
c_\delta(n)=\frac{\Lambda(n)}{\log n}(1-n^{-\delta}),
\]

及短窗内的真实分层

\[
\Sigma_N(v)=\sum_{j=1}^{K}\frac{(-1)^j}{j!}\mathcal T_{j,N}(v)
+\mathcal E_{K,N}(v),\qquad \mathcal T_{j,N}\ge0.
\]

因此“正层存在”“可按阶乘控制尾部”“每层对应 Mangoldt 标记”都是旧结果。它们没有决定交错和的有效单边常数。第 30 轮已将 66/17 的中心剩余类扩展标为条件，不能恢复为无条件输入。

另读了 2026-12-05 的双端标记审计稿前半部，了解其已证明的联合收费与尚缺的数值总账；本轮没有重复熵不等式或把该稿未验收小数当作已知输入。

## 2. 实际尝试：统计物理的稳定多项式与负相关

尝试机制是将平方自由 d 的素因子集当作随机子集，将奇偶权解释为生成多项式在全负点的取值。若真实算术分布属于 strongly Rayleigh 类，稳定多项式理论提供强负相关、某些对数凹性及保形操作，有机会限制相邻标记层的大小。

原始文献是 Borcea–Brändén–Liggett，*Negative dependence and the geometry of polynomials*，arXiv:0707.2340v2，JAMS 22 (2009), 521–567。已核对 Theorem 4.1：实多仿射多项式的稳定性等价于全部实点上的 Rayleigh 差非负；文中也讨论行列式概率分布。这里需要验证的桥梁是：**加入真实 p、q 素数标签及 p+dq=N 后，Euler 素因子结构是否仍具有这个性质。**

对于二元多仿射多项式

\[
P(x,y)=a+bx+cy+dxy,
\]

直接计算得到

\[
(\partial_xP)(\partial_yP)-P\partial_{xy}P=bc-ad.
\tag{R1}
\]

下面的反例完全在真实整数、真实素数、同一 N 上构造，足以否定“这种算术筛选自动保持 Rayleigh”的普遍命题。

## 3. 精确反例：N=2246

定义

\[
A_d=\#\{(p,q):p,q\text{ prime},\ p+dq=2246,
\ 2246/3\le p\le 4492/3,\ q>\sqrt{2246}\}.
\]

只取 d=1,3,5,15。穷举是有限整数命题，附带程序同时输出所有实际三元组，所得数量为

| d | 1 | 3 | 5 | 15 |
|---|---:|---:|---:|---:|
| A_d | 21 | 17 | 4 | 6 |

于是素因子 3 与 5 的生成多项式是

\[
P(x,y)=21+17x+4y+6xy,
\]

其 Rayleigh 差为

\[
17\cdot4-21\cdot6=-58<0.
\tag{R2}
\]

反例不是随机模型。它保留 p+dq=N、两个真正素数标签以及 q>sqrt(N) 的唯一大素因子形状。对任意正 Euler 活动因子 u,v，将 x 换成 ux、y 换成 vy 只把差乘以 uv，负号不变。特别地，平方自由 d 上的 F_delta(d) 因子不会自动修复该失败。

**适用边界：**这里的 N 有限，d 的窗口不是原路线的渐近临界窗口，中央权也改为明确的区间示性函数。这个例子仅反驳对所有算术筛选成立的保结构原则，**不反驳原平滑权在充分大 N 上可能满足的近似定理，更不反驳 Goldbach。**

### 3.1 保留原类对数权后的严格加固

令中央权为上述示性函数，并置

\[
A_d(\delta)=\sum_{p+dq=N}\log p\,
\frac{\log q}{\log(dq)}
\frac{1-q^{-\delta}}{\delta}
\]

（求和域不变）。连续延拓到 delta=0 后为

\[
A_d(0)=\sum_{p+dq=N}
\frac{\log p(\log q)^2}{\log(dq)}.
\]

代码使用 log 的有理级数上下界，**没有把浮点近似当证书**。输出区间给出

\[
A_3(0)A_5(0)-A_1(0)A_{15}(0)
\in[-44200.084868,-44200.083018].
\tag{R3}
\]

由 1-e^{-u} 在 [u-u^2/2,u] 内以及 log N<8，对 0<delta<=1/25，

\[
\frac{21}{25}A_d(0)\le A_d(\delta)\le A_d(0).
\]

因此

\[
A_3(\delta)A_5(\delta)-A_1(\delta)A_{15}(\delta)
\le A_3(0)A_5(0)
-\left(\frac{21}{25}\right)^2A_1(0)A_{15}(0)<0.
\tag{R4}
\]

最后严格负上界也存入 JSON。这里 delta 独立选取，没有声称它在 N=2246 时等于 16 loglog N/log N。结论是：加入与原路线同型的对数和正移位权后，普遍保 Rayleigh 命题仍然失败。

### 3.2 修复该有限多项式所需的最小系数代价

若四个非负系数每个最多改 epsilon，则 Rayleigh 差最多为

\[
(17+\varepsilon)(4+\varepsilon)
-(21-\varepsilon)(6-\varepsilon)
=-58+48\varepsilon.
\]

所以 epsilon<29/24 时不可能进入 Rayleigh 锥；取四项分别朝上述有利方向移动 epsilon=29/24 恰能令差为零。由此得到该四系数向量到非负 Rayleigh 锥的精确 l_infinity 距离 29/24。

这只是该有限例子的修复成本，不能外推为渐近归一化误差下界。

## 4. 即使稳定性成立，奇偶符号还需要额外输入

稳定多项式也不自动给 parity 符号。例如 2+z 与 1+2z 都有正系数、负实零点，但在 z=-1 的取值分别为 +1 与 -1。因此“真实分布稳定”即使某日证明，还必须补一个根位置或实际奇偶质量的命题，才能提供目前缺的方向。

假设用另一组非负层系数 \(\widetilde a_j\) 近似真实 \(a_j=\mathcal T_{j,N}/j!\)，则有无需任何概率假设的误差预算

\[
\left|\sum_j(-1)^j(a_j-\widetilde a_j)\right|
\le\sum_j|a_j-\widetilde a_j|.
\tag{R5}
\]

对整个剩余块要控制 1/t 级余量，模型替换就必须支付小于该余量的实际系数 l1 误差。只在弱拓扑、有限个低阶矩、平均 N 或无符号总量上逼近，均没有给出 (R5) 右侧所需的逐 N 界。若改为只控制左侧，必须说明其独立供应者，不能把待证带符号误差换名为模型准确性。

## 5. Ratios/零点文献的量词门槛

另核对 Gou–Wang–Xu 的预印本 *Landau's problems through ratios of L-functions*，arXiv:2611.18825v1（2026-11-13），Theorem 1.1、Hypothesis 1.1 及 Appendix B。整数 Goldbach 的渐近式明确假设 Dirichlet GRH 与全导子的一致 RC_D；不是无条件结果。Appendix B 的 reciprocal-ratios 输入是额外假设，其 Chowla 结论对每个固定平移 h，隐常数允许依赖 h。它没有供应这里随 N 移动的反射 p+dq=N 及素数标签下的统一估计。函数域结论亦不能未经迁移证明直接用于整数。

本轮没有发现能无条件提供最后单边界的外部定理。上面的文献核对只用于排除错误迁移，不表示对该预印本全部证明作过独立审稿。

## 6. 停止信号与唯一下一步

| 具体分支 | 判定 | 停止信号 / 恢复条件 |
|---|---|---|
| Euler 乘积经真实加法条件自动保持强 Rayleigh | 否决其普遍版本 | 已有 (R2)–(R4) 的精确反例 |
| 用行列式点过程或强 Rayleigh 模型近似真实相关 | 候选待核 | 必须先给实际权的逐 N 近似误差，且总误差小于 1/t 余量 |
| 只凭强 Rayleigh 得奇偶符号 | 否决 | 2+z 与 1+2z 已说明符号不被决定 |
| 以 fixed-h Chowla / 平均 Ratios 代替当前反射输入 | 暂缓 | 明列移动参数、素数标签、共同 N 的统一误差 |
| 继续优化已得阶乘尾，代替真正 T1/T2 估计 | 停止 | 尾部已可任意 t 的负幂；核心在实际低层相关 |

最有价值的下一步仍是直接对实际第一层与第二层建立有方向的算术估计。可把准入试验写成：找一个固定小 v>0 和 eta>0，使

\[
\mathcal T_{1,N}(v)-\tfrac12\mathcal T_{2,N}(v)
\ge\frac{\eta}{t}
\quad\text{对所有充分大偶数 }N,
\tag{R6}
\]

并使第 31 轮 j>=3 的显式总上界严格小于 eta/t。则该短窗真实带符号量得到负余量。**(R6) 本轮未证明；也没有证明它比原任务容易。**它至少保留具体的三/四素因子结构，且可明确指出跨领域供应者要控制什么。即便成功，还须与整个 d 范围的原充分界接合，不能直接宣布 Goldbach。

## 7. 可复现材料与证据层级

运行：`python verify_rayleigh_obstruction.py`。

- `verify_rayleigh_obstruction.py`：整数筛、全部三元组、精确多项式差、最小修复距离、有理 log 区间及 delta 区间证书。
- `rayleigh_obstruction_certificate.json`：本轮实际运行输出。
- 证据等级：纸面数学证明 + 有限整数/有理算术证书；没有 Lean 编译或内核核验。
- 完全不依赖尚未认证的 H_FR^shift，也不以历史状态表中的待证常数作输入。

## 原始来源

1. Borcea–Brändén–Liggett, arXiv:0707.2340v2, Theorem 4.1：<https://arxiv.org/pdf/0707.2340>。检索引用 ref：turn335614512view1 / turn312324272view0。
2. Gou–Wang–Xu, arXiv:2611.18825v1, Hypothesis 1.1、Theorem 1.1、Appendix B：<https://arxiv.org/html/2611.18825v1>。ref：turn335614512view0 / turn312324272view3 / turn229786705view0。
3. 用户研究仓库固定版本的第 30–31 轮，链接见第 1 节。

