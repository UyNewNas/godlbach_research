# 强哥德巴赫研究 R24：阅读与复现

日期：2026-12-08，Asia/Shanghai。

本包保存本轮研究推导、来源边界、交叉审查与有限证书。**没有包含一个完成的无条件强哥德巴赫证明。** 所有旧轮记录保持冻结；本轮没有改动 Lean 工程或原仓库。

## 阅读顺序

1. `Goldbach_Round24_20261208.md`：自含主报告，给出新增结论、核心证明理由、各路线停止信号和缺口。
2. 五个分支全文：`conductor_round24.md`、`ratios_round24.md`、`spectral_round24.md`、`quaternion_round24.md`、`p7_round24.md`。
3. 四份 `review_*_round24.md`：记录实际交审范围，不把局部通过误记为全局闭合。
4. `source_cards_round24.md` 与 `spectral_round24_sources.json`：原文读取范围、版本、准入或停止理由。
5. `ledger_round24.json`：机器可读状态；`verification_round24.json`：最终复跑与内容身份核验；`manifest_round24.json`：除自身以外全部本轮文件的 SHA-256。

`spectral_source_snapshots/` 保存四份实际核对过的历史来源只读副本。原摘要中的未完成事项没有因保存副本而变为已证明。

## 运行有限证书

只需 Python 标准库。先在本目录依次运行四个分支证书：

```bash
python ratios_round24_certificate.py
python conductor_certificate_round24.py
python spectral_round24_certificate.py
python q_p7_round24_certificate.py
```

然后运行依赖作者类型清单的独立覆盖复核：

```bash
python review_conductor_p7_round24_certificate.py
```

最后一个脚本不导入作者的枚举函数；它用成对 restricted-growth strings 独立构造全部类型，并逐长度比较完整类型清单的摘要，以及全部 72 个标签赋值下的一般参数指数。它读取作者 JSON 作为被比较证据，故应在第四个脚本之后运行。

谱证书中的有限 Fourier 数值核验报告浮点残差；相应正文另有准确代数证明。其余有限有理数与符号指数核验按程序中的精确整数／分数完成。

## 证书不证明什么

程序不验证渐近大筛、SW、PNT、一般筛定理，也不验证未知的 Möbius 相消、原四列频率掩码或逐中心素数供应。七步停止定理覆盖任意整数参数，是解析支配引理与有限类型穷尽结合的结论；这与抽样参数值不同，也与强哥德巴赫的全范围证明不同。

本轮没有采用 Alpöge 声明文件、未经审定的新主定理、ABC 或 GRH 作为已证明输入。相关核查范围见来源卡。

## 用户实际上传声明归档的追加审查

abc_audit/Alpoge_Archive_Direct_Audit_20261208.md 是直接审查总报告，四份专题报告记录真实阅读范围和逐条迁移测试。实际输入共 41 文件、7,424 行，全部主定理以 sorry 占位；本次没有 Lean 编译。原归档在 abc_audit/input，逐文件原源码在 abc_audit/source。

可从当前目录复现文本检查：

~~~bash
python abc_audit/audit_archive.py abc_audit/input/statements_only.tar.gz
~~~

该脚本不执行归档内容，不是 Lean 解析器或数学证明检查器。新增初等结果是原 J23 贡献点的直接 ABC 不等式已自动满足，以及原不交素数窗口的直接和积测试被乘积集分支吸收。它们都只停止具体迁移，不排除其他间接用途。

本次更新总报告、来源卡、状态、核查记录和清单；五条分支证明稿及原五套证书内容不变。
