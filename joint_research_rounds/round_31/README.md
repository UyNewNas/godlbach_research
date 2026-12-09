# Goldbach Round 31 · 研究与复核包

日期：2026-12-08，Asia/Shanghai。

**状态：NOT_PROVED。** 本包不包含强哥德巴赫无条件证明；它完整记录本轮五条路线的局部证明、方法停止、原始来源与可重放的有限诊断。

## 阅读顺序

1. Goldbach_Round31_20261208.md：独立可读的中文总报告，含五条路线的新结果、边界、预算及下一候选引理。
2. ledger_round31.json：119 个继承节点保持原样，新增34个本轮节点，总计153个。节点数量不表示证明完成比例。
3. 五份详细主稿：
   - conductor_round31.md
   - route1/spectral_round31.md
   - route2/ratios_round31.md
   - route3/p7_round31.md
   - route3/quaternion_round31.md
4. review_root_round31.md 与三条路线中的交叉审查记录。
5. source_cards_round31.md、openai_refresh_round31.json 和各线来源卡。

prior_round30 保存上一轮336个文件的完整字节副本；本轮没有重写旧的未证节点来制造闭合。旧节点与新节点的不同范围，应按新节点的 requires、boundary 和 reopen 一起读。

## 精确复现

只需 Python 3.10 或更新版本的标准库，无需网络、Lean、NumPy 或原工作区的外部文件。

在本目录执行：

    python reproduce_round31.py
    python verify_manifest.py

重放程序把本包复制到临时目录，在隔离副本中运行8份证书脚本，逐字节比较生成结果与已保存证书，并核对11份正文／评审绑定、336个冻结文件和119个继承节点。它不会改写本包的证书或历史文件。

如要另存一份带当前时间的重放记录，输出到包外：

    python reproduce_round31.py --output /tmp/goldbach_round31_replay.json

随包的 verification_round31.json 是本轮实际重放结果：8/8 PASS。它不是未来每次运行时间相同的要求。若在包内新增或修改文件，完整 manifest 检查应当报告差异。

## 八份证书分别检查什么

| 脚本 | 检查范围 |
|---|---|
| conductor_round31_certificate.py | 正闭路聚合、精确指数优化、圆分多项式中的矩阵完成与泄漏 |
| route1/spectral_round31_certificate.py | 正中心化、分离误差、原低模、复插值及历史 blob |
| route2/ratios_round31_certificate.py | 真实有限三位图、core 核、完整纤维 Poisson、Hall、割与 TV |
| route2/review_spectral_round31_certificate.py | 谱稿的独立有限复核 |
| route3/p7_round31_certificate.py | 原高度、素数幂判据、严格有理指数及有限 Fourier 恒等式 |
| route3/quaternion_round31_certificate.py | 真实四角、试除、粗度有理界、环与合法标签重排 |
| route3/review_ratios_round31_certificate.py | 原实际路径上的独立流、电阻、容量与 TV 检查 |
| review_root_round31_certificate.py | 独立小除数分类、三个真角色四角与局部输运 |

有限证书用于发现代数、常数、边界和版本错误。它们不证明原渐近估计、所有偶数的 Goldbach 正性或尚未恢复的 SOURCE。一般局部结论依靠主稿中明确给出的数学证明与声明的输入。

## 本轮保持开放的全局条件

- 原非零闭路和到谱能量的桥，以及十阶中心矩。
- 历史原包络、投影与外权同源；canonical 包络的新增上游费用。
- 原真实图的算术导通、全部相关割和带符号回归。
- 唯一返回候选的真实素数／细窗供应。
- 同 N 联合角色的有符号相关与非零物理端点。
- 原预算的全部来源接合与最后逐偶数正性。

R25 价格只扣一次；本轮新增完整导子数值价格为零。本轮没有 Lean 编译、远程发布或外部消息。
