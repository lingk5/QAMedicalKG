"""
纯Python生成UML活动图SVG，零外部依赖
白底 + 黑框矩形 + 黑字
"""
import os

OUT_DIR = r'c:\Users\张阳扬\Desktop\QAMedicalKG\docs'
FW, FH = 2.2, 0.52   # 框宽、高
GAP = 0.30           # 垂直间距
SW = 16              # 画布宽度
FONT = 'Microsoft YaHei, SimHei, sans-serif'

# ====== SVG 基础元素 ======
def r(x, y, w, h, rx=0.08):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{rx}" fill="white" stroke="black" stroke-width="1.5"/>'

def txt(cx, cy, s, fs=10):
    lines = s.split('\n')
    lines_s = '\n'.join(
        f'<tspan x="{cx:.2f}" dy="0">{line}</tspan>'
        for line in lines
    )
    # 计算baseline偏移，让整体居中
    n = len(lines)
    dy = f'dy="{-fs*(n-1)/2:.1f}"'
    return f'<text x="{cx:.2f}" y="{cy:.2f}" text-anchor="middle" dominant-baseline="middle" font-size="{fs}" fill="black" font-family="{FONT}"><tspan {dy} x="{cx:.2f}">{lines[0]}</tspan>{("".join(f"<tspan x=\"{cx:.2f}\" dy=\"{fs+1}\">{l}</tspan>" for l in lines[1:]))}</text>'

def c(cx, cy, r2=0.16):
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r2}" fill="black"/>'

def dia(cx, cy, w, h):
    pts = f'{cx:.2f},{cy+h/2:.2f} {cx+w/2:.2f},{cy:.2f} {cx:.2f},{cy-h/2:.2f} {cx-w/2:.2f},{cy:.2f}'
    return f'<polygon points="{pts}" fill="white" stroke="black" stroke-width="1.5"/>'

def ln(x1, y1, x2, y2):
    return f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="black" stroke-width="1.2"/>'

_a_counter = 0
def arr(x1, y1, x2, y2, lbl=''):
    global _a_counter
    _a_counter += 1
    cid = f'M{_a_counter}'
    m = f'<marker id="{cid}" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="black"/></marker>'
    l = f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="black" stroke-width="1.2" marker-end="url(#{cid})"/>'
    t = (f'<text x="{(x1+x2)/2:.2f}" y="{(y1+y2)/2-0.18:.2f}" text-anchor="middle" font-size="9" fill="black">{lbl}</text>'
         if lbl else '')
    return m + l + t

def arr_h(x1, y1, x2, y2, lbl='', lbl_y_off=0.18):
    """水平箭头"""
    global _a_counter
    _a_counter += 1
    cid = f'M{_a_counter}'
    m = f'<marker id="{cid}" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="black"/></marker>'
    l = f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="black" stroke-width="1.2" marker-end="url(#{cid})"/>'
    t = (f'<text x="{(x1+x2)/2:.2f}" y="{(y1+y2)/2-lbl_y_off:.2f}" text-anchor="middle" font-size="9" fill="black">{lbl}</text>'
         if lbl else '')
    return m + l + t

def save(name, items, fig_h):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{SW}" height="{fig_h:.1f}" viewBox="0 0 {SW} {fig_h:.1f}">\n'
    svg += '<rect width="100%" height="100%" fill="white"/>\n'
    for item in items:
        svg += item + '\n'
    svg += '</svg>'
    path = os.path.join(OUT_DIR, name)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(svg)
    print(f'Done: {path}')

def bx(cx, cy, s):
    """活动框"""
    return [r(cx-FW/2, cy-FH/2, FW, FH), txt(cx, cy, s)]

def start(cx, y, next_y):
    """起始圆 + 箭头"""
    return [c(cx, y), arr(cx, y-0.16, cx, next_y)]

def end(cx, y):
    """箭头 + 终止圆"""
    return [arr(cx, y+0.25, cx, y+0.42), c(cx, y+0.58)]

# ====== 图3.5.1 问答应流程 ======
def fig351():
    nodes = [
        "输入问题",
        "Ajax发送请求 POST /api/ask",
        "AC自动机实体识别 [问题分类器]",
        "特征词意图分类 [问题分类器]",
        "生成Cypher查询 [问题解析器]",
        "Neo4j图数据库执行 [答案搜索器]",
        "返回JSON结果",
        "前端渲染答案 文本+ECharts图谱",
    ]
    cx = SW / 2
    items = []
    # 起始
    sy = 0.5
    items += start(cx, sy, 0.72)
    # 节点链
    y = 0.72
    for node in nodes:
        items += bx(cx, y, node)
        y += FH + GAP
        items.append(arr(cx, y - FH - GAP + FH/2, cx, y - GAP/2))
    # 结束
    items += end(cx, y)
    save('图3.5.1_问答应流程活动图.svg', items, y + 0.7)

# ====== 图3.5.2 知识图谱浏览 ======
def fig352():
    cx = SW / 2
    lx = cx - FW * 1.2
    rx = cx + FW * 1.2
    items = []

    # 开始
    sy = 0.5
    items += start(cx, sy, 0.72)

    # 初始化加载
    y0 = 0.72 + FH + GAP
    items += bx(cx, 0.72, "初始化图谱加载")
    items.append(arr(cx, 0.72 + FH/2, cx, y0 - GAP/2))
    items += bx(cx, y0, "初始化图谱加载")

    # 决策
    yd = y0 + FH/2 + GAP + FH/2
    items.append(arr(cx, y0 + FH/2, cx, yd + FH/2))
    items.append(dia(cx, yd, FW, FH))
    items.append(txt(cx, yd, "是否输入\n关键词搜索?", fs=9))

    # 左分支
    l1 = yd + FH/2 + GAP + FH/2
    items.append(arr_h(lx, l1, cx - FW/2, yd + FH/2, lbl='是'))
    items += bx(lx, l1, "关键词Cypher查询")
    l2 = l1 + FH + GAP
    items.append(arr(lx, l1 - FH/2, lx, l2 + FH/2))
    items += bx(lx, l2, "显示相关实体网络")
    l3 = l2 + FH + GAP
    items.append(arr(lx, l2 - FH/2, lx, l3 + FH/2))
    items += bx(lx, l3, "点击查看节点详情")

    # 右分支
    r1 = yd + FH/2 + GAP + FH/2
    items.append(arr_h(rx, r1, cx + FW/2, yd + FH/2, lbl='否'))
    items += bx(rx, r1, "直接浏览图谱\n拖拽/缩放", )
    r2 = r1 + FH + GAP
    items.append(arr(rx, r1 - FH/2, rx, r2 + FH/2))
    items += bx(rx, r2, "显示全量图谱网络")
    r3 = r2 + FH + GAP
    items.append(arr(rx, r2 - FH/2, rx, r3 + FH/2))
    items += bx(rx, r3, "点击查看节点详情")

    # 合并
    my = l3 + FH/2 + GAP
    items.append(arr(lx, l3 - FH/2, lx, my + 0.06))
    items.append(arr(rx, r3 - FH/2, rx, my + 0.06))
    items.append(ln(lx, my, rx, my))
    items.append(arr(cx, my, cx, my + GAP * 0.8))

    # 详情页
    dy = my + GAP * 0.8 + FH + GAP
    items += bx(cx, dy, "查看节点详情页")

    # 最终决策
    yf = dy + FH/2 + GAP + FH/2
    items.append(arr(cx, dy + FH/2, cx, yf + FH/2))
    items.append(dia(cx, yf, FW, FH))
    items.append(txt(cx, yf, "继续浏览\n图谱?", fs=9))

    # 是 → 循环（右侧绕回）
    rt_x = cx + FW/2 + 0.1
    items.append(arr_h(cx + FW/2, yf, rt_x, yf, lbl='是'))
    items.append(arr(rt_x, yf, rt_x, yd + FH/2))
    items.append(arr_h(rt_x, yd + FH/2, cx + FW/2, yd + FH/2))

    # 否 → 结束
    ey = yf - FH - 0.55
    items.append(arr_h(cx + FW/2, yf - FH/2, rt_x, yf - FH/2, lbl='否'))
    items.append(arr(rt_x, yf - FH/2, rt_x, ey + 0.58))
    items.append(c(rt_x, ey + 0.58))

    save('图3.5.2_知识图谱浏览活动图.svg', items, ey + 0.75)

# ====== 图3.5.3 疾病详情查询 ======
def fig353():
    cx = SW / 2
    lx = cx - FW * 1.2
    rx = cx + FW * 1.2
    items = []

    # 开始
    sy = 0.5
    items += start(cx, sy, 0.72)

    # 选择搜索方式
    y0 = 0.72 + FH + GAP
    items += bx(cx, 0.72, "选择搜索方式")
    items.append(arr(cx, 0.72 + FH/2, cx, y0 - GAP/2))
    items += bx(cx, y0, "选择搜索方式")

    # 左分支：字母索引
    l1 = y0 + FH/2 + GAP + FH/2
    items.append(arr_h(lx, l1, cx - FW/2, y0 + FH/2, lbl='字母索引'))
    items += bx(lx, l1, "点击字母导航")
    l2 = l1 + FH + GAP
    items.append(arr(lx, l1 - FH/2, lx, l2 + FH/2))
    items += bx(lx, l2, "展示该字母疾病列表")
    l3 = l2 + FH + GAP
    items.append(arr(lx, l2 - FH/2, lx, l3 + FH/2))
    items += bx(lx, l3, "选择目标疾病")
    l4 = l3 + FH + GAP
    items.append(arr(lx, l3 - FH/2, lx, l4 + FH/2))
    items += bx(lx, l4, "展示疾病卡片")

    # 右分支：关键词搜索
    r1 = y0 + FH/2 + GAP + FH/2
    items.append(arr_h(rx, r1, cx + FW/2, y0 + FH/2, lbl='关键词搜索'))
    items += bx(rx, r1, "输入疾病名称\nCypher模糊查询")
    r2 = r1 + FH + GAP
    items.append(arr(rx, r1 - FH/2, rx, r2 + FH/2))
    items.append(dia(rx, r2, FW, FH))
    items.append(txt(rx, r2, "查询结果?", fs=9))

    # 找到 → 卡片
    r3 = r2 + FH/2 + GAP + FH/2
    items.append(arr(rx, r2 - FH/2, rx, r3 + FH/2, lbl='找到'))
    items += bx(rx, r3, "展示疾病卡片")

    # 未找到
    nx = rx + FW * 1.2
    ny = r2
    items.append(arr_h(nx, ny, rx + FW/2, r2, lbl='未找到'))
    items += bx(nx, ny, "提示：未找到\n该疾病")
    # 返回线
    ret_y = (ny + y0) / 2 + 0.05
    items.append(ln(nx, ny - FH/2, nx, ret_y))
    items.append(ln(nx, ret_y, cx - FW/2, ret_y))
    items.append(arr(cx - FW/2, ret_y, cx - FW/2, y0 + FH/2))

    # 合并
    my = l4 + FH/2 + GAP + 0.05
    items.append(arr(lx, l4 - FH/2, lx, my + 0.06))
    items.append(arr(rx, r3 - FH/2, rx, my + 0.06))
    items.append(ln(lx, my, rx, my))
    items.append(arr(cx, my, cx, my + GAP * 0.8))

    # 点击卡片
    card_y = my + GAP * 0.8 + FH + GAP
    items += bx(cx, card_y, "点击疾病卡片\n查询完整属性 [Neo4j]")

    # 详情页
    det_y = card_y + FH + GAP
    items.append(arr(cx, card_y - FH/2, cx, det_y + FH/2))
    items += bx(cx, det_y, "渲染疾病详情页")

    # 最终决策
    yf = det_y + FH/2 + GAP + FH/2
    items.append(arr(cx, det_y + FH/2, cx, yf + FH/2))
    items.append(dia(cx, yf, FW, FH))
    items.append(txt(cx, yf, "返回列表?", fs=9))

    # 是 → 循环
    lx2 = cx - FW/2 - 0.1
    items.append(arr_h(cx - FW/2, yf, lx2, yf, lbl='是'))
    items.append(arr(lx2, yf, lx2, y0 + FH/2))
    items.append(arr(cx - FW/2, y0 + FH/2, lx2, y0 + FH/2))

    # 否 → 结束
    ey = yf - FH - 0.55
    ex = cx + FW/2 + 0.1
    items.append(arr_h(cx + FW/2, yf - FH/2, ex, yf - FH/2, lbl='否'))
    items.append(arr(ex, yf - FH/2, ex, ey + 0.58))
    items.append(c(ex, ey + 0.58))

    save('图3.5.3_疾病详情查询活动图.svg', items, ey + 0.75)

if __name__ == '__main__':
    print('生成 UML 活动图 SVG...')
    _a_counter = 0; fig351()
    _a_counter = 0; fig352()
    _a_counter = 0; fig353()
    print('全部完成！')
