# 强哥德巴赫第34轮研究包

日期：2026-12-09，Asia/Shanghai。**全局状态 NOT_PROVED。**

先读 Goldbach_Round34_20261209.md；它说明全部五条路线的本轮增量、精确范围、停止信号、剩余输入及预算边界。详细推导分别位于：

- conductor_round34.md：原端点频率桥、全部短频带费用、迹/秩与正近频率计数停止。
- route1/spectral_round34.md：极大平方坏尾硬输出159/100、同一原全坏集合19/40及中段停止。
- route2/ratios_round34.md：有限时原标签容量、初始化费用、真实提议和熵产生边界。
- route3/p7_round34.md：共激活整除、条件中心下的四类型原点并图。
- route3/quaternion_round34.md：原素性删边电阻矩阵、相对谱门、Frobenius稀疏停止与Schur接口。

ledger_round34.json 逐项继承 R33 的232个节点，并增列本轮证明、候选和停止。历史 OPEN 节点不因较窄子结论而改写；节点数量不表示完成百分比。prior_round33 中的494个文件与原R33逐字节一致，清单为 frozen_round33_inventory.json。

source_cards_round34.md、openai_refresh_round34.json 与各路线 sources.json 记录实际原始来源、版本、阅读范围和准入限制。第三方完整论文和页面渲染不在交付包中。

## 重放范围

用 Python 运行 reproduce_round34.py，会在临时副本中运行本轮全部准确有限脚本，检查结果字节一致、主稿SHA与独审绑定、旧节点和历史文件未变。可用 --output 指定包外的验证回执路径。脚本不修改这个包。

verify_manifest.py 逐文件核对最终 manifest_round34.json。最终重放记录保存在 verification_round34.json，ZIP外的交付验证回执记录压缩包CRC与每个成员SHA。

这些脚本检查有限数学身份、角色指数、归一化、同N端点和电网络；它们不是强哥德巴赫证明检查器，也不执行Lean。一般局部定理由正文推导和明确的原接口承担。

## 最终边界

R25的0.00000401 Q_N只计一次；旧替代价格不重收，0.000191335 Q_N仍未证。本轮没有新增完整来源的数值收费。原全来源、有符号算术、逐偶数正性、有效阈值和兼容有限覆盖仍未闭合。
