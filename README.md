# IB 数学 AA HL 零基础学习网站 / IB Math AA HL Study Site

一个面向 **零基础** 学习者的 IBDP 数学 · 分析与方法（**Analysis and Approaches, HL**）学习网站。
所有核心概念都**一步步讲清楚**，而不是只列公式——包含直觉引导、分步推导、带解例题、应用、考察点与易错点。

A zero-foundation study site for **IBDP Mathematics — Analysis and Approaches (AA HL)**.
Every core concept is explained step-by-step (intuition → derivation → worked examples → applications → exam-focus → common mistakes), with bilingual (中文 / English) term annotations.

## 内容 / Contents

| 页面 Page | 主题 Topic |
|---|---|
| `index.html` | 总览与零基础学习路线 Overview & study path |
| `na.html` | ① 数与代数 Number & Algebra |
| `functions.html` | ② 函数 Functions |
| `gt.html` | ③ 几何与三角（2D）Geometry & Trigonometry (2D) |
| `vectors.html` | ③ 向量（3D，深度）Vectors (3D, deep dive) |
| `sp.html` | ④ 统计与概率 Statistics & Probability |
| `calculus.html` | ⑤ 微积分（深度）Calculus (deep dive) |

## 本地预览 / Local preview

直接用浏览器打开 `index.html` 即可；或启动一个本地服务器：
Directly open `index.html`, or run a local server:

```bash
python3 -m http.server 8000
# 然后访问 / then open http://localhost:8000
```

## 部署 / Deploy

本站为纯静态站点（HTML + CSS + JS，公式用 MathJax CDN 渲染），可托管于 GitHub Pages / 任意静态托管。
This is a pure static site, deployable to GitHub Pages or any static host.

> 注意：公式依赖 MathJax CDN，预览与部署时需联网。
> Formulas are rendered via the MathJax CDN, so an internet connection is required to view math.
