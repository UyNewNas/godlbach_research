# R36 谱线交付

本轮没有完成强哥德巴赫猜想的无条件证明。新无条件增量是：在既定 canonical / ND / 近 delta 真标签块内，通过中间初区间六次矩和正确归一化的有限群 Hausdorff–Young，取得原正平方删量的行三次偏差界。

- 主稿：[spectral_round36.md](spectral_round36.md)。给出一般证明、两侧及全部 dyadic 层、原 F/Q/Z 费用和方法停止定理。
- 有限证书：[spectral_round36_certificate.py](spectral_round36_certificate.py) 及 [JSON](spectral_round36_certificate.json)。纯 Python 标准库，整数／有理数检查；脚本独立运行，不依赖前轮代码。
- 来源卡：[sources_round36.json](sources_round36.json)。记录原定理版本、规范、实读范围和条件输入边界。

两项不同的可选结账为：下截点 `3/20`、总价 `51/32`、余量 `1/160`；或下截点 `61/400`、保持 R35 总价 `159/100`、余量 `1/100`。费用均带原 `V_nu^2 X^epsilon`。不得把两项的最优分量合并。

现有全字符单因子固定偶次矩、插值、Hölder/HY 及原绝对低模价格，在 `beta <= 7/48` 无法给出严格余量。这个方法界的一般证明在主稿，不由有限枚举替代。真实中小平方事件、原逆权联合相关和跨模数带符号估计仍待推进；HM12/GRH 未用于本轮无条件结果。

复核命令：

```bash
python3 spectral_round36_certificate.py
```

本轮源于固定提交 `9802c0750a999fc4865bd2b3ed5a9f4c0fe0cbed`；R35 文件未修改。GitHub 归档由根代理统一处理。
