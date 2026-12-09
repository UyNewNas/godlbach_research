# Round 33 · route3

日期：2026-12-08，Asia/Shanghai。**状态：局部新定理与有限证书通过；原加权供应、NEXT32-ABS 和强哥德巴赫仍为 NOT_PROVED。** R32、原预算、A/B/C/G19、Lean、远程与仪表盘均未修改。

## 本轮新增

### P5/P7：从逐点候选到原权完全组

在已由冻结判据保证首参数 t 唯一的固定中心／类型内，八个保留外标签类型的原起点可按固定标签与精确 \(c,d,g,u,v\) 分组。B=b 时 \(C=(b-gv)/c=tx\)，A=a 时 \(C=(gu-a)/d=tz\)。同组不同原点给不同真素除数，互素与奇偶条件自动重构非零偶参数 s，因此全部互相可达。

六类的组至多二点，两类至多三点。保留每个原非负权及零权合法目标，真实返回质量为加权点对量减三点组质量；单点组质量恰为本阶段拒绝量。只用同类型组内交换的混合不能移动组间质量；不同类型并图仍需另付真实跨组边流。

这没有给单点组拒绝上界或点对正下界，没有把未触发唯一性的中心纳入结论，也未改变原 12/16 剩余类型数。

### 四元数：跨核边游走与精确删除费用

在一个真正原 P/S2 盒 \(dk+epq=N\) 内，交替重抽样 p 星与 q 星会改变物理端点和冻结核。以原权定义的边链 K，其非零谱由真实因子图 \((I+\mathcal A)/2\) 精确给出。

对真实图 E 与只删去首端素性条件的 \(E^0\)，未归一化割流满足
\[
\mathcal C_E(F)=\mathcal C_{E^0}(F)
-\frac12\sum_v\frac{a_v^2r_v}{D_vD_v^0},
\qquad 0\le\mathcal C_{E^0}(F)-\mathcal C_E(F)\le W(E^0\setminus E).
\]
因此终端图扩张只有在实际首端素性删除费用被支付后才可下传。正质量、正割扩张均没有自动获得；归一化链在空盒中不定义，已有非空盒的谱不供应原绝对质量。

## 有限证书及范围

| 文件 | 检查内容 | 状态 |
|---|---|---|
| `p7_round33_certificate.py` | 两个固定分支、12 条有向三点闭合、正负参数、反向精确 gcd、原形式权重数 | PASS |
| `quaternion_round33_certificate.py` | 3 个真实整数因子图、有理特征多项式、28 个割流／删除等式、6 个物理星步 | PASS |
| `review_ratios_round33_certificate.py` | 独立以 3q/3rs 生成原完整 X 纤维，复核 4131 点与原非均匀权下协方差／TV 下界 | PASS |

P7 有限点不认证原渐近细窗或全局唯一性判据。四元数有限点不认证原渐近细窗、浅因子上限、粗度和全部原掩码；只验证明确列出的整数线、素数、平方自由、互素与新谱／费用身份。Ratios 有限诊断使用其原参数，但不外推大 N 下界，也不假设原 χ 或 w 在指定标签上为正。

运行方式（只写当前 route3 的证书 JSON）：

```bash
python p7_round33_certificate.py
python quaternion_round33_certificate.py
python review_ratios_round33_certificate.py
```

前两证书优先读本轮 `../prior_round32/route3/` 冻结依赖。第三证书读本轮 `../route2/` 最终 Ratios 稿及其参数包络证书。标准 Python 库即可；没有第三方全文作为重放依赖。

## 来源准入

| 来源 | 实际核读 | 准入范围 |
|---|---|---|
| Jerrum–Son–Tetali–Vigoda 2004 | 投影／限制链定义与 Theorem 1 | 说明需要真实投影流；不供应原素数图间隙 |
| Madras–Randall 2002 | 覆盖链、Theorem 1.1、旧应用错误说明 | 重叠质量必须是真实联合边；不使用有错误的旧三着色应用 |
| Wang–Zhu–Song 2612.04863v1 | Theorem 1.1、§2 计数定义 | 仅接口核对；允许 r=1、总窗 p<N，未准入原指定窗供应 |
| Pemantle–Peres；Adamczak–Polaczyk | 独审 Ratios 时核 SCP 定义和所引命题 | 方向与假设核准；未给原源添加 SCP 假设 |

检索为 system1，含 correction/erratum/error 反向查询。来源 JSON 只保存自己写的短卡、URL、读过的范围和限制；未收入第三方整篇文本。

## 最终版本绑定

- `p7_round33.md`：`bd4eed48d29ff33cc93a1b04e709547ba1321f5844488a1b9000efc677685f9d`
- `quaternion_round33.md`：`3fe215cde33c9c41db1ac468b6c9b7e066279a10ae4672188dcb8bd8e83c1279`
- `review_ratios_round33.md`：`2635375e7dd20ea2f1ccbdc2f46835bc95d381818faf6d5858c332d4807850ce`
- 所审 Ratios 主稿：`7c460fe10d6e037ec300f913bcdeece06423f135c44d41c59d9b8203f149f9c2`

独审结论只覆盖稿内局部结果及其精确范围。完整文件哈希见 `route3_round33_manifest.json`；该清单不将自身纳入递归哈希。
