# -*- coding: utf-8 -*-
"""Inject detailed, illustrated 'deep-dive' sections before each page's pager.
Raw strings (no f-strings) so LaTeX $...$ and { } survive untouched.
"""
import os

def fig(src, cap):
    return (f'<figure class="figure">\n'
            f'  <img src="assets/img/{src}" alt="{cap}">\n'
            f'  <figcaption><span class="cap-zh">{cap}</span></figcaption>\n'
            f'</figure>\n')

MARK = '<div class="pager">'

# ---------------- VECTORS (priority) ----------------
vectors = '''
      <section class="deep">
      <h2 id="visual">📊 图解深挖 · 把向量画出来</h2>

      <h3>1. 向量到底是什么？大小 + 方向</h3>
      <p>向量(vector)不是一个数，而是一个<strong>带方向的箭头</strong>。在坐标里写成
      $\\mathbf a=(x,y)$，其中 $x,y$ 是它在两条轴上的“影子”（分量(component)）。
      它的<strong>模长(magnitude)</strong>（箭头长度）由勾股定理给出：</p>
      <div class="callout"><span class="label">公式</span>
      $|\\mathbf a|=\\sqrt{x^2+y^2}$，方向角 $\\theta$ 满足 $\\tan\\theta=\\dfrac{y}{x}$。</div>
      ''' + fig("v_basics.svg", "向量 a=(4,3)：横分量 4、纵分量 3，模长 = √(4²+3²)=5") + '''
      <p><b>例：</b>$\\mathbf a=(4,3)$，则 $|\\mathbf a|=5$，方向角 $\\theta=\\arctan(3/4)\\approx 36.9^\\circ$。
      模长只关心“多长”，方向角只关心“朝哪”，二者分开看就不会乱。</p>

      <h3>2. 向量加法：首尾相接 / 平行四边形</h3>
      <p>把 $\\mathbf a$ 的<strong>终点</strong>当作 $\\mathbf b$ 的<strong>起点</strong>，从原点连到新终点的箭头就是 $\\mathbf a+\\mathbf b$。
      用分量算更简单：$(\\mathbf a+\\mathbf b)=(x_1+x_2,\\,y_1+y_2)$。</p>
      <div class="img-grid">
      ''' + fig("v_add.svg", "首尾相接：a 的终点是 b 的起点，结果从原点指向最终点") + fig("v_parallelogram.svg", "平行四边形法则：以 a、b 为邻边，对角线就是 a+b") + '''
      </div>
      <div class="callout tip"><span class="label">提醒</span>
      加法满足交换律 $\\mathbf a+\\mathbf b=\\mathbf b+\\mathbf a$ —— 图上就是两种画法得到同一根对角线。</div>

      <h3>3. 数乘：拉长、压短、反向</h3>
      ''' + fig("v_scalar.svg", "数乘 k·a：k&gt;1 拉长，0&lt;k&lt;1 压短，k&lt;0 反向（仍平行）") + '''
      <p>$k\\mathbf a=(kx,ky)$。关键结论：<b>$k\\mathbf a$ 永远与 $\\mathbf a$ 平行</b>；
      当 $k&lt;0$ 时方向相反。模长 $|k\\mathbf a|=|k|\\cdot|\\mathbf a|$。</p>

      <h3>4. 点积(dot product)与投影(projection)——最常考</h3>
      <p>点积有两种完全等价的算法，必须都记住：</p>
      <div class="callout"><span class="label">公式（双版本）</span>
      代数版：$\\mathbf a\\cdot\\mathbf b=x_1x_2+y_1y_2$（3D 再加 $z_1z_2$）<br>
      几何版：$\\mathbf a\\cdot\\mathbf b=|\\mathbf a||\\mathbf b|\\cos\\theta$</div>
      <p>把几何版两边除以 $|\\mathbf b|$，得到 <strong>$\\mathbf a$ 在 $\\mathbf b$ 上的投影长度</strong>：
      $\\text{proj}_{\\mathbf b}\\mathbf a=\\dfrac{\\mathbf a\\cdot\\mathbf b}{|\\mathbf b|}$。
      这就是 $\\mathbf a$ 在 $\\mathbf b$ 方向上的“影子”有多长。</p>
      ''' + fig("v_projection.svg", "a 在 b 上的投影：从 a 的终点向 b 作垂线，垂足到原点的距离 = a·b/|b|") + '''
      <p><b>例：</b>$\\mathbf a=(4,3),\\ \\mathbf b=(5,0)$。代数点积 $4\\times5+3\\times0=20$，$|\\mathbf b|=5$，
      所以投影长度 $=20/5=4$ —— 正好落在 $(4,0)$，和图上垂足一致。这就是“点积÷长度=投影”的来由。</p>
      <div class="callout warn"><span class="label">易错</span>
      点积是<strong>一个数</strong>，不是向量！写答案别带箭头。$\\mathbf a\\cdot\\mathbf b=0$ 才表示垂直(perpendicular)。</div>

      <h3>5. 3D、直线与平面的方程</h3>
      <div class="img-grid">
      ''' + fig("v_3d.svg", "3D 向量用三个分量 (x,y,z) 表示，三个坐标轴互相垂直") + fig("v_line.svg", "直线 = 一个定点 A + 任意倍数 t 的方向向量 d") + '''
      </div>
      <p><b>直线(line)方程：</b>$\\mathbf r=\\mathbf a+t\\mathbf d$，$t$ 是任意实数。
      $\\mathbf a$ 是线上某点，$\\mathbf d$ 是方向向量(direction vector)。$t$ 跑遍所有实数，就扫出整条直线。</p>
      ''' + fig("v_plane.svg", "平面：法向量 n 垂直于平面内每一条线；方程 n·(r−a)=0") + '''
      <p><b>平面(plane)方程：</b>若 $\\mathbf n$ 是法向量(normal vector)，则平面上任一点 $\\mathbf r$ 满足
      $\\mathbf n\\cdot(\\mathbf r-\\mathbf a)=0$，即 $\\mathbf n\\cdot\\mathbf r=\\mathbf n\\cdot\\mathbf a$。
      记忆法：<b>法向量垂直平面内一切线</b>，所以和位移 $(\\mathbf r-\\mathbf a)$ 的点积为 0。</p>
      <div class="callout exam"><span class="label">考察点</span>
      给你两点求直线 → 用“一点+方向(两点之差)”；给你平面法向量与一点 → 直接写 $\\mathbf n\\cdot\\mathbf r=\\text{常数}$。
      判断平行/垂直，统一翻译成点积或方向向量是否成比例。</div>
      </section>
'''

# ---------------- CALCULUS (priority) ----------------
calculus = '''
      <section class="deep">
      <h2 id="visual">📊 图解深挖 · 把微积分画出来</h2>

      <h3>1. 极限(limit)：看趋势，不要求该点有定义</h3>
      ''' + fig("c_limit.svg", "x 从两边逼近 2，f(x) 逼近 1；即使 x=2 处没定义（空心圈），极限仍可存在") + '''
      <p>$\\displaystyle\\lim_{x\\to c}f(x)=L$ 的意思是：<b>只要 x 足够靠近 c（但不等于 c），f(x) 就任意靠近 L</b>。</p>
      <p><b>例（消零因子）：</b>$\\displaystyle\\lim_{x\\to2}\\frac{x^2-4}{x-2}
      =\\lim_{x\\to2}\\frac{(x-2)(x+2)}{x-2}=\\lim_{x\\to2}(x+2)=4$。
      这里 $x=2$ 时分母为 0 无定义，但极限是 4——因为极限看的是“趋近”，不是“等于”。</p>
      <div class="callout warn"><span class="label">易错</span>
      直接代入得到 $\\frac00$ 不代表极限不存在，要先<strong>约分/因式分解/有理化</strong>再求。</div>

      <h3>2. 导数(derivative)：割线变切线的极限</h3>
      <div class="img-grid">
      ''' + fig("c_tangent.svg", "两点越靠近，割线越贴近曲线；极限位置就是切线") + fig("c_slope.svg", "切线斜率 = Δy/Δx 当 Δx→0，即导数 f′(x)") + '''
      </div>
      <p>从第一原理(first principles)：
      $\\displaystyle f'(x)=\\lim_{h\\to0}\\frac{f(x+h)-f(x)}{h}$。</p>
      <p><b>例：用第一原理求 $f(x)=x^2$ 的导数。</b></p>
      <div class="steps">
        <div class="step"><b>写差分：</b>$\\dfrac{(x+h)^2-x^2}{h}$</div>
        <div class="step"><b>展开：</b>$\\dfrac{x^2+2xh+h^2-x^2}{h}=\\dfrac{2xh+h^2}{h}$</div>
        <div class="step"><b>约分：</b>$\\dfrac{h(2x+h)}{h}=2x+h$</div>
        <div class="step"><b>取极限：</b>$\\lim_{h\\to0}(2x+h)=2x$。所以 $f'(x)=2x$。</div>
      </div>

      <h3>3. f 与 f′：斜率函数告诉你增减</h3>
      ''' + fig("c_ffp.svg", "蓝：原函数 f(x)=x²−1；红：导数 f′(x)=2x（每一点的切线斜率）") + '''
      <ul>
        <li>$f'(x)&gt;0$ → 函数<strong>递增(increasing)</strong>；</li>
        <li>$f'(x)&lt;0$ → 函数<strong>递减(decreasing)</strong>；</li>
        <li>$f'(x)=0$ → <strong>驻点(stationary point)</strong>，可能是极大/极小/拐点。</li>
      </ul>
      <p><b>二阶导 $f''(x)$ 看凹凸：</b>$f''&gt;0$ 凹向上(concave up，像碗)，$f''&lt;0$ 凹向下。</p>
      ''' + fig("c_concavity.svg", "切线位于曲线下方的区域：凹向上，对应 f″&gt;0") + '''

      <h3>4. 积分(integral) = 曲线下的面积</h3>
      ''' + fig("c_riemann.svg", "把面积切成很多细矩形，矩形越细越多，总和越接近真实面积 → 定积分") + '''
      <p>定积分 $\\displaystyle\\int_a^b f(x)\\,dx$ 在几何上就是 <b>x 轴之上、曲线之下的净面积</b>。
      微积分基本定理(Fundamental Theorem)：若 $F'=f$，则 $\\int_a^b f(x)dx=F(b)-F(a)$。
      也就是说，<strong>积分是求导的逆运算</strong>。</p>
      <p><b>例：</b>$\\int_0^2 (2x)\\,dx=\\big[x^2\\big]_0^2=4-0=4$。验证：上图红线的梯形面积 $(0+4)\\times2/2=4$，一致。</p>

      <h3>5. 相关变化率(related rates)与麦克劳林(Maclaurin)</h3>
      <div class="img-grid">
      ''' + fig("c_related.svg", "气球膨胀：半径 r 变，体积 V 也随之变，用链式法则连起来") + fig("c_maclaurin.svg", "红线是 sin x 的麦克劳林前两项 x−x³/6，在 0 附近贴合蓝线") + '''
      </div>
      <p><b>相关变化率：</b>已知 $V=\\frac43\\pi r^3$，两边对时间 $t$ 求导得
      $\\dfrac{dV}{dt}=4\\pi r^2\\dfrac{dr}{dt}$ —— 这就是<strong>链式法则(chain rule)</strong>在物理里的样子：
      体积的变率 = (面积项) × 半径的变率。</p>
      <p><b>麦克劳林级数：</b>把函数在 $x=0$ 附近展开成多项式：
      $f(x)=f(0)+f'(0)x+\\dfrac{f''(0)}{2!}x^2+\\dfrac{f^{(3)}(0)}{3!}x^3+\\cdots$。
      <br><b>例：</b>对 $\\sin x$：$f(0)=0,\\ f'(0)=1,\\ f''(0)=0,\\ f^{(3)}(0)=-1$，得
      $\\sin x\\approx x-\\dfrac{x^3}{6}$（上图红线），在 0 附近非常准。</p>
      <div class="callout exam"><span class="label">考察点</span>
      微分题高频：① 第一原理求导；② 链式法则/乘积法则套用；③ 用二阶导判极大极小；
      ④ 定积分求面积或解微分方程；⑤ 麦克劳林展开前三项。每一步都要写清“对谁求导”。</div>
      </section>
'''

# ---------------- NUMBER & ALGEBRA ----------------
na = '''
      <section class="deep">
      <h2 id="visual">📊 图解深挖 · 数与代数的关键图</h2>

      <h3>复数(complex number)与复平面(Argand diagram)</h3>
      ''' + fig("n_complex.svg", "复平面：横轴实部、纵轴虚部；复数 3+2i 就是点 (3,2)") + '''
      <p>复数 $z=a+bi$ 可以画在平面上：横轴是实部(real part) $a$，纵轴是虚部(imaginary part) $b$。
      <strong>模长(modulus)</strong> $|z|=\\sqrt{a^2+b^2}$，<strong>辐角(argument)</strong> $\\theta=\\arctan(b/a)$。</p>
      <p><b>例：</b>$z=3+2i$，模长 $|z|=\\sqrt{13}$，辐角 $\\theta\\approx33.7^\\circ$。
      共轭(conjugate) $\\bar z=3-2i$。<b>棣莫弗定理(De Moivre)</b>：
      $[r(\\cos\\theta+i\\sin\\theta)]^n=r^n(\\cos n\\theta+i\\sin n\\theta)$，用来算高次幂极方便。</p>

      <h3>二项式定理(binomial theorem)与杨辉三角</h3>
      ''' + fig("n_binomial.svg", "杨辉三角第 n 行就是 (a+b)ⁿ 的展开系数") + '''
      <p>$(a+b)^n=\\displaystyle\\sum_{r=0}^{n}\\binom{n}{r}a^{n-r}b^r$，
      其中系数 $\\binom{n}{r}=\\dfrac{n!}{r!(n-r)!}$ 正好是杨辉三角第 $n$ 行的数。</p>
      <p><b>例：</b>$(a+b)^4=a^4+4a^3b+6a^2b^2+4ab^3+b^4$（系数 1,4,6,4,1 来自第 4 行）。</p>
      <div class="callout"><span class="label">推导</span>
      等比数列求和 $S_n=a+ar+\\cdots+ar^{n-1}=a\\dfrac{1-r^n}{1-r}\\ (r\\neq1)$：
      用 $S_n-rS_n$ 错位相减，中间项全部抵消，只剩首尾，故得该式。</div>
      <div class="callout exam"><span class="label">考察点</span>
      数学归纳法(proof by induction)是 HL 必考：① 证 $n=1$ 成立（基例）；② 假设 $n=k$ 成立，
      推出 $n=k+1$ 也成立；③ 结论对所有正整数成立。两步缺一不可。</div>
      </section>
'''

# ---------------- FUNCTIONS ----------------
functions = '''
      <section class="deep">
      <h2 id="visual">📊 图解深挖 · 函数变换与定义域</h2>

      <h3>图像变换(transformation)：看顶点怎么动</h3>
      ''' + fig("f_transform.svg", "y=(x−2)²+1 由 y=x² 右移 2、上移 1 得到，顶点 (0,0)→(2,1)") + '''
      <p>对 $y=f(x)$：</p>
      <ul>
        <li>$f(x-a)$：图像<strong>向右移</strong> $a$（注意是减号右移）；</li>
        <li>$f(x)+b$：图像<strong>向上移</strong> $b$；</li>
        <li>$f(kx)$：横向压缩为 $1/k$ 倍；</li>
        <li>$-f(x)$：关于 x 轴<strong>翻转</strong>。</li>
      </ul>
      <h3>定义域(domain)与值域(range)</h3>
      ''' + fig("f_domain.svg", "y=√(x+2) 要求根号内≥0，故定义域 x≥−2（蓝色区域）") + '''
      <p>定义域是“能代进去的 x 的范围”。常见限制：<b>分母≠0</b>、<b>根号内≥0</b>、<b>对数真数&gt;0</b>。</p>
      <p><b>例：</b>$f(x)=\\sqrt{x+2}$，需 $x+2\\ge0\\Rightarrow x\\ge-2$，定义域 $[-2,\\infty)$。</p>
      <div class="callout"><span class="label">反函数(inverse)</span>
      求反函数三步：① 把 $y=f(x)$ 中的 $x,y$ 互换；② 解出新的 $y$；③ 标注定义域 = 原函数值域。
      前提：原函数必须是一一对应(one-to-one)，否则先限制定义域。</div>
      <div class="callout warn"><span class="label">易错</span>
      $(f\\circ g)(x)=f(g(x))$ 是“先 g 后 f”，顺序写反是常见扣分项；复合函数定义域要同时满足 g 与 f 的限制。</div>
      </section>
'''

# ---------------- GEOMETRY & TRIG ----------------
gt = '''
      <section class="deep">
      <h2 id="visual">📊 图解深挖 · 三角与单位圆</h2>

      <h3>单位圆(unit circle)：sin、cos 的几何来源</h3>
      ''' + fig("g_unitcircle.svg", "单位圆上任意点 P 的坐标就是 (cos θ, sin θ)；红线是斜边，绿线是两分量") + '''
      <p>半径为 1 的圆上，角 $\\theta$ 终边与圆的交点坐标恰好是 $(\\cos\\theta,\\ \\sin\\theta)$。
      于是 $\\tan\\theta=\\dfrac{\\sin\\theta}{\\cos\\theta}=\\dfrac{y}{x}$。
      这把“抽象的三角函数”变成了“看得见的坐标”，记忆诱导公式(shift identities)全靠它。</p>

      <h3>正弦波与余弦波</h3>
      ''' + fig("g_sincos.svg", "sin x（蓝）与 cos x（红）都是周期 2π 的波形，cos 比 sin 左移 π/2") + '''
      <p>$\\sin x$ 与 $\\cos x$ 周期都是 $2\\pi$；振幅(amplitude)是波峰高度。
      弧度(radian)定义：$\\pi\\text{ rad}=180^\\circ$，求导公式 $\\frac{d}{dx}\\sin x=\\cos x$ 只在弧度下成立。</p>

      <h3>正弦定理与余弦定理</h3>
      ''' + fig("g_triangle.svg", "三角形中，边 a 对角 A，边 b 对角 B，边 c 对角 C") + '''
      <div class="callout"><span class="label">公式</span>
      正弦定理：$\\dfrac{a}{\\sin A}=\\dfrac{b}{\\sin B}=\\dfrac{c}{\\sin C}$（知两角一边用）。<br>
      余弦定理：$c^2=a^2+b^2-2ab\\cos C$（知两边夹角，或三边求角用）。</div>
      <p><b>例（余弦定理）：</b>已知 $a=5,b=7,C=60^\\circ$，则
      $c^2=25+49-2\\cdot5\\cdot7\\cdot\\frac12=74-35=39$，故 $c=\\sqrt{39}\\approx6.24$。</p>
      <div class="callout warn"><span class="label">易错</span>
      正弦定理遇到“两边及一边的对角(SSA)”可能<strong>两解(ambiguous)</strong>：算出的 $\\sin$ 值对应两个互补角，
      要检查第二个角是否也能构成三角形，别漏解也别多解。</div>
      </section>
'''

# ---------------- STATS & PROBABILITY ----------------
sp = '''
      <section class="deep">
      <h2 id="visual">📊 图解深挖 · 统计与概率</h2>

      <h3>正态分布(normal distribution)与标准化(standardization)</h3>
      ''' + fig("s_normal.svg", "钟形曲线关于均值 μ 对称；标准化 Z=(X−μ)/σ 后查表求概率") + '''
      <p>若 $X\\sim N(\\mu,\\sigma^2)$，把它变成标准正态 $Z=\\dfrac{X-\\mu}{\\sigma}\\sim N(0,1)$，
      再查表得概率。这一“平移+缩放”把所有正态分布统一到同一张表。</p>
      <p><b>例：</b>$X\\sim N(70,3^2)$，求 $P(X&lt;76)$。
      $Z=\\dfrac{76-70}{3}=2$，查表 $P(Z&lt;2)\\approx0.9772$。</p>

      <h3>回归(regression)与相关(correlation)</h3>
      ''' + fig("s_regression.svg", "散点 + 最小二乘拟合直线：用一条直线概括整体上升/下降的趋势") + '''
      <p>回归线 $y=a+bx$ 中，$b=r\\dfrac{s_y}{s_x}$（$r$ 是相关系数(correlation coefficient)，
      $|r|$ 越接近 1 线性关系越强）。$r&gt;0$ 正相关，$r&lt;0$ 负相关。</p>

      <h3>假设检验(hypothesis testing)四步</h3>
      <div class="steps">
        <div class="step"><b>立假设：</b>零假设(null hypothesis) $H_0:\\mu=\\mu_0$；备择 $H_1:\\mu\\neq\\mu_0$（或 &lt;/&gt;）。</div>
        <div class="step"><b>算检验量：</b>如 $z=\\dfrac{\\bar x-\\mu_0}{\\sigma/\\sqrt n}$，或 t 统计量。</div>
        <div class="step"><b>比临界 / 看 p 值：</b>若 $|z|&gt;z_{crit}$ 或 p-value &lt; 显著水平 $\\alpha$，则拒绝 $H_0$。</div>
        <div class="step"><b>下结论：</b>用上下文语言写“有足够证据认为……”。</div>
      </div>
      <div class="callout warn"><span class="label">易错</span>
      p-value 小 ≠ 效应大，只代表“碰巧发生的概率小”；且<strong>不拒绝 $H_0$ 不等于证明 $H_0$ 成立</strong>。</div>
      </section>
'''

# ---------------- INDEX ----------------
index = '''
      <section class="deep">
      <h2 id="map">🗺️ 五大主题地图</h2>
      ''' + fig("topic_map.svg", "①数与代数 ②函数 ③几何/向量 是 ⑤微积分 的基础；④统计概率相对独立") + '''
      <p>零基础建议顺序：先吃透 <b>① 数与代数</b>（运算、数列、对数）和 <b>② 函数</b>（图像、变换、反函数），
      再进入 <b>③ 几何与向量</b> 建立空间直觉，这三者是 <b>⑤ 微积分</b> 的地基。
      <b>④ 统计与概率</b> 可以并行学，它更偏数据处理与推断。</p>
      <div class="callout tip"><span class="label">学法</span>
      每学一个公式，先问三件事：① 它解决什么<strong>问题</strong>？② 它是从哪个更简单的东西<strong>推</strong>出来的？
      ③ 考试会怎么<strong>考</strong>、我容易在哪<strong>错</strong>？本站的每一个彩框就是在回答这三问。</div>
      </section>
'''

items = {
    "vectors.html": vectors,
    "calculus.html": calculus,
    "na.html": na,
    "functions.html": functions,
    "gt.html": gt,
    "sp.html": sp,
    "index.html": index,
}

for fn, block in items.items():
    path = fn
    s = open(path, encoding="utf-8").read()
    assert MARK in s, f"marker not found in {fn}"
    s = s.replace(MARK, block + "\n      " + MARK, 1)
    open(path, "w", encoding="utf-8").write(s)
    print("inserted into", fn)

print("ALL INSERTED")
