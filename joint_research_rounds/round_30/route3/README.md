# Round 30 · route3

本目录只含本轮新推导和必要有限复核。R29、Lean、远程及旧预算均未修改。

## 已完成

- p7_round30.md：小除数 lcm 导出的共同剩余类；N=2P 时首参数唯一；八类原标签路径的 1／2 个素因子候选上限与完备重构。
- quaternion_round30.md：原整数线匹配；原奇素数短窗的剩余类森林；保持全部因子边际的任意阶整数流为零；指定实际角色采样的矩重构停止。
- review_ratios_round30.md：独立通过本轮 Ratios 投影、奇偶泄漏、最小 witness 费用与非回溯共轭的解析审查。修订后的固定 X 量词已绑定。

每份主稿／审稿均有同前缀的 certificate.py 与 certificate.json。运行：

    python route3/p7_round30_certificate.py
    python route3/quaternion_round30_certificate.py
    python route3/review_ratios_round30_certificate.py

以上命令以 round30 为当前目录。全部标准 Python 精确整数／Fraction，无第三方求解器依赖。两个主证书优先绑定本包 prior_round29 的冻结原稿；独审绑定本包 route2 的当前主稿。

route3_round30_sources.json 给出旧源 hash、一手论文 URL、实际核读页节、准入限制和反向检索。第三方论文全文、OCR 与截图仅用于阅读，未纳入交付。

## 严格范围

P5/P7 的唯一参数定理只对 G_H>2T 的中心成立；N=2P 是明确子类。八类素因子过滤作用于固定原起点，仍未给出逐中心原素数供应。12/16 必要剩余类型计数不变。

四元数森林结论只作用于满足直径条件的原固定标签窗，不能推广为所有图、所有切换或所有矩方法不可能。二阶矩停止只针对指定角色指标采样。

所有有限端点诊断都明确不充当原大 N 细窗渐近供应。没有证明强哥德巴赫，原算术门保持 OPEN；没有新正质量常数或旧预算扣费。

route3_round30_manifest.json 记录本目录交付文件 SHA256（不自包含清单文件本身）。

