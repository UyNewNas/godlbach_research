# Round 27 · route3 交付索引

日期：2026-12-08，Asia/Shanghai。所有写入均限于本目录；R26、此前轮次、Lean 与远程仓库保持不动。

## 数学增量

| 入口 | 新证明或构造 | 原问题中仍未证明的量 |
|---|---|---|
| P5/P7 有理整点流 | 分母整除 \(N\) 的精确判据；互素点一次整数步打开恰好 \(1/N\) 网格；一步两步停止；三步中央全素数泛化例子；固定大 \(b_1\) 矩形的条件同余停止 | 原 P5/P7 指数窗、角色及删除层内的有理返回及其联合正计数 |
| 四元数条件积分 | 已知终端因子的 CRT 条件均值；无需未知 \(C_d\) 系数即可删除全部相关 ANOVA 项；精确剩余尺度与聚合 | 原粗糙终端可独立提供的因子质量；同一 \(N\) 原 P/S2 联合供应 |
| 四元数正权求积 | 已知素数全集上至多 \(1+k+\binom{k}{2}\) 节点精确积分全部 P/S2 探针；两符号节点类至少 \(k+1\) 节点 | 取得原支持、素数覆盖和原权；三因子及更高层的角色误差 |
| Ratios 独立审查 | 核准真实回归 Dirichlet 对偶、延拓 \(o(\lambda)\) 门槛、冻结分母及阶梯对角化；生成元 Poisson 方程独立证书 | 原真实回归影响预算 \(\mathcal I_N(F_N)=o(\lambda_N)\) |

## 文件

- p7_round27.md；p7_round27_certificate.py；p7_round27_certificate.json。
- quaternion_round27.md；quaternion_round27_certificate.py；quaternion_round27_certificate.json。
- review_ratios_round27.md；review_ratios_round27_certificate.py；review_ratios_round27_certificate.json。
- route3_round27_manifest.json：当前所有本目录交付文件的 SHA256 及证书绑定状态。

三个脚本只依赖 Python 标准库，可分别运行。证书使用精确整数与有理数；素数例子采用有限试除。它们核查有限身份与构造，解析无限族结论由稿内证明承担。没有 Lean 内核验收，也没有强哥德巴赫完成声明。

本轮两项主稿经 root 全文独立阅读，所列局部结论未发现阻断；正式总审查由根级封装记录。Ratios 交审文件只认证其新增桥与条件边界，不把上游全部数论输入重新标成已认证。
