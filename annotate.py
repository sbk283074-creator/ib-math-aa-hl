#!/usr/bin/env python3
"""Add English glosses in (parentheses) next to core Chinese math terms.

Only annotates visible text: skips HTML tags, <script>/<style> blocks, and
math spans ($...$). Skips a term if it is already immediately followed by
existing Latin text / a half-width parenthesis (i.e. already has an English gloss).
"""
import re, os

# Chinese term -> English gloss. Compounds must be present so they win over
# their shorter substrings (single regex alternation, longest-first, left-to-right).
TERMS = {
    # ---- Vectors (Topic 3 HL) ----
    "位置向量": "position vector",
    "方向向量": "direction vector",
    "单位向量": "unit vector",
    "法向量": "normal vector",
    "零向量": "zero vector",
    "向量方程": "vector equation",
    "向量": "vector",
    "标量": "scalar",
    "模长": "magnitude",
    "模": "modulus",
    "点积": "dot product",
    "叉积": "cross product",
    "平行": "parallel",
    "垂直": "perpendicular",
    "正交": "orthogonal",
    "夹角": "angle",
    "交点": "intersection",
    "直线": "line",
    "平面": "plane",
    "参数": "parameter",
    "分量": "component",
    # ---- Calculus (Topic 5 HL) ----
    "微积分": "calculus",
    "极限": "limit",
    "导数": "derivative",
    "微分": "differentiation",
    "可微": "differentiable",
    "积分": "integral",
    "不定积分": "indefinite integral",
    "定积分": "definite integral",
    "链式法则": "chain rule",
    "乘积法则": "product rule",
    "商法则": "quotient rule",
    "二阶导数": "second derivative",
    "一阶导数": "first derivative",
    "切线": "tangent",
    "斜率": "slope",
    "最值": "extrema",
    "优化": "optimization",
    "面积": "area",
    "换元积分": "integration by substitution",
    "分部积分": "integration by parts",
    "微分方程": "differential equation",
    "麦克劳林": "Maclaurin series",
    "展开": "expansion",
    "级数": "series",
    "运动学": "kinematics",
    "位移": "displacement",
    "速度": "velocity",
    "加速度": "acceleration",
    "变化率": "rate of change",
    "原函数": "antiderivative",
    # ---- Number & Algebra (Topic 1) ----
    "等差数列": "arithmetic sequence",
    "等比数列": "geometric sequence",
    "数列": "sequence",
    "级数": "series",
    "求和": "summation",
    "指数": "exponent",
    "对数": "logarithm",
    "底数": "base",
    "二项式": "binomial",
    "组合数": "combination",
    "排列": "permutation",
    "数学归纳法": "mathematical induction",
    "反证法": "proof by contradiction",
    "复数": "complex number",
    "虚数单位": "imaginary unit",
    "实部": "real part",
    "虚部": "imaginary part",
    "辐角": "argument",
    "棣莫弗定理": "De Moivre's theorem",
    "单位根": "roots of unity",
    "阶乘": "factorial",
    "收敛": "converge",
    "发散": "diverge",
    # ---- Functions (Topic 2) ----
    "反函数": "inverse function",
    "函数": "function",
    "定义域": "domain",
    "值域": "range",
    "映射": "mapping",
    "图像": "graph",
    "变换": "transformation",
    "平移": "translation",
    "反射": "reflection",
    "拉伸": "stretch",
    "奇函数": "odd function",
    "偶函数": "even function",
    "因式定理": "factor theorem",
    "余数定理": "remainder theorem",
    "渐近线": "asymptote",
    "有理函数": "rational function",
    "多项式": "polynomial",
    "线性": "linear",
    "二次": "quadratic",
    "三角": "trigonometric",
    # ---- Geometry & Trigonometry (Topic 3 SL) ----
    "距离": "distance",
    "中点": "midpoint",
    "正弦": "sine",
    "余弦": "cosine",
    "正切": "tangent",
    "正弦定理": "sine rule",
    "余弦定理": "cosine rule",
    "弧度": "radian",
    "单位圆": "unit circle",
    "恒等式": "identity",
    "倍角": "double-angle",
    "和差角": "compound-angle",
    "扇形": "sector",
    "弧长": "arc length",
    "三角形": "triangle",
    "直角三角形": "right triangle",
    "参考角": "reference angle",
    "象限": "quadrant",
    # ---- Statistics & Probability (Topic 4) ----
    "均值": "mean",
    "中位数": "median",
    "众数": "mode",
    "方差": "variance",
    "标准差": "standard deviation",
    "四分位距": "interquartile range (IQR)",
    "相关": "correlation",
    "回归": "regression",
    "相关系数": "correlation coefficient",
    "回归直线": "regression line",
    "最小二乘": "least squares",
    "概率": "probability",
    "独立": "independent",
    "条件概率": "conditional probability",
    "二项分布": "binomial distribution",
    "泊松分布": "Poisson distribution",
    "正态分布": "normal distribution",
    "标准化": "standardize",
    "假设检验": "hypothesis testing",
    "零假设": "null hypothesis",
    "备择假设": "alternative hypothesis",
    "显著性水平": "significance level",
    "样本": "sample",
    "总体": "population",
    "数据": "data",
    "箱线图": "box plot",
    "异常值": "outlier",
    "贝叶斯": "Bayes' theorem",
    "p值": "p-value",
}

# Build pattern: longest keys first so compounds match before substrings.
keys = sorted(TERMS.keys(), key=len, reverse=True)
pattern = re.compile("(" + "|".join(re.escape(k) for k in keys) + ")")

def annotate(text):
    return pattern.sub(
        lambda m: m.group(0)
        if re.match(r"\s*[A-Za-z(]", text[m.end():m.end()+12])  # already has English gloss -> skip
        else m.group(0) + "(" + TERMS[m.group(0)] + ")",
        text,
    )

# Tokenize: protect tags, <script>/<style>, and $...$ math spans.
token_re = re.compile(
    r"(<script[\s\S]*?</script>|<style[\s\S]*?</style>|<[^>]+>|\$[^$]*\$)",
    re.IGNORECASE,
)

def process(s):
    out = []
    last = 0
    for m in token_re.finditer(s):
        out.append(annotate(s[last:m.start()]))
        out.append(m.group(0))  # protected token, unchanged
        last = m.end()
    out.append(annotate(s[last:]))
    return "".join(out)

ROOT = os.path.dirname(os.path.abspath(__file__))
files = ["index.html", "na.html", "functions.html", "gt.html",
         "vectors.html", "sp.html", "calculus.html"]
for f in files:
    p = os.path.join(ROOT, f)
    with open(p, encoding="utf-8") as fh:
        src = fh.read()
    new = process(src)
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(new)
    print(f"annotated {f}: {len(src)} -> {len(new)} chars")
print("done")
