# Round 28 · route3 交付索引

日期：2026-12-08，Asia/Shanghai。全部写入限于本目录。R27、Lean、原账本与远程仓库不改。

## 本轮数学结果

| 路线 | 已证明或确切检验 | 尚未完成 |
|---|---|---|
| P5/P7 | 两端互素条件下，三步返回必须为非交换夹心；由端点唯一决定参数并给整性充要；中间 gcd 与原 N 的精确关系；原指数下的参数高度、gcd 下界及首步稀疏界 | 剩余类型在完整原细窗中的素数返回；固定每个 N 的原正联合供应 |
| 原窗局部停止 | 36 个非交换首／中类型中，P7 排除24、P5排除20；充分范围 \(X>2^{10000}\)；只用原必要包络 | 尚未排除的12／16种不等于已证明可行，不生成放宽窗的成功例 |
| 四元数原正权 | 原盒权的精确二阶图谱；真实因子关联质量；公平号立方体给点态负节点；公共因子子源一级局部化负对角元 | 新的同中心一侧算术信息或独立可付的混合矩 |
| 矩 LP | CRT 二阶矩下目标精确等于原交集，明确其只是重构 | 原支持和权的正质量不能由重构自动供应 |
| Ratios 交审 | 核准真实热浴比较、同N纤维二次式、全部有界外权量词、宏观正权与固定箱测试原则 | 原完整符号的低影响或低费用耦合 |

## 文件

- p7_round28.md、p7_round28_certificate.py、p7_round28_certificate.json。
- quaternion_round28.md、quaternion_round28_certificate.py、quaternion_round28_certificate.json。
- review_ratios_round28.md、review_ratios_round28_certificate.py、review_ratios_round28_certificate.json。
- route3_round28_sources.json：四项一手来源、版本、实读接口与修正查询。
- route3_round28_manifest.json：文件哈希、证书绑定与 R27 冻结核对。

三个脚本仅使用 Python 标准库；有限证书均为 PASS。P7 证书对三步端点公式、36种角色排列和分数指数作精确检查；四元数证书直接枚举一条真素数整数线，不任意赋造权，浅粗与幂窗比较用整数／有理界。Ratios 交审证书只检验概率和代数引理，不把诊断分布叫作原渐近数论源。

两主稿由 root 全文独立阅读，局部推导未发现阻断；正式总审记录由根级封装保存。本轮没有 Lean 核验，也没有强哥德巴赫完成声明。
