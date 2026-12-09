# Goldbach Round 32 · 研究、审查与重放包

日期：2026-12-08，Asia/Shanghai。

**NOT_PROVED：本包不包含强哥德巴赫无条件证明。** 本轮五条路线的局部证明、跨领域接法、具体停止信号与未付输入完整保留。38个新节点与153个未改旧节点合计191个；节点数不表示证明完成比例。

## 阅读顺序

1. Goldbach_Round32_20261208.md：独立可读的中文总报告。
2. ledger_round32.json：来源、条件、停止与重开入口的机器可读账本。
3. 六份数学正文：conductor_round32.md、sqtail_energy_round32.md，以及 route1 的谱稿、route2 的 Ratios 稿、route3 的 P5/P7 与四元数稿。
4. review_root_round32.md、review_summary_round32.md 和各路线内的三份交叉审稿。
5. source_cards_round32.md、openai_refresh_round32.json 和各路线来源卡。

本轮新增正结果只在各稿声明的量词下成立：谱好—好扇区不等于全部源；Ratios 裸候选不含反射端素性；P5/P7 单候选检验不等于存在；PSD与随机保真不等于有符号抵消。

## 上游谱费用仍须保留

即便采用本轮的匹配内部包络，W≈B₁B₂且Σ_rF_r≈W。逐模数 Jensen 给Σ_rF_r²≳W²/p；在p≈X^(13/20)的原素数模数区间求和，仍有

\[
\sum_{p,r}F_{pr}^{\,2}\gg X^{27/10}/\log X.
\]

这是在一致非退化窗口下的正质量下界。本轮好行低模结果并没有免除这一上游费用、原V_ν或历史SOURCE同一性。该说明也载于谱线README和来源卡；不能仅比较删点前后的W就宣称上游预算降低。

## 精确复现

只需 Python 3.10 或更新版本的标准库，无需网络、NumPy、Lean 或包外研究文件。在本目录分别执行：

    python reproduce_round32.py
    python verify_manifest.py

重放程序把本包复制到临时目录，在隔离副本中运行8份有限证书，逐字节比较生成的JSON与已保存证书，核对12份正文/审稿哈希绑定、403个冻结历史文件及153个继承节点。程序不改写本包的证书或旧文件。

如要留一份带当前时间的执行记录，请把输出放到包外：

    python reproduce_round32.py --output /tmp/goldbach_round32_replay.json

本轮实际执行记录在 verification_round32.json。该时间字段只记录执行时刻，不要求未来重放时间相同。manifest_round32.json 枚举除自身外的所有包内文件；新增、遗漏或修改字节均应导致完整清单检查失败。

## 八份证书检查范围

| 脚本 | 实际检查 |
|---|---|
| conductor_round32_certificate.py | 精确圆分多项式中的原矩阵质量、均匀/重要性/无放回方差、复实化配对和有理误差门 |
| route1/spectral_round32_certificate.py | 本原格点、真素数约分、平方重数、真实有限同余支持、matching中心化、坏高行反模型 |
| route2/ratios_round32_certificate.py | 真实有限反射素数支持、因子扩展、子core越D、标签归一化、局部根数及熵不等式 |
| route2/review_spectral_round32_certificate.py | 谱新核心的独立有限几何、平方尾、低模和指数复核 |
| route3/p7_round32_certificate.py | 原八类型角色指数、正负参数单候选提取、整除与重构 |
| route3/quaternion_round32_certificate.py | 真实非零物理剪切、局部根数、窗口交、固定因子碰撞与匹配阈值 |
| route3/review_ratios_round32_certificate.py | 不同非均匀诊断权下的独立因子扩展、形式对数标签及熵包络 |
| review_root_round32_certificate.py | 整数乘法卷积的中心化4-2-4 Hölder、平方重数与7/10对27/40的精确指数 |

有限证书不证明无穷Poisson尾、PNT/Mertens渐近、SQTAIL、真实坏core删项、全部符号能量或逐偶数Goldbach。一般局部结论由正文解析证明及明确声明的输入承担。没有运行 Lean 内核。

## 冻结历史与开放全局条件

prior_round31 是上一轮403个文件的逐字节副本。旧账本153节点不改；新的局部结论不会把更广旧节点静默改成“已证明”。

仍开放：导子十阶中心矩及原相位平均；匹配坏行输出和交叉费用；历史谱来源、全部δ与素数幂硬源；Ratios反射素数存活率和原带符号回归；P5/P7原权返回供应；原细窗指定二素数配对；全部预算及每个偶数最终正性。

原R25价格0.00000401Q_N只扣一次；0.000191335Q_N仍是未证局部目标；本轮新增完整导子数值价格为0。未进行远程发布、外部通信或Lean工程修改。

