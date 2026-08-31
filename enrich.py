# -*- coding: utf-8 -*-
"""Append a deep-dive supplement (derivation / examples / application / exam-focus / common mistakes)
to the four remaining topic pages, right before the pager. Raw strings keep LaTeX backslashes intact.
"""
import io, os

BASE = os.path.dirname(os.path.abspath(__file__))

na = r'''<!-- DEEP-SUPPLEMENT -->
      <div class="callout">
        <span class="label">推导 · 等差/等比求和公式从哪来</span>
        <b>等差</b>：设 $S_n=a+(a+d)+\dots+(a+(n-1)d)$。把式子倒写相加：$2S_n=n[2a+(n-1)d]$，故 $S_n=\frac{n}{2}[2a+(n-1)d]=\frac{n}{2}(\text{首}+\text{末})$。
        <b>等比</b>：设 $S_n=a+ar+\dots+ar^{n-1}$。则 $rS_n=ar+\dots+ar^n$。两式相减：$S_n-rS_n=a-ar^n\Rightarrow S_n(1-r)=a(1-r^n)$，所以 $S_n=\frac{a(1-r^n)}{1-r}\ (r\neq1)$。
      </div>

      <div class="callout">
        <span class="label">推导 · 二项式(binomial)系数为什么是 $\binom{n}{r}$</span>
        展开 $(a+b)^n$ 时，项 $a^{n-r}b^r$ 来自「从 n 个括号里挑 r 个取 b、其余取 a」——挑法数就是组合数 $\binom{n}{r}=\frac{n!}{r!(n-r)!}$。所以 $\binom{n}{r}$ 不是硬记，而是「选 r 个位置放 b」的种数。
      </div>

      <div class="example">
        <div class="ex-head">例题 · 数学归纳法(mathematical induction)完整示范</div>
        <div class="ex-body">
          <div class="q">用数学归纳法(mathematical induction)证明：对任意正整数 $n$，$1+2+\dots+n=\frac{n(n+1)}{2}$。</div>
          <details class="solution"><summary>显示分步解答</summary><div class="sol-body">
            <ol class="steps">
              <li><b>基础步(Base)</b>：$n=1$ 时，左边 $=1$，右边 $=\frac{1\cdot2}{2}=1$，成立。</li>
              <li><b>归纳假设(Inductive hypothesis)</b>：假设对某个 $k$ 成立，即 $1+2+\dots+k=\frac{k(k+1)}{2}$。</li>
              <li><b>归纳步(Inductive step)</b>：证对 $k+1$ 成立。左边加一项：$(1+2+\dots+k)+(k+1)=\frac{k(k+1)}{2}+(k+1)=(k+1)\left(\frac{k}{2}+1\right)=\frac{(k+1)(k+2)}{2}$。这正是 $n=k+1$ 时的公式。</li>
              <li><b>结论</b>：由归纳法(mathematical induction)，命题对所有正整数成立。</li>
            </ol>
            <p><b>答</b>：证毕。关键：归纳步必须从「假设成立」推出「下一步成立」，不是直接代。</p>
          </div></details>
        </div>
      </div>

      <div class="example">
        <div class="ex-head">例题 · 二项式(binomial)求指定项系数</div>
        <div class="ex-body">
          <div class="q">在 $(2x+1)^5$ 的展开(expansion)中，求 $x^3$ 项的系数。</div>
          <details class="solution"><summary>显示分步解答</summary><div class="sol-body">
            <ol class="steps">
              <li><b>通项</b>：第 $r+1$ 项为 $\binom{5}{r}(2x)^{5-r}(1)^r=\binom{5}{r}2^{5-r}x^{5-r}$。</li>
              <li><b>令 $x$ 次数为 3</b>：$5-r=3\Rightarrow r=2$。</li>
              <li><b>代 $r=2$</b>：系数 $=\binom{5}{2}2^{3}=10\cdot8=80$。</li>
            </ol>
            <p><b>答</b>：$x^3$ 项系数为 80。</p>
          </div></details>
        </div>
      </div>

      <div class="callout apply">
        <span class="label">应用</span>
        <b>复利(compound interest)</b>：本金 $P$，年利率 $r$，存 $n$ 年，每年计息一次，总额 $P(1+r)^n$——这就是等比数列(geometric sequence)（公比 $1+r$）。<b>棣莫弗(De Moivre)</b>：用 $z^3=1$ 可求单位圆(unit circle)上三个立方根，是「复数(complex number)解多项式(polynomial)」的标准题。
      </div>

      <div class="callout exam">
        <span class="label">考察点</span>
        <ul>
          <li>等差/等比求和公式必考，注意 $r=1$ 时等比求和公式失效（此时和为 $na$）。</li>
          <li>二项式(binomial)：常考「求某一项系数」或「含 $x^k$ 的项」，用通项 $\binom{n}{r}a^{n-r}b^r$。</li>
          <li>数学归纳法(mathematical induction)：基础步 + 归纳假设 + 归纳步，三步缺一不可；HL 还可能考「整除」或「不等式」型归纳。</li>
          <li>复数(complex number)：棣莫弗(De Moivre) $(r(\cos\theta+i\sin\theta))^n=r^n(\cos n\theta+i\sin n\theta)$，求方根时记得有 $n$ 个根均匀分布在圆(unit circle)上。</li>
        </ul>
      </div>

      <div class="callout warn">
        <span class="label">易错点</span>
        <ul>
          <li>等比无穷级数(series)只有 $|r|<1$ 才收敛，和为 $\frac{a}{1-r}$；$|r|\ge1$ 时没有有限和。</li>
          <li>归纳步里不能直接「假设结论成立然后两边加」就当证完——必须从假设推出下一步。</li>
          <li>复数(complex number)开方会得到多个根，别只写一个。</li>
        </ul>
      </div>
'''

functions = r'''<!-- DEEP-SUPPLEMENT -->
      <div class="callout">
        <span class="label">推导 · 反函数(inverse function)为什么要求「一一对应」</span>
        反函数(inverse function) $f^{-1}$ 是把 $y=f(x)$ 的「输出变回输入」。若同一个 $y$ 对应两个 $x$（即函数(function)不是一一对应），反推就不知回到哪个 $x$——所以定义域(domain)上必须单射(injective)才能有反函数(inverse function)。求法：把 $x,y$ 互换再解出 $y$。
      </div>

      <div class="callout">
        <span class="label">推导 · 因式定理(factor theorem)从余数定理来</span>
        用多项式(polynomial)除法：$f(x)=(x-a)Q(x)+R$，其中余数 $R$ 是常数。令 $x=a$ 得 $f(a)=R$。所以「$f(a)=0$ ⟺ 余数为 0 ⟺ $(x-a)$ 是因式」。这就是因式定理(factor theorem)，也是解高次方程、因式分解的核心工具。
      </div>

      <div class="example">
        <div class="ex-head">例题 · 求反函数(inverse function)（带步骤）</div>
        <div class="ex-body">
          <div class="q">求 $f(x)=2x-3$ 的反函数(inverse function)，并说明定义域(domain)/值域(range)如何互换。</div>
          <details class="solution"><summary>显示分步解答</summary><div class="sol-body">
            <ol class="steps">
              <li><b>写 $y=$</b>：$y=2x-3$。</li>
              <li><b>互换 $x,y$</b>：$x=2y-3$。</li>
              <li><b>解出 $y$</b>：$2y=x+3\Rightarrow y=\frac{x+3}{2}$。</li>
              <li><b>定义域(domain)/值域(range)互换</b>：原函数(function)定义域(domain) $\mathbb{R}$、值域(range) $\mathbb{R}$；反函数(inverse function)定义域(domain) $\mathbb{R}$、值域(range) $\mathbb{R}$。</li>
            </ol>
            <p><b>答</b>：$f^{-1}(x)=\frac{x+3}{2}$。图像(graph)上 $f$ 与 $f^{-1}$ 关于 $y=x$ 对称。</p>
          </div></details>
        </div>
      </div>

      <div class="example">
        <div class="ex-head">例题 · 用因式定理(factor theorem)分解</div>
        <div class="ex-body">
          <div class="q">已知 $f(x)=x^3-2x^2-5x+6$ 且 $f(1)=0$，分解 $f(x)$。</div>
          <details class="solution"><summary>显示分步解答</summary><div class="sol-body">
            <ol class="steps">
              <li><b>因式定理(factor theorem)</b>：$f(1)=0$ ⇒ $(x-1)$ 是因式。</li>
              <li><b>多项式(polynomial)除法/综合除法</b>：把 $f(x)\div(x-1)$ 得 $x^2-x-6$。</li>
              <li><b>继续分解</b>：$x^2-x-6=(x-3)(x+2)$。</li>
            </ol>
            <p><b>答</b>：$f(x)=(x-1)(x-3)(x+2)$。根为 $1,3,-2$。</p>
          </div></details>
        </div>
      </div>

      <div class="callout apply">
        <span class="label">应用</span>
        函数(function)是建模的通用语言：把「投入」映射成「产出」。例如利润 $P(x)=R(x)-C(x)$（收入(function)减成本）、人口增长 $P(t)=P_0e^{kt}$。IB 常考「先根据题意写函数(function)，再求最值/反函数(inverse function)」的综合题。
      </div>

      <div class="callout exam">
        <span class="label">考察点</span>
        <ul>
          <li>定义域(domain)/值域(range)：尤其根号内 $\ge0$、分母 $\neq0$、对数(logarithm)真数 $>0$。</li>
          <li>图像(graph)变换(transformation)：平移看「$x-a$ 右移、$+k$ 上移」；伸缩/反射看清作用在哪个变量。</li>
          <li>反函数(inverse function)：先判是否一一对应；定义域(domain)/值域(range)互换。</li>
          <li>HL：因式定理(factor theorem)/余数定理(remainder theorem)、奇偶(even/odd)函数、渐近线(asymptote)与符号图。</li>
        </ul>
      </div>

      <div class="callout warn">
        <span class="label">易错点</span>
        <ul>
          <li>变换顺序：$f(2x-3)$ 看成 $f(2(x-1.5))$，先横缩为 1/2 再右移 1.5，顺序反了会得到错的位置。</li>
          <li>求反函数(inverse function)后，新定义域(domain) = 原函数(function)值域(range)，常忘记限制。</li>
          <li>竖直渐近线(asymptote)来自分母为零；水平渐近线(asymptote)看 $x\to\pm\infty$ 的极限(limit)。</li>
        </ul>
      </div>
'''

gt = r'''<!-- DEEP-SUPPLEMENT -->
      <div class="callout">
        <span class="label">推导 · 正弦定理(sine rule)从面积来</span>
        任意三角形(triangle)面积 $=\frac12 ab\sin C=\frac12 bc\sin A=\frac12 ca\sin B$。三者相等 ⇒ 同除以 $\frac12 abc$ 得 $\frac{\sin A}{a}=\frac{\sin B}{b}=\frac{\sin C}{c}$，即正弦定理(sine rule)。它用于「已知两角一边」或「两边及对角」求未知边/角。
      </div>

      <div class="callout">
        <span class="label">推导 · 余弦定理(cosine rule)从勾股定理来</span>
        在一般三角形(triangle)中，从一个顶点作高，把对边分成两段，对两段分别用勾股定理(Pythagoras)再消去高，可得 $c^2=a^2+b^2-2ab\cos C$。当 $C=90^\circ$ 时 $\cos C=0$，退化为勾股定理(Pythagoras)——所以余弦定理(cosine rule)是勾股定理(Pythagoras)的推广。
      </div>

      <div class="example">
        <div class="ex-head">例题 · 正弦定理(sine rule)的「两解(ambiguous)」陷阱</div>
        <div class="ex-body">
          <div class="q">在 $\triangle ABC$ 中，$a=6,\ b=4,\ \angle A=30^\circ$，求 $\angle B$。</div>
          <details class="solution"><summary>显示分步解答</summary><div class="sol-body">
            <ol class="steps">
              <li><b>正弦定理(sine rule)</b>：$\frac{\sin B}{b}=\frac{\sin A}{a}\Rightarrow \sin B=\frac{b\sin A}{a}=\frac{4\sin30^\circ}{6}=\frac{4\cdot0.5}{6}=\frac{1}{3}$。</li>
              <li><b>反正弦(cosine)</b>：$B=\arcsin(1/3)\approx19.47^\circ$。</li>
              <li><b>第二解</b>：因为 $\sin(180^\circ-B)=\sin B$，还可能有 $B'=180^\circ-19.47^\circ=160.53^\circ$。但要检查：$A+B'=30^\circ+160.53^\circ>180^\circ$，三角形(triangle)内角和超了 ⇒ 舍去。</li>
            </ol>
            <p><b>答</b>：本题只有一解 $B\approx19.47^\circ$。但若 $a$ 更小（如 $a=3$），第二解可能成立——这就是 SSA 的「两解(ambiguous)」情形，��试最爱挖。</p>
          </div></details>
        </div>
      </div>

      <div class="callout apply">
        <span class="label">应用 · 测不可达的距离</span>
        实地测量(Measurement)：要测河对岸塔高或山高，常在不同位置测两个仰角/夹角(angle)，构成三角形(triangle)，用正弦定理(sine rule)/余弦定理(cosine rule)算出未知边长。这是三角(trigonometric)最经典的应用。
      </div>

      <div class="callout exam">
        <span class="label">考察点</span>
        <ul>
          <li>正弦定理(sine rule)：两边及其中一边的对角（SSA）→ 警惕「两解(ambiguous)」。</li>
          <li>余弦定理(cosine rule)：已知三边，或两边夹角(angle)求第三边。</li>
          <li>弧度(radian)与角度互化：$180^\circ=\pi\ \text{rad}$；弧长 $=r\theta$、扇形面积 $=\frac12r^2\theta$（$\theta$ 必须用弧度(radian)）。</li>
          <li>HL 恒等式(identity)：和差角、二倍角、辅助角 $a\sin x+b\cos x=R\sin(x+\alpha)$ 必背。</li>
        </ul>
      </div>

      <div class="callout warn">
        <span class="label">易错点</span>
        <ul>
          <li>弧长/扇形面积公式里的 $\theta$ 是弧度(radian)，用角度会算错数量级。</li>
          <li>SSA 情况要先判断有几解，再决定保留几个。</li>
          <li>单位圆(unit circle)上三角(trigonometric)符号：按象限记（ASTC），别凭感觉。</li>
        </ul>
      </div>
'''

sp = r'''<!-- DEEP-SUPPLEMENT -->
      <div class="callout">
        <span class="label">推导 · 正态分布(normal distribution)为什么要「标准化」</span>
        任何正态变量 $X\sim N(\mu,\sigma^2)$ 都可通过 $Z=\frac{X-\mu}{\sigma}$ 变成标准正态 $Z\sim N(0,1)$（均值(mean) 0、标准差(standard deviation) 1）。这样只需一张标准正态表，就能查任意正态的概率。求 $P(X<x)$ 就是查 $P\left(Z<\frac{x-\mu}{\sigma}\right)$。
      </div>

      <div class="example">
        <div class="ex-head">例题 · 正态分布(normal distribution)求概率</div>
        <div class="ex-body">
          <div class="q">$X\sim N(100,15^2)$，求 $P(85<X<115)$。（已知 $\Phi(1)\approx0.8413$）</div>
          <details class="solution"><summary>显示分步解答</summary><div class="sol-body">
            <ol class="steps">
              <li><b>标准化</b>：$Z=\frac{X-100}{15}$。</li>
              <li><b>边界变换</b>：$85\to\frac{85-100}{15}=-1$，$115\to\frac{115-100}{15}=1$。</li>
              <li><b>查表</b>：$P(-1<Z<1)=\Phi(1)-\Phi(-1)=0.8413-(1-0.8413)=0.8413-0.1587=0.6826$。</li>
            </ol>
            <p><b>答</b>：约 $68.3\%$。这正是「均值(mean)±1 个标准差(standard deviation)覆盖约 68%」的实证。</p>
          </div></details>
        </div>
      </div>

      <div class="example">
        <div class="ex-head">例题 · 假设检验(hypothesis testing)完整流程（比例）</div>
        <div class="ex-body">
          <div class="q">某厂宣称产品合格率 $p=0.9$。抽检 100 件，得 82 件合格。在 5% 显著水平(significance level)下，能否认为合格率下降了？（用近似正态）</div>
          <details class="solution"><summary>显示分步解答</summary><div class="sol-body">
            <ol class="steps">
              <li><b>设假设</b>：$H_0:p=0.9$（无下降），$H_1:p<0.9$（下降，左侧检验）。</li>
              <li><b>检验量</b>：样本比例 $\hat p=82/100=0.82$。在 $H_0$ 下 $\hat p\sim N\left(0.9,\frac{0.9\cdot0.1}{100}\right)=N(0.9,0.0009)$，标准差(standard deviation) $=0.03$。</li>
              <li><b>算 z 值</b>：$z=\frac{0.82-0.9}{0.03}=-2.667$。</li>
              <li><b>临界 / p 值</b>：左侧 5% 临界值 $z_{0.05}\approx-1.645$；或 p 值 $=P(Z<-2.667)\approx0.0038$。</li>
              <li><b>结论</b>：$z=-2.667<-1.645$（或 p≈0.0038<0.05），拒绝 $H_0$。</li>
            </ol>
            <p><b>答</b>：有充分证据认为合格率已低于 90%。</p>
          </div></details>
        </div>
      </div>

      <div class="callout apply">
        <span class="label">应用</span>
        假设检验(hypothesis testing)无处不在：药物是否有效、新教法是否提分、生产线是否失控。核心思想：先假设「没变化($H_0$)」，再看「观察到的数据有多不可能」——若 p 值(p-value)很小，就拒绝 $H_0$。
      </div>

      <div class="callout exam">
        <span class="label">考察点</span>
        <ul>
          <li>描述统计：均值(mean)/中位数(median)/标准差(standard deviation)的计算与含义；outliers 用 $1.5\times\text{IQR}$ 判。</li>
          <li>二项分布(Binomial) $X\sim B(n,p)$、泊松(Poisson) $X\sim Po(\lambda)$ 的条件与期望(expectation) $np$、$\lambda$。</li>
          <li>正态分布(normal distribution)：必会标准化查表；68–95–99.7 经验律。</li>
          <li>假设检验(hypothesis testing)：写 $H_0/H_1$、选检验、算 p 值(p-value)或临界区域、下结论（必须回到情境）。</li>
        </ul>
      </div>

      <div class="callout warn">
        <span class="label">易错点</span>
        <ul>
          <li>二项分布(Binomial)要求「独立、固定概率、固定次数」；否则不能套。</li>
          <li>正态近似二项分布(Binomial)需 $np>5$ 且 $n(1-p)>5$，并做连续性修正(continuity correction)。</li>
          <li>假设检验(hypothesis testing)结论要写「拒绝/不拒绝 $H_0$」并联系实际问题，别只写数字。</li>
          <li>泊松(Poisson)用于「单位时间/空间内的稀有事件发生数」，均值(mean)=方差(variance)=$\lambda$。</li>
        </ul>
      </div>
'''

blocks = {
    "na.html": na,
    "functions.html": gt and functions,  # placeholder, overwritten below
    "gt.html": gt,
    "sp.html": sp,
}
# fix functions mapping
blocks["functions.html"] = functions

anchor = '      <div class="pager">'

for fname, block in blocks.items():
    path = os.path.join(BASE, fname)
    with io.open(path, "r", encoding="utf-8") as f:
        content = f.read()
    if "DEEP-SUPPLEMENT" in content:
        print(f"{fname}: already enriched, skip")
        continue
    if anchor not in content:
        print(f"{fname}: anchor NOT found, skip")
        continue
    # count $ parity within block
    d = block.count("$")
    if d % 2 != 0:
        raise SystemExit(f"MATH PARITY ERROR in {fname}: {d} dollar signs")
    new = content.replace(anchor, block + "\n" + anchor, 1)
    with io.open(path, "w", encoding="utf-8") as f:
        f.write(new)
    print(f"{fname}: enriched (+{block.count(chr(10))} lines)")
print("done")
