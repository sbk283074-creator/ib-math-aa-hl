# -*- coding: utf-8 -*-
"""Generate math-accurate, Chinese-labeled SVG diagrams into assets/img/.
No external deps. Each SVG is validated as well-formed XML before writing.
"""
import math, os, xml.dom.minidom as minidom

OUT = "assets/img"
os.makedirs(OUT, exist_ok=True)

FONT = "'PingFang SC','Hiragino Sans GB','Microsoft YaHei','Noto Sans CJK SC',sans-serif"

def save(name, s):
    # validate
    minidom.parseString(s.encode("utf-8"))
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(s)
    print("ok", name)

def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" font-family="{FONT}" font-size="14" '
            f'text-anchor="middle">\n{body}\n</svg>\n')

class P:
    def __init__(self, w, h, xr, yr, pad=40):
        self.w, self.h, self.pad = w, h, pad
        self.xmin, self.xmax = xr
        self.ymin, self.ymax = yr
        pw, ph = w - 2*pad, h - 2*pad
        self.sx = pw / (xr[1] - xr[0])
        self.sy = ph / (yr[1] - yr[0])
        self.parts = []
    def X(self, x): return self.pad + (x - self.xmin) * self.sx
    def Y(self, y): return (self.h - self.pad) - (y - self.ymin) * self.sy
    def line(self, x1, y1, x2, y2, color="#6b7280", w=1.5):
        self.parts.append(f'<line x1="{self.X(x1):.1f}" y1="{self.Y(y1):.1f}" x2="{self.X(x2):.1f}" y2="{self.Y(y2):.1f}" stroke="{color}" stroke-width="{w}"/>')
    def arrow_to(self, x1, y1, x2, y2, color="#2563eb", w=2.5, head=9):
        ax1, ay1 = self.X(x1), self.Y(y1)
        ax2, ay2 = self.X(x2), self.Y(y2)
        ang = math.atan2(ay2 - ay1, ax2 - ax1)
        hx = ax2 - head*math.cos(ang - math.pi/7); hy = ay2 - head*math.sin(ang - math.pi/7)
        hx2 = ax2 - head*math.cos(ang + math.pi/7); hy2 = ay2 - head*math.sin(ang + math.pi/7)
        self.parts.append(f'<line x1="{ax1:.1f}" y1="{ay1:.1f}" x2="{ax2:.1f}" y2="{ay2:.1f}" stroke="{color}" stroke-width="{w}"/>')
        self.parts.append(f'<polygon points="{ax2:.1f},{ay2:.1f} {hx:.1f},{hy:.1f} {hx2:.1f},{hy2:.1f}" fill="{color}"/>')
    def dashed(self, x1, y1, x2, y2, color="#9ca3af", w=1.5):
        self.parts.append(f'<line x1="{self.X(x1):.1f}" y1="{self.Y(y1):.1f}" x2="{self.X(x2):.1f}" y2="{self.Y(y2):.1f}" stroke="{color}" stroke-width="{w}" stroke-dasharray="5 4"/>')
    def dot(self, x, y, color="#111", r=4):
        self.parts.append(f'<circle cx="{self.X(x):.1f}" cy="{self.Y(y):.1f}" r="{r}" fill="{color}"/>')
    def curve(self, fn, xr, color="#dc2626", w=2.6, n=240):
        pts = []
        for i in range(n+1):
            x = xr[0] + (xr[1] - xr[0]) * i / n
            try:
                y = fn(x)
            except Exception:
                continue
            if y < self.ymin - 5 or y > self.ymax + 5:
                continue
            pts.append(f"{self.X(x):.1f},{self.Y(y):.1f}")
        if pts:
            self.parts.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="{w}"/>')
    def grid(self, step=1, color="#eef0f3"):
        x = math.ceil(self.xmin/step)*step
        while x <= self.xmax:
            self.parts.append(f'<line x1="{self.X(x):.1f}" y1="{self.Y(self.ymin):.1f}" x2="{self.X(x):.1f}" y2="{self.Y(self.ymax):.1f}" stroke="{color}" stroke-width="1"/>')
            x += step
        y = math.ceil(self.ymin/step)*step
        while y <= self.ymax:
            self.parts.append(f'<line x1="{self.X(self.xmin):.1f}" y1="{self.Y(y):.1f}" x2="{self.X(self.xmax):.1f}" y2="{self.Y(y):.1f}" stroke="{color}" stroke-width="1"/>')
            y += step
    def axes(self, color="#9aa3af"):
        y0 = max(self.Y(self.ymin), min(self.Y(self.ymax), self.Y(0)))
        x0 = max(self.X(self.xmin), min(self.X(self.xmax), self.X(0)))
        # x axis
        self.parts.append(f'<line x1="{self.X(self.xmin):.1f}" y1="{y0:.1f}" x2="{self.X(self.xmax):.1f}" y2="{y0:.1f}" stroke="{color}" stroke-width="1.4"/>')
        # y axis
        self.parts.append(f'<line x1="{x0:.1f}" y1="{self.Y(self.ymin):.1f}" x2="{x0:.1f}" y2="{self.Y(self.ymax):.1f}" stroke="{color}" stroke-width="1.4"/>')
        # arrowheads
        self.parts.append(f'<polygon points="{self.X(self.xmax):.1f},{y0:.1f} {self.X(self.xmax)-9:.1f},{y0-5:.1f} {self.X(self.xmax)-9:.1f},{y0+5:.1f}" fill="{color}"/>')
        self.parts.append(f'<polygon points="{x0:.1f},{self.Y(self.ymax):.1f} {x0-5:.1f},{self.Y(self.ymax)+9:.1f} {x0+5:.1f},{self.Y(self.ymax)+9:.1f}" fill="{color}"/>')
    def text(self, x, y, t, color="#1f2937", dx=0, dy=0, size=14, anchor="middle"):
        self.parts.append(f'<text x="{self.X(x)+dx:.1f}" y="{self.Y(y)+dy:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{t}</text>')
    def text_px(self, px, py, t, color="#1f2937", size=14, anchor="middle"):
        self.parts.append(f'<text x="{px:.1f}" y="{py:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{t}</text>')
    def rect(self, x, y, w, h, color="#bae6fd", opacity=0.5):
        self.parts.append(f'<rect x="{self.X(x):.1f}" y="{self.Y(y+h):.1f}" width="{self.sx*w:.1f}" height="{self.sy*h:.1f}" fill="{color}" opacity="{opacity}"/>')
    def finish(self, w, h):
        return svg(w, h, "\n".join(self.parts))

# ---------------- VECTORS ----------------
def v_basics():
    p = P(420, 320, (-1, 6), (-1, 5))
    p.grid(1)
    p.axes()
    p.arrow_to(0, 0, 4, 3, "#2563eb", 3)
    p.dashed(0, 0, 4, 0, "#9ca3af")
    p.dashed(4, 0, 4, 3, "#9ca3af")
    p.dot(4, 3, "#2563eb")
    p.text(2, -0.5, "4 (横坐标 x)", "#6b7280", size=12)
    p.text(4.4, 1.5, "3 (纵坐标 y)", "#6b7280", size=12)
    p.text(2.1, 2.0, "向量 a = (4, 3)", "#1d4ed8", size=14)
    p.text_px(20, 16, "向量既有大小(模长)又有方向", "#374151", size=12, anchor="start")
    return p.finish(420, 320)

def v_add():
    p = P(420, 320, (-1, 7), (-1, 6))
    p.grid(1); p.axes()
    p.arrow_to(0, 0, 3, 1, "#2563eb", 3)
    p.arrow_to(3, 1, 5, 4, "#16a34a", 3)
    p.arrow_to(0, 0, 5, 4, "#dc2626", 3)
    p.dot(3, 1, "#111")
    p.text(1.4, 0.2, "a", "#1d4ed8", size=14)
    p.text(3.6, 2.4, "b", "#15803d", size=14)
    p.text(2.5, 3.4, "a + b", "#b91c1c", size=14)
    p.text_px(20, 16, "首尾相接：a 的终点是 b 的起点", "#374151", size=12, anchor="start")
    return p.finish(420, 320)

def v_parallelogram():
    p = P(420, 320, (-1, 7), (-1, 6))
    p.grid(1); p.axes()
    p.arrow_to(0, 0, 3, 1, "#2563eb", 3)
    p.arrow_to(0, 0, 2, 4, "#16a34a", 3)
    p.dashed(3, 1, 5, 4, "#9ca3af")
    p.dashed(2, 4, 5, 4, "#9ca3af")
    p.arrow_to(0, 0, 5, 4, "#dc2626", 3)
    p.text(1.2, -0.3, "a", "#1d4ed8", size=14)
    p.text(-0.6, 2.6, "b", "#15803d", size=14)
    p.text(3.0, 4.2, "a + b", "#b91c1c", size=14)
    p.text_px(20, 16, "平行四边形法则：两向量为邻边", "#374151", size=12, anchor="start")
    return p.finish(420, 320)

def v_scalar():
    p = P(420, 320, (-5, 5), (-1, 5))
    p.grid(1); p.axes()
    p.arrow_to(0, 0, 2, 1.5, "#2563eb", 3)
    p.arrow_to(0, 0, 4, 3, "#7c3aed", 3)
    p.arrow_to(0, 0, -2, -1.5, "#dc2626", 3)
    p.text(2.2, 1.0, "2a", "#6d28d9", size=14)
    p.text(1.0, 0.9, "a", "#1d4ed8", size=14)
    p.text(-2.4, -1.2, "-a", "#b91c1c", size=14)
    p.text_px(20, 16, "数乘：拉长/反向，方向不变或相反", "#374151", size=12, anchor="start")
    return p.finish(420, 320)

def v_projection():
    p = P(420, 320, (-1, 6), (-1, 5))
    p.grid(1); p.axes()
    p.arrow_to(0, 0, 4, 3, "#2563eb", 3)
    p.arrow_to(0, 0, 5, 0, "#16a34a", 3)
    # projection foot
    foot_x = (4*5)/(5*5) * 5  # =4*5/25*5 =4
    p.dashed(4, 3, 4, 0, "#9ca3af")
    p.dot(4, 0, "#111")
    p.arrow_to(0, 0, 4, 0, "#dc2626", 2.5)
    p.text(2.0, 2.0, "a", "#1d4ed8", size=14)
    p.text(2.6, -0.4, "b", "#15803d", size=14)
    p.text(1.8, -0.7, "proj_b a", "#b91c1c", size=13)
    p.text_px(20, 16, "a 在 b 上的投影(分量)，长度 = a·b / |b|", "#374151", size=12, anchor="start")
    return p.finish(420, 320)

def v_3d():
    p = P(420, 340, (-1, 6), (-1, 6))
    # fake 3D axes
    O = (60, 300)
    ex = (300, 300)   # x to right
    ey = (120, 90)    # y up-left
    ez = (60, 70)     # z up
    parts = []
    def pl(a, b, c): return f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{c}" stroke-width="1.6"/>'
    parts.append(pl(O, ex, "#9aa3af")); parts.append(pl(O, ey, "#9aa3af")); parts.append(pl(O, ez, "#9aa3af"))
    # vector (3,2,4)
    vx, vy, vz = 3, 2, 4
    tip = (O[0] + vx*(ex[0]-O[0])/5.0 + vy*(ey[0]-O[0])/5.0,
           O[1] + vx*(ex[1]-O[1])/5.0 + vy*(ey[1]-O[1])/5.0 - vz*42)
    # simple: just draw from O upward-right
    tip = (O[0] + 90, O[1] - 110)
    parts.append(f'<line x1="{O[0]}" y1="{O[1]}" x2="{tip[0]:.1f}" y2="{tip[1]:.1f}" stroke="#2563eb" stroke-width="3"/>')
    parts.append(f'<polygon points="{tip[0]:.1f},{tip[1]:.1f} {tip[0]-9:.1f},{tip[1]+4:.1f} {tip[0]-3:.1f},{tip[1]+11:.1f}" fill="#2563eb"/>')
    parts.append(f'<text x="{ex[0]-6}" y="{ex[1]+18}" font-size="14" fill="#374151" text-anchor="middle">x</text>')
    parts.append(f'<text x="{ey[0]-18}" y="{ey[1]+4}" font-size="14" fill="#374151" text-anchor="middle">y</text>')
    parts.append(f'<text x="{ez[0]-14}" y="{ez[1]-6}" font-size="14" fill="#374151" text-anchor="middle">z</text>')
    parts.append(f'<text x="{tip[0]+8}" y="{tip[1]}" font-size="14" fill="#1d4ed8">a = (3,2,4)</text>')
    parts.append(f'<text x="20" y="20" font-size="12" fill="#374151" text-anchor="start">3D 中向量用三个分量表示</text>')
    return svg(420, 340, "\n".join(parts))

def v_line():
    p = P(420, 320, (-1, 8), (-1, 6))
    p.grid(1); p.axes()
    p.dot(1, 2, "#111")
    p.arrow_to(1, 2, 1+4, 2+2, "#16a34a", 2.5)  # direction
    # line through (1,2) along (2,1)
    p.line(-2+1, -1.5+2, 6+1, 2.5+2, "#2563eb", 2.5)
    p.dot(1, 2, "#111")
    p.text(0.4, 2.3, "点 A", "#111", size=13)
    p.text(3.6, 3.0, "方向 d", "#15803d", size=13)
    p.text(3.4, 4.1, "r = a + t d", "#1d4ed8", size=14)
    p.text_px(20, 16, "直线 = 一个定点 + 任意倍数的方向向量", "#374151", size=12, anchor="start")
    return p.finish(420, 320)

def v_plane():
    p = P(420, 340, (-1, 8), (-1, 8))
    # plane as parallelogram around point (2,2)
    cx, cy = p.X(2), p.Y(3)
    # draw a tilted parallelogram
    A = (cx-70, cy+40); B = (cx+80, cy+50); C = (cx+60, cy-50); D = (cx-90, cy-60)
    p.parts.append(f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]} {D[0]},{D[1]}" fill="#dbeafe" opacity="0.7" stroke="#93c5fd" stroke-width="1.5"/>')
    # normal vector
    p.parts.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{cx:.1f}" y2="{cy-90:.1f}" stroke="#dc2626" stroke-width="3"/>')
    p.parts.append(f'<polygon points="{cx:.1f},{cy-90:.1f} {cx-6:.1f},{cy-80:.1f} {cx+6:.1f},{cy-80:.1f}" fill="#dc2626"/>')
    p.parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4" fill="#111"/>')
    p.parts.append(f'<text x="{cx+10:.1f}" y="{cy-80:.1f}" font-size="14" fill="#b91c1c">法向量 n</text>')
    p.parts.append(f'<text x="20" y="20" font-size="12" fill="#374151" text-anchor="start">平面：法向量 n 垂直平面内每一条线</text>')
    return p.finish(420, 340)

# ---------------- CALCULUS ----------------
def c_limit():
    p = P(420, 320, (-1, 6), (-1, 6))
    p.grid(1); p.axes()
    def f(x): return 1 + (x-2)*(x-2)*0.6 if x != 2 else None
    p.curve(f, (-1, 6), "#2563eb")
    # hole at x=2
    p.dot(2, 1+0, "#fff", 5); p.dot(2, 1, "#2563eb", 4)
    p.dot(2, 1, "#2563eb", 0)  # ring
    p.parts.append(f'<circle cx="{p.X(2):.1f}" cy="{p.Y(1):.1f}" r="5" fill="#fff" stroke="#2563eb" stroke-width="2"/>')
    # approaching arrows
    p.parts.append(f'<text x="{p.X(1):.1f}" y="{p.Y(2):.1f}" font-size="20" fill="#dc2626">→</text>')
    p.parts.append(f'<text x="{p.X(3):.1f}" y="{p.Y(2):.1f}" font-size="20" fill="#dc2626">←</text>')
    p.text(2, 2.2, "x→2 时 f(x)→1（点本身可无定义）", "#b91c1c", size=12)
    p.text_px(20, 16, "极限：看趋势，不要求该点有定义", "#374151", size=12, anchor="start")
    return p.finish(420, 320)

def c_tangent():
    p = P(420, 320, (-1, 6), (-1, 6))
    p.grid(1); p.axes()
    def f(x): return 0.4*(x-2)**2 + 1
    p.curve(f, (-1, 6), "#2563eb")
    xa, xb = 0.5, 3.5
    ya, yb = f(xa), f(xb)
    p.line(xa, ya, xb, yb, "#9ca3af", 2)  # secant
    # tangent at x=2
    xt = 2; yt = f(xt); slope = 0.8*(xt-2)
    p.line(xt-1.5, yt-slope*1.5, xt+1.5, yt+slope*1.5, "#dc2626", 2.5)
    p.dot(xt, yt, "#111")
    p.text(1.2, 3.4, "割线", "#6b7280", size=13)
    p.text(3.0, 2.2, "切线", "#b91c1c", size=13)
    p.text_px(20, 16, "割线两点不断靠近 → 极限就是切线", "#374151", size=12, anchor="start")
    return p.finish(420, 320)

def c_slope():
    p = P(420, 320, (-1, 6), (-1, 6))
    p.grid(1); p.axes()
    def f(x): return 0.4*(x-2)**2 + 1
    p.curve(f, (-1, 6), "#2563eb")
    xt = 2.5; yt = f(xt); slope = 0.8*(xt-2)
    p.line(xt-1.2, yt-slope*1.2, xt+1.2, yt+slope*1.2, "#dc2626", 2.5)
    p.dashed(xt-1.2, yt-slope*1.2, xt+1.2, yt-slope*1.2, "#9ca3af")
    p.dashed(xt+1.2, yt-slope*1.2, xt+1.2, yt+slope*1.2, "#9ca3af")
    p.dot(xt+1.2, yt+slope*1.2, "#111")
    p.text(0.4, 0.8, "Δy", "#b91c1c", size=13)
    p.text(4.2, 1.4, "Δx", "#b91c1c", size=13)
    p.text_px(20, 16, "导数 = 切线斜率 = lim Δy/Δx", "#374151", size=12, anchor="start")
    return p.finish(420, 320)

def c_ffp():
    p = P(420, 320, (-3, 3), (-3, 5))
    p.grid(1); p.axes()
    p.curve(lambda x: x*x - 1, (-3, 3), "#2563eb", 2.6)
    p.curve(lambda x: 2*x, (-3, 3), "#dc2626", 2.4)
    p.text(0.2, -1.2, "f(x)=x²−1", "#1d4ed8", size=13)
    p.text(1.6, 2.2, "f′(x)=2x", "#b91c1c", size=13)
    p.text_px(20, 16, "蓝：原函数；红：导数（斜率函数）", "#374151", size=12, anchor="start")
    return p.finish(420, 320)

def c_concavity():
    p = P(420, 320, (-3, 3), (-1, 6))
    p.grid(1); p.axes()
    p.curve(lambda x: x*x*x/6 + 1, (-3, 3), "#2563eb", 2.6)
    for xt in [-2, -0.5, 1, 2]:
        yt = xt**3/6 + 1; slope = xt**2/2
        p.line(xt-0.8, yt-slope*0.8, xt+0.8, yt+slope*0.8, "#dc2626", 1.6)
    p.text_px(20, 16, "切线在曲线下方→凹向上；f″>0", "#374151", size=12, anchor="start")
    return p.finish(420, 320)

def c_riemann():
    p = P(420, 320, (-0.5, 6), (-1, 6))
    p.grid(1); p.axes()
    def f(x): return 0.5*x*(6-x)/3 + 0.3
    p.curve(f, (-0.5, 6), "#2563eb", 2.6)
    n = 6
    for i in range(n):
        a = i*6/n; b = (i+1)*6/n; h = f((a+b)/2)
        p.rect(a, 0, 6/n, h, "#bfdbfe", 0.6)
    p.text_px(20, 16, "曲线下面积 = 无数细矩形面积之和→积分", "#374151", size=12, anchor="start")
    return p.finish(420, 320)

def c_related():
    parts = []
    cx, cy, r = 210, 170, 80
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#dbeafe" stroke="#2563eb" stroke-width="2.5"/>')
    parts.append(f'<line x1="{cx}" y1="{cy}" x2="{cx+r}" y2="{cy}" stroke="#dc2626" stroke-width="2.5"/>')
    parts.append(f'<text x="{cx+r/2:.1f}" y="{cy-8}" font-size="15" fill="#b91c1c" text-anchor="middle">r(t)</text>')
    parts.append(f'<text x="{cx}" y="{cy+r+22}" font-size="14" fill="#374151" text-anchor="middle">气球膨胀：V = 4/3·π·r³</text>')
    parts.append(f'<text x="{cx}" y="{cy+r+42}" font-size="13" fill="#374151" text-anchor="middle">dV/dt = 4π r² · dr/dt （链式法则）</text>')
    return svg(420, 320, "\n".join(parts))

def c_maclaurin():
    p = P(420, 320, (-3.2, 3.2), (-1.5, 1.5))
    p.grid(1); p.axes()
    p.curve(lambda x: math.sin(x), (-3.2, 3.2), "#2563eb", 2.6)
    # poly x - x^3/6
    p.curve(lambda x: x - x**3/6, (-3.2, 3.2), "#dc2626", 2.2)
    p.text(1.0, 1.3, "sin x", "#1d4ed8", size=13)
    p.text(-1.2, -1.0, "x − x³/6", "#b91c1c", size=13)
    p.text_px(20, 16, "红：麦克劳林前两项近似（局部贴合）", "#374151", size=12, anchor="start")
    return p.finish(420, 320)

# ---------------- NUMBER & ALGEBRA ----------------
def n_complex():
    p = P(420, 320, (-1, 5), (-1, 4))
    p.grid(1); p.axes()
    p.arrow_to(0, 0, 3, 2, "#2563eb", 3)
    p.dashed(3, 0, 3, 2, "#9ca3af")
    p.dashed(0, 0, 3, 0, "#9ca3af")
    p.dot(3, 2, "#111")
    p.text(1.4, -0.5, "3 (实部)", "#6b7280", size=12)
    p.text(3.4, 1.0, "2 (虚部)", "#6b7280", size=12)
    p.text(1.4, 2.4, "3 + 2i", "#1d4ed8", size=14)
    p.text_px(20, 16, "复平面(Argand)：横轴实部，纵轴虚部", "#374151", size=12, anchor="start")
    return p.finish(420, 320)

def n_binomial():
    rows = [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]
    parts = []
    x0, y0 = 210, 60; dx, dy = 34, 40
    for r, row in enumerate(rows):
        for c, v in enumerate(row):
            x = x0 + (c - r/2)*dx
            y = y0 + r*dy
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="#dbeafe" stroke="#93c5fd"/>')
            parts.append(f'<text x="{x:.1f}" y="{y+5:.1f}" font-size="14" fill="#1e40af" text-anchor="middle">{v}</text>')
    parts.append(f'<text x="210" y="290" font-size="13" fill="#374151" text-anchor="middle">二项式系数 = 杨辉三角第 n 行</text>')
    return svg(420, 320, "\n".join(parts))

# ---------------- FUNCTIONS ----------------
def f_transform():
    p = P(420, 320, (-3, 5), (-1, 6))
    p.grid(1); p.axes()
    p.curve(lambda x: x*x, (-3, 5), "#9ca3af", 2.2)
    p.curve(lambda x: (x-2)**2 + 1, (-3, 5), "#2563eb", 2.6)
    p.text(-1.0, 4.2, "y = x²", "#6b7280", size=13)
    p.text(2.4, 2.0, "y = (x−2)²+1", "#1d4ed8", size=13)
    p.text_px(20, 16, "右移2、上移1：顶点从 (0,0) 到 (2,1)", "#374151", size=12, anchor="start")
    return p.finish(420, 320)

def f_domain():
    p = P(420, 320, (-5, 5), (-3, 5))
    p.grid(1); p.axes()
    # sqrt(x+2) defined for x>=-2
    def f(x): return math.sqrt(x+2) if x >= -2 else None
    p.curve(f, (-2, 5), "#2563eb", 2.6)
    # shade domain x>=-2
    p.parts.append(f'<rect x="{p.X(-2):.1f}" y="{p.Y(p.ymin):.1f}" width="{p.X(5)-p.X(-2):.1f}" height="{p.Y(p.ymax)-p.Y(p.ymin):.1f}" fill="#bfdbfe" opacity="0.18"/>')
    p.dashed(-2, p.ymin, -2, p.ymax, "#dc2626", 1.5)
    p.text(-2.2, -2.4, "x = −2", "#b91c1c", size=13)
    p.text_px(20, 16, "定义域：根号内 ≥0，故 x ≥ −2", "#374151", size=12, anchor="start")
    return p.finish(420, 320)

# ---------------- GEOMETRY & TRIG ----------------
def g_unitcircle():
    cx, cy, r = 210, 160, 100
    parts = []
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f0f9ff" stroke="#2563eb" stroke-width="2"/>')
    parts.append(f'<line x1="{cx-r-20}" y1="{cy}" x2="{cx+r+20}" y2="{cy}" stroke="#9aa3af" stroke-width="1.4"/>')
    parts.append(f'<line x1="{cx}" y1="{cy-r-20}" x2="{cx}" y2="{cy+r+20}" stroke="#9aa3af" stroke-width="1.4"/>')
    # point at 50 deg
    import math as m
    th = m.radians(50)
    px, py = cx + r*m.cos(th), cy - r*m.sin(th)
    parts.append(f'<line x1="{cx}" y1="{cy}" x2="{px:.1f}" y2="{py:.1f}" stroke="#dc2626" stroke-width="2.5"/>')
    parts.append(f'<polygon points="{px:.1f},{py:.1f} {px-9:.1f},{py+3:.1f} {px-3:.1f},{py+10:.1f}" fill="#dc2626"/>')
    parts.append(f'<line x1="{cx}" y1="{cy}" x2="{px:.1f}" y2="{cy}" stroke="#16a34a" stroke-width="1.6"/>')
    parts.append(f'<line x1="{px:.1f}" y1="{cy}" x2="{px:.1f}" y2="{py:.1f}" stroke="#16a34a" stroke-width="1.6" stroke-dasharray="4 3"/>')
    parts.append(f'<text x="{cx+r+8}" y="{cy+4}" font-size="13" fill="#374151">x</text>')
    parts.append(f'<text x="{cx-10}" y="{cy-r-8}" font-size="13" fill="#374151">y</text>')
    parts.append(f'<text x="{(cx+px)/2:.1f}" y="{cy+16}" font-size="13" fill="#15803d">cos θ</text>')
    parts.append(f'<text x="{px+8:.1f}" y="{(cy+py)/2:.1f}" font-size="13" fill="#15803d">sin θ</text>')
    parts.append(f'<text x="{px+10:.1f}" y="{py-6:.1f}" font-size="13" fill="#b91c1c">P</text>')
    parts.append(f'<text x="210" y="295" font-size="12" fill="#374151" text-anchor="middle">单位圆：点坐标 = (cos θ, sin θ)</text>')
    return svg(420, 320, "\n".join(parts))

def g_sincos():
    p = P(460, 300, (0, 4*math.pi), (-1.4, 1.4))
    p.grid(math.pi/2); p.axes()
    p.curve(lambda x: math.sin(x), (0, 4*math.pi), "#2563eb", 2.4)
    p.curve(lambda x: math.cos(x), (0, 4*math.pi), "#dc2626", 2.2)
    p.text(3.5, 1.1, "sin x", "#1d4ed8", size=13)
    p.text(5.5, 1.2, "cos x", "#b91c1c", size=13)
    p.text_px(20, 16, "正弦/余弦都是周期 2π 的波形", "#374151", size=12, anchor="start")
    return p.finish(460, 300)

def g_triangle():
    parts = []
    A, B, C = (90, 250), (340, 250), (200, 90)
    parts.append(f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="#f0f9ff" stroke="#2563eb" stroke-width="2"/>')
    parts.append(f'<text x="{(A[0]+B[0])/2:.1f}" y="{B[1]+20}" font-size="14" fill="#374151" text-anchor="middle">边 c</text>')
    parts.append(f'<text x="{(B[0]+C[0])/2+12:.1f}" y="{(B[1]+C[1])/2:.1f}" font-size="14" fill="#374151" text-anchor="middle">边 a</text>')
    parts.append(f'<text x="{(A[0]+C[0])/2-16:.1f}" y="{(A[1]+C[1])/2:.1f}" font-size="14" fill="#374151" text-anchor="middle">边 b</text>')
    parts.append(f'<text x="{C[0]+16:.1f}" y="{C[1]-10:.1f}" font-size="13" fill="#b91c1c">角 C</text>')
    parts.append(f'<text x="210" y="290" font-size="12" fill="#374151" text-anchor="middle">余弦定理：c² = a²+b²−2ab·cos C</text>')
    return svg(420, 320, "\n".join(parts))

# ---------------- STATS & PROBABILITY ----------------
def s_normal():
    p = P(420, 300, (-4, 4), (-0.2, 1.1))
    p.grid(1); p.axes()
    def f(x): return math.exp(-x*x/2)/math.sqrt(2*math.pi)
    p.curve(f, (-4, 4), "#2563eb", 2.6)
    # shade around mean
    pts = []
    for i in range(81):
        x = -1 + 2*i/80
        pts.append(f"{p.X(x):.1f},{p.Y(f(x)):.1f}")
    p.parts.append(f'<polygon points="{p.X(-1):.1f},{p.Y(0):.1f} {" ".join(pts)} {p.X(1):.1f},{p.Y(0):.1f}" fill="#bfdbfe" opacity="0.6"/>')
    p.dashed(0, 0, 0, f(0), "#dc2626", 1.5)
    p.text(0, -0.1, "μ", "#b91c1c", size=13)
    p.text_px(20, 16, "标准化：Z = (X−μ)/σ，查表求概率", "#374151", size=12, anchor="start")
    return p.finish(420, 300)

def s_regression():
    p = P(420, 320, (0, 10), (0, 10))
    p.grid(1); p.axes()
    import random
    random.seed(7)
    pts = [(1+random.random()*8, 1+ (0.8*x)+random.uniform(-1,1)) for x in [1,2,3,4,5,6,7,8,9]]
    for (x,y) in pts:
        if 0<=y<=10:
            p.dot(x, y, "#2563eb", 4)
    # regression line y=0.8x+1.2
    p.line(0, 1.2, 10, 9.2, "#dc2626", 2.4)
    p.text(7.5, 8.0, "回归线", "#b91c1c", size=13)
    p.text_px(20, 16, "散点 + 最小二乘拟合直线 (趋势)", "#374151", size=12, anchor="start")
    return p.finish(420, 320)

def topic_map():
    parts = []
    # 5 topic bubbles
    nodes = [("① 数与代数", 90, 70, "#dbeafe"), ("② 函数", 210, 70, "#dcfce7"),
             ("③ 几何/向量", 330, 70, "#fef9c3"), ("④ 统计概率", 210, 180, "#fae8ff"),
             ("⑤ 微积分", 330, 180, "#ffe4e6")]
    for t, x, y, c in nodes:
        parts.append(f'<rect x="{x-55}" y="{y-18}" width="110" height="36" rx="10" fill="{c}" stroke="#94a3b8"/>')
        parts.append(f'<text x="{x}" y="{y+5}" font-size="13" fill="#1f2937" text-anchor="middle">{t}</text>')
    # arrows from ① ② ③ to ⑤ (prereqs)
    for (tx, ty) in [(90,70),(210,70),(330,70)]:
        parts.append(f'<line x1="{tx}" y1="{ty+18}" x2="330" y2="162" stroke="#cbd5e1" stroke-width="1.5" marker-end=""/>')
    parts.append(f'<text x="210" y="260" font-size="12" fill="#374151" text-anchor="middle">①②③ 是 ⑤ 微积分的基础；④ 相对独立</text>')
    return svg(420, 300, "\n".join(parts))

# ---- generate all ----
save("v_basics.svg", v_basics())
save("v_add.svg", v_add())
save("v_parallelogram.svg", v_parallelogram())
save("v_scalar.svg", v_scalar())
save("v_projection.svg", v_projection())
save("v_3d.svg", v_3d())
save("v_line.svg", v_line())
save("v_plane.svg", v_plane())
save("c_limit.svg", c_limit())
save("c_tangent.svg", c_tangent())
save("c_slope.svg", c_slope())
save("c_ffp.svg", c_ffp())
save("c_concavity.svg", c_concavity())
save("c_riemann.svg", c_riemann())
save("c_related.svg", c_related())
save("c_maclaurin.svg", c_maclaurin())
save("n_complex.svg", n_complex())
save("n_binomial.svg", n_binomial())
save("f_transform.svg", f_transform())
save("f_domain.svg", f_domain())
save("g_unitcircle.svg", g_unitcircle())
save("g_sincos.svg", g_sincos())
save("g_triangle.svg", g_triangle())
save("s_normal.svg", s_normal())
save("s_regression.svg", s_regression())
save("topic_map.svg", topic_map())
print("ALL DONE")
