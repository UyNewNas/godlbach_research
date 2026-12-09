# Round 32 · Ratios 与谱独审

日期：2026-12-08，Asia/Shanghai。R31 及以前轮次保持冻结。

## 本线交付

- ratios_round32.md：原 κ 标签下的正权因子化、完整子 core 的向上因子恒等式、裸候选的统一供应计数、G/Z 的 L¹ 归一化、可合法删除坏标签的绝对门，以及正则化熵的充分接口。
- ratios_round32_certificate.py / .json：真实有限算术支持上的标签换序、零供应实例、局部根数及有理熵包络。诊断参数和权已明确，不冒充原渐近源。
- ratios_round32_sources.json：实际读过的冻结稿、原文版本、检索记录、准入与停止边界。
- review_spectral_round32.md 与同前缀 certificate.py / .json、sources.json：谱 R32 的独立解析审查和精确诊断。

本线主稿 SHA256：0403edfcb30dcec29e70a3fdf17f21d867ef711ef4b37b8aca78232b8057cd8d。

受审谱稿 SHA256：1d805ebb3f7a914e87b3f85c5da6dde0353c0c44cc34d70deb0738729b85c9bd。

本线另由 route3 独立审查；审稿及其证书位于相邻 route3 目录。本 README 不重分发任何文献原文。

## 复算

在包含各路线的完整 round32 目录中，以 Python 3 运行：

    python route2/ratios_round32_certificate.py
    python route2/review_spectral_round32_certificate.py

脚本使用自身位置解析相对路径。主稿哈希不匹配会直接失败，不能悄悄核对另一版。有限证书只核其列明的有限代数范围；无限渐近与量词的依据在主稿和独立审稿中。

## 当前边界

Ratios 的 NEXT31 相对坏 core 供应，以及本轮较弱的绝对坏标签删除门，均未证明。真实反射素数过滤后的条件存活比仍需新算术输入；没有假设 G/Z 为正极限，也没有得到完整 cut/Hall 或原符号能量结论。

谱独审通过的对象是明确 canonical matching 基本块：内部正质量、除少数例外行外的真实好行下界、保留全 Q 的好行低模，以及既定近 δ 真素数标签好—好局部硬配对。例外输出和交叉、历史同源、其余 SOURCE 继续开放。

强哥德巴赫未证明。未改写任何远程仓库、Lean 或冻结旧轮。

