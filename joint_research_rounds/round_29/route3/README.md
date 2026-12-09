# Round 29 · P5/P7 与四元数入口

日期：2026-12-08，Asia/Shanghai。只新增本目录；R28、Lean、远程仓库和旧预算未改。

## 新结论

| 入口 | 已证明 | 原算术停止点 |
|---|---|---|
| P5/P7 | 两端互素下三步整点准入等价于两同余与单除数 M 整除 N；八个被迫不动素数类型给新的参数乘积高度，最窄为 P5 的 X^.00085 | 原细窗真素数端点未供应；12/16 剩余类型不等于可行 |
| 四元数 | 真实因子图非恒定一侧对偶、边上界惩罚、有限图松弛强对偶与半整数结构 | 原稀薄单端 Fréchet 输入使指定优化值为0；精确角色计一次只重构原 A |
| Ratios 交审 | 局部正倾斜、反向边质量和稀少层能量删项通过；输运方向通过 | 原有符号纤维能量仍未证为 o(lambda) |

## 文件与复现

两份主稿分别为 p7_round29.md、quaternion_round29.md。每份附独立可运行的标准 Python 证书与 PASS JSON。Ratios 独审及其最小证书以 review_ratios_round29 为前缀。sources JSON 记录实际读取范围、原文快照与冻结文件哈希；manifest 记录本目录交付哈希。

在本目录运行：

    python p7_round29_certificate.py
    python quaternion_round29_certificate.py
    python review_ratios_round29_certificate.py

四元数证书优先读取本轮包内 prior_round28/route3；本目录 source_snapshots 另保留同哈希的旧正文和证书，支持单目录复现。Ratios 独审证书读取同一轮 route2/ratios_round29.md 并核对固定 SHA256。

source_snapshots/DETERMINANT_CONNECTED_ERROR.md 是原实际行、浅粗分母和末段边际上筛界的只读快照。仅这些明确输入被本轮使用；没有借快照重新认可旧稿的其它数值充分线。

有限证书检验代数与来源一致性，不证明渐近素数供应。两条主线与交审均保持 Goldbach 未完成。
