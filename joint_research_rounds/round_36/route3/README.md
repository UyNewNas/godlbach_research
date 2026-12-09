# 联合 R36 · route3

前置提交：9802c0750a999fc4865bd2b3ed5a9f4c0fe0cbed。日期：2026-12-09，Asia/Shanghai。

| 支线 | 本轮结果 | 未完成 |
|---|---|---|
| P5/P7 | 真正目标素数 Y、Z 的二支撑仿射关系及局部根数；有限复杂度/系数统一性准入失败已精确定位 | 原 S_N、点对质量及单点组费用的逐 N 下界/上界 |
| 四元数 | 原粗筛模 3 使分量内间距提升至 6d；相应短窗候选为星，λ0=1 或 2；保留/删除双侧杠杆必要门及低杠杆连通预检 | 真实素数星度、双反射共同邻点及原联合正质量 |

- [P5/P7 正文](p7_round36.md)
- [四元数正文](quaternion_round36.md)
- [精确检查脚本](route3_round36_certificate.py)
- [精确检查结果](route3_round36_certificate.json)
- [一手来源、版本与勘误卡](route3_round36_sources.json)
- [Ratios 独立审查](review_ratios_round36.md)

复现：在仓库根运行 python joint_research_rounds/round_36/route3/route3_round36_certificate.py。

证书使用标准库、整数和有理数。显式有限整数线有 10 条候选边、6 条实际素数边，保留同一候选顶点集；λ0=1，全部杠杆为 1。此例验证结构和失败证书，不是原渐近内盖或强哥德巴赫的有限替代证明。

实际发现并核读了 Green–Tao–Ziegler 2012 逆定理的 2024 年勘误；没有使用旧错误 Proposition 8.3。未运行 Lean，未改远端或 R35。

**Goldbach = NOT_PROVED。**

