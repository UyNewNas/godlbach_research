# Round 33 完整研究包

2026-12-08，Asia/Shanghai。**强哥德巴赫：NOT_PROVED。**

先读 Goldbach_Round33_20261208.md。五条主线分别在 conductor_round33.md、route1/spectral_round33.md、route2/ratios_round33.md、route3/p7_round33.md、route3/quaternion_round33.md。

本轮新增谱交叉扇区、CRT 低导子剥离、原反链结构与相邻层装载、P5/P7 完全组和四元数素性删除割流公式。全部是声明范围内的局部结果；坏尾输出、完整导子短带、原素数供应、原有符号能量与全来源仍有未付输入。

## 审查

review_root_round33.md：根线独审 P5/P7 和四元数。
route1/review_conductor_round33.md：独立导子审查。
route2/review_spectral_round33.md：独立谱审查。
route3/review_ratios_round33.md：独立 Ratios 审查。
review_summary_round33.md：总报告交叉审查。

ledger_round33.json 绑定每份最终正文和审稿的 SHA256，保留历史 191 节点及本轮新增节点。节点数不代表证明完成率，旧 OPEN 不因局部新结果自动关闭。

## 复现

仅需 Python 3.9 或更高版本的标准库，在解压后的本目录运行：

    python verify_manifest.py
    python reproduce_round33.py

如需保存本次运行回执，请将路径置于本目录之外：

    python reproduce_round33.py --output ../round33_replay_receipt.json

统一程序在临时副本运行本轮七份精确有限脚本，核对生成结果与存档字节一致，审稿绑定正确，冻结历史450个文件未变。它不运行旧轮脚本、不改本包、不联网、不调用 Lean。历史 helper 只读，其摘要由对应脚本核验。

有限脚本检查的是有限恒等式、原参数实例、图支持和费用算术。一般数学结果由主稿推导和明示冻结输入承担。PASS 不是强哥德巴赫证明认证。

## 历史与来源

prior_round32/ 是 R32 450 文件的逐字节副本；frozen_round32_inventory.json 给出其大小和摘要。历史节点 proof 路径相对于该历史节点的所属轮次目录解释，不能一律相对于本轮根目录解释。

外部来源原文不重新打包；来源卡记录作者网址、版本、定理定位、实际阅读范围、反向检索及未准入原因。外部作者的 Lean 声明与本项目实际运行保持分开。

本轮没有远程、仪表盘、A/B/C、G19 或 Lean 改动。原预算保留，新增完整导子数值价格为0。

