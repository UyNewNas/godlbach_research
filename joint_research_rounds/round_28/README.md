# Goldbach Round 28

**全局状态：NOT_PROVED。** 本包包含一项新的明确局部硬窗证明和其他路线的推进／停止定理，不包含强哥德巴赫的完整无条件证明。

## 阅读顺序

1. Goldbach_Round28_20261208.md：本轮完整总报告。
2. route1/spectral_round28.md：实际四硬窗指数 \(763/480\)，目标 \(8/5\)，余量 \(1/96\)；完整 SOURCE 仍开放。
3. route2/ratios_round28.md：真实热浴能量、纤维和、任意外权量词及宏观正权。
4. conductor_round28.md：相干反模型、flat correlation 条件门与原相位变换。
5. route3/p7_round28.md、route3/quaternion_round28.md：三步返回分类／原必要包络排除，以及真实正角色权的矩方法边界。
6. review_root_round28.md 及三个交叉审稿：实际复核范围。
7. ledger_round28.json、source_cards_round28.md：54个累计节点与一手来源准入。

prior_round27 保存完整208个原文件的字节不变副本，内含更早轮次；历史文件保留其原来状态，当前变更以本轮 ledger 与报告为准。特别是 S27-HARD 在明确接口内由本轮关闭，不能把历史 OPEN 状态误当成本轮未推进，也不能把局部关闭扩大成全局 SOURCE 完成。

## 复现

需要 Python 3，以及 NumPy、SymPy。进入本目录运行：

    python verify_manifest.py
    python reproduce_round28.py

如需写入新的重运行记录，请写到本包外：

    python reproduce_round28.py --output /absolute/path/outside_bundle/recheck.json

第二个脚本在临时副本中并行运行七个有限证书，检查受审主稿/审稿哈希、存储证书一致性和 prior_round27 不变。它不覆盖交付时的验证记录，也不改变冻结文件。

有限检查覆盖整数整除、精确概率代数、三步参数、真实有限素数角色点、矩阵身份及费用指数。作者谱证书中200项算子范数与最后Schur数值比较明确使用浮点，绝不称为内核认证；其独立交审的计数、投影和缩放检查使用精确有理数。渐近结论由主稿证明及其列明依赖承担。

## 保持的账本边界

R25 原源价格0.00000401 Q_N只计一次；R28新增导子原源收费为零。0.000191335 Q_N仍为未证明的继承局部充分目标。原固定Ratios符号能量、实际高阶导子矩、完整来源及逐中心素数供应都未付。没有运行Lean，没有宣称最终每个偶数正性。

