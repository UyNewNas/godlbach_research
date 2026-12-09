# Round 34 · Route 2

轮次日期：2026-12-09，Asia/Shanghai。

**原 NEXT32-ABS、带符号纤维能量与强哥德巴赫仍未证明。** 本目录只记录本轮新推导及谱线独立审查，不修改冻结历史、远程或 Lean。

## Ratios 主稿与实际新增

\(\texttt{ratios\_round34.md}\) 保留同一 N、完整小因子 X、原反射素数中央支集以及原 \(w,\chi,\kappa\)。

本轮证明原非均匀标签的有限时最优命中容量：
\[
\max S_c(H)=\mathscr L_c(\min(A_c,HB_c))
\]
适用于平稳 lift 条件初始化。若辅助初始化密度上界为 M，上界改为
\(\mathscr L_c(\min(A_c,MHB_c))\)。匹配构造逐状态保持原权投影，只用原三因子边和投影自环；无收费的隐藏时钟重置不能使用 M=1。

利用原标签总包络，证明
\[
MH\eta\to0,\qquad
\mathcal F_N(H)=o(Z_N/\ell^2)
\quad\Longrightarrow\quad
G_{\rm bad}=o(Z_N/\ell^2),
\]
无需 \(G_N/Z_N\) 正下界。**失败质量前提本轮未证**，也不能用已知真实 S 的最优时钟构造循环供应它。

本轮还构造真实 bare-proposal Hastings 核，接受率只读取原点权与裸提议大小。它的几何失败准确退回同 c 的反射素数存活率。原 \(N=10^6,c=3\) 完整纤维中，一个真实坏 core 仍可有四步必达的平稳辅助链和任意大熵产生；这些有限结论不假设原 χ 活性，不构成渐近 ABS 的反例。

主稿 SHA256：
\(\texttt{d39a90a55d987e35b3d10ce1667e017fd6f792eb746baee4838911f5e2f353b0}\)。

附件：

- \(\texttt{ratios\_round34\_sources.json}\)：4 项实读原文、版本、具体阅读范围、反向修正查询和准入边界。
- \(\texttt{ratios\_round34\_certificate.py/.json}\)：48 组原型分数标签/平稳辅助链、16 组初始化费用、准确原四点三因子边、原完整纤维包络推论、Hastings 失败与非可逆流代数；PASS。
- 原 4131 点完整纤维只按 SHA 引用冻结 R33 证书，不重复枚举或改变原参数。
- 独立交审由 Chen 路线保存在 \(\texttt{../route3/review\_ratios\_round34.md}\) 及同前缀证书；最终绑定见 manifest。

## 谱线独立审查

\(\texttt{review\_spectral\_round34.md}\) 及同前缀来源卡、证书已完成。受审谱主稿 SHA256：
\(\texttt{91438c7afaee7c57f679d91b45b6b5c122d54c1da2c29c573b358b5068f90db9}\)。

解析独审核准：

1. 真素数平方与完整 Schwartz h 四矩给极大平方异常行数 \(X^{6/25+\epsilon}\)。
2. 同一原 \(F,Q,Z\) 下，这一部分坏尾输出的硬窗费用为 \(V_\nu^2X^{159/100+\epsilon}\)，保留 \(\mathcal K^2\) 包络费用。
3. 非主 Gauss completion 改进同一原全坏行数到 \(X^{19/40+\epsilon}\)，但全部坏输出的绝对低模仍为 \(V_\nu^2X^{73/40+\epsilon}\)，没有闭合。
4. 原 μ 尾与辅助去 μ² 的平方删量严格分开；ND、固定时间选行、原权和全部来源边界保留。

独立精确证书包含 109 个整系数分圆环中的非主 Gauss completion，完全不使用浮点复数；其余有限身份与指数亦 PASS。有限频率诊断不替代无限 Schwartz 尾的解析证明。

## 复现

在完整 Round 34 解压目录执行：

```bash
python route2/ratios_round34_certificate.py
python route2/review_spectral_round34_certificate.py
```

均仅使用 Python 标准库，并按自身文件位置定位主稿和冻结 \(\texttt{prior\_round33}\)。请保留该历史目录，否则原有限纤维的引用证书缺失。

文件 SHA256 与最终独立交审绑定见 \(\texttt{manifest\_route2\_round34.json}\)。未付输入包括原算术成功率、带符号纤维差、谱中等平方坏输出、历史 SOURCE 与上游 \(F^2\) 费用。

