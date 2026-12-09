# Round 33 · Route 2

日期：2026-12-08，Asia/Shanghai。

**本轮研究与独立审查已冻结。强哥德巴赫未证明。原 NEXT32-ABS 与带符号纤维能量保持 OPEN。**

## 本轮完整稿

- \(\texttt{ratios\_round33.md}\)：保留实际同 N 反射素数支集、完整小因子 X 和原 \(w,\kappa,\chi\)。
- \(\texttt{ratios\_round33\_sources.json}\)：原文、版本、实际阅读范围、负面查询与上游冻结输入。
- \(\texttt{ratios\_round33\_certificate.py/.json}\)：有理数参数包络、真实支持和有限代数证书，PASS。

新增结果：

1. 原中央窗的粗因子支集为反链；若同一真实纤维具有条件单调覆盖耦合，则粗因子数 K 必须恒定。故对原源强行引入这种负依赖结构，并不能供应相邻秩的半素数端点。
2. 保留原对数标签的配对装载界，给出相邻秩概率的定量必要条件；同支集覆盖代理要达到 \(o(\eta/\ell)\) 的平均 TV 误差，在非退化原标记质量下反而与目标供应冲突。原标记质量正下界并未假设已知。
3. 在 \(N=10^6\) 的原参数 \(\delta,y\) 和完整 X 纤维上，精确生成 4131 个真实端点，证明一对粗坐标正协方差及同支集覆盖代理的 TV 下界。它是有限诊断，不被推广为渐近反例，也不声称某个原 \(\chi\) 标签必活跃。

Ratios 最终主稿 SHA256：
\(\texttt{7c460fe10d6e037ec300f913bcdeece06423f135c44d41c59d9b8203f149f9c2}\)。

Chen 路线已独立审查并 PASS：
\(\texttt{../route3/review\_ratios\_round33.md}\)，
SHA256 \(\texttt{2635375e7dd20ea2f1ccbdc2f46835bc95d381818faf6d5858c332d4807850ce}\)。
其证书使用不同的真素数乘积生成程序复核原纤维，不依赖本线 SPF 遍历。

## 谱路线独立审查

- \(\texttt{review\_spectral\_round33.md}\)：解析独审 PASS。
- 同前缀 \(\texttt{\_certificate.py/.json}\)：独立有限精确诊断，PASS。
- 同前缀 \(\texttt{\_sources.json}\)：版本及原文准入。

受审谱主稿最终 SHA256：
\(\texttt{dde5240102efe82653b765d27989897d21a770a5cab195ac69501d5c16a707c4}\)。

核准的新增支付为“尾在好行、主在坏高行”的 \(317/200\) 硬窗费用，保留 \(V_\nu^2\)。与原好—好块合并为 \(763/480\)。反向坏尾输出不由交换对称免费得到；上游 \(F^2\) 费用、历史 F 同源和完整 SOURCE 仍开放。另核准非线性 cap 的 \(69/40\) 停止与实际平方标签小倍增准入失败。

## 相对路径复现

在解压后的包根目录执行：

```bash
python route2/ratios_round33_certificate.py
python route2/review_spectral_round33_certificate.py
```

两个脚本均只用 Python 标准库，按自身路径定位主稿；无需原工作区绝对路径。证书负责精确有限身份和源 SHA，渐近定理及量词由完整证明和独立解析审查承担。

文件清单和各 SHA256 见 \(\texttt{manifest\_route2\_round33.json}\)。不修改任何旧轮、远程文件、Lean 或全局预算。

