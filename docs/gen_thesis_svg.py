"""
生成论文全部11张图的SVG版本
白底黑字学术风格 + 大字号
输出目录: 毕业论文/generated_figures_svg/
"""

import os
import math

# ============ 全局配置 ============
OUT_DIR = '/Users/a2914452089/Desktop/QAMedicalKG/毕业论文/generated_figures_svg'
os.makedirs(OUT_DIR, exist_ok=True)

# 字体
FONT_CN = 'SimHei, "Microsoft YaHei", sans-serif'
FONT_EN = 'Consolas, "Microsoft YaHei", monospace'

# 画布宽度（SVG单位，对应pt）
W = 800
# 默认字号
FS_TITLE = 16   # 图标题
FS_HEAD  = 13   # 章节/模块标题
FS_TEXT  = 12   # 正文/框内文字
FS_SMALL = 11   # 箭头标注/图例
FS_LABEL = 10   # 小标注

# 颜色（学术风格：几乎全黑，少量灰度区分）
BLACK     = 'black'
GRAY      = '#555555'
LIGHT_GRAY = '#DDDDDD'
WHITE     = 'white'
BOX_FILL  = 'white'
LINE_COLOR = 'black'

# ============ SVG 基础工具函数 ============

def svg_header(w, h, title=''):
    return f'''<svg xmlns="http://www.w3.org/2000/svg"
  width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<rect width="100%" height="100%" fill="white"/>
<text x="{w//2}" y="28" text-anchor="middle" font-size="{FS_TITLE}" font-family="{FONT_CN}" font-weight="bold" fill="{BLACK}">{title}</text>
'''

def svg_footer():
    return '</svg>'

def rect(x, y, w, h, fill=BOX_FILL, stroke=LINE_COLOR, sw=1.5, rx=4):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" rx="{rx}"/>'

def text(x, y, s, fs=FS_TEXT, anchor='middle', fill=BLACK, bold=False, font=None):
    ff = font or FONT_CN
    bw = ' font-weight="bold"' if bold else ''
    # 处理多行
    lines = s.split('\n')
    if len(lines) == 1:
        return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{fs}" font-family="{ff}" fill="{fill}"{bw}>{s}</text>'
    else:
        dy = fs * 1.2
        y0 = y - (len(lines)-1) * dy / 2
        parts = []
        for i, line in enumerate(lines):
            yy = y0 + i * dy
            parts.append(f'<tspan x="{x}" dy="{dy if i>0 else 0}">{line}</tspan>')
        return f'<text x="{x}" y="{y0}" text-anchor="{anchor}" font-size="{fs}" font-family="{ff}" fill="{fill}"{bw}>{"".join(parts)}</text>'

def line(x1, y1, x2, y2, color=LINE_COLOR, sw=1.2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}"/>'

def arrow(x1, y1, x2, y2, color=LINE_COLOR, sw=1.5, lbl='', lbl_side='right'):
    """带箭头的线，可选标注"""
    # 箭头标记
    mid = len(lbl)  # 用于唯一ID
    marker_id = f'arr_{x1}_{y1}_{x2}_{y2}'
    marker = f'<marker id="{marker_id}" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="{color}"/></marker>'
    l = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}" marker-end="url(#{marker_id})"/>'
    label_svg = ''
    if lbl:
        mx, my = (x1+x2)/2, (y1+y2)/2
        if lbl_side == 'top' or lbl_side == 'above':
            label_svg = f'<text x="{mx}" y="{my-6}" text-anchor="middle" font-size="{FS_SMALL}" fill="{GRAY}" font-family="{FONT_CN}">{lbl}</text>'
        else:
            label_svg = f'<text x="{mx+8}" y="{my+4}" text-anchor="start" font-size="{FS_SMALL}" fill="{GRAY}" font-family="{FONT_CN}">{lbl}</text>'
    return marker + l + label_svg

def diamond(x, y, w, h, fill=WHITE, stroke=LINE_COLOR, sw=1.5):
    """菱形（决策节点）"""
    cx, cy = x + w/2, y + h/2
    half_w, half_h = w/2, h/2
    pts = f'{cx},{cy-half_h} {cx+half_w},{cy} {cx},{cy+half_h} {cx-half_w},{cy}'
    return f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def circle(x, y, r=6, fill=BLACK):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>'

def hbox(x, y, w, h, label, fs=FS_TEXT, fill=BOX_FILL, stroke=LINE_COLOR, sw=1.5, bold=False):
    """水平框（矩形+文字）"""
    return rect(x, y, w, h, fill, stroke, sw) + text(x+w/2, y+h/2+fs*0.35, label, fs, 'middle', BLACK, bold)

def save(filename, content, w, h):
    path = os.path.join(OUT_DIR, filename)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'  ✓ {filename}')
    return path

# ============ 图3.1 用户用例图 ============
def fig_3_1():
    H = 520
    items = [svg_header(W, H, '图3.1  用户用例图')]
    
    # 系统边界框
    sx, sy, sw, sh = 180, 50, 600, 460
    items.append(rect(sx, sy, sw, sh, WHITE, LINE_COLOR, 2))
    items.append(text(sx+sw/2, sy-8, '医药问答系统', FS_HEAD, 'middle', BLACK, True))
    
    # 用户（左侧）
    items.append(rect(40, 200, 100, 40, WHITE, LINE_COLOR, 1.5))
    items.append(text(90, 222, '用户', FS_TEXT, 'middle', BLACK, True))
    
    # 管理员（左侧下方）
    items.append(rect(40, 280, 100, 40, WHITE, LINE_COLOR, 1.5))
    items.append(text(90, 302, '管理员', FS_TEXT, 'middle', BLACK, True))
    
    # 用例（系统框内）
    cases = [
        (260, 100, 140, 38, '智能问答'),
        (440, 100, 140, 38, '知识图谱浏览'),
        (260, 180, 140, 38, '查询药品详情'),
        (440, 180, 140, 38, '疾病信息查询'),
        (260, 260, 140, 38, '注册/登录'),
        (440, 260, 140, 38, '历史记录查看'),
        (350, 340, 140, 38, '数据批量导入'),
        (350, 410, 140, 38, '用户管理'),
    ]
    for (cx, cy, cw, ch, clbl) in cases:
        items.append(rect(cx, cy, cw, ch, WHITE, LINE_COLOR, 1.2))
        items.append(text(cx+cw/2, cy+ch/2+FS_TEXT*0.35, clbl, FS_TEXT, 'middle', BLACK))
    
    # 连接线：用户→用例
    for cx, cy, cw, ch, _ in cases[:6]:
        mx, my = cx, cy + ch/2
        items.append(line(140, 220, mx, my, LINE_COLOR, 1.2))
    
    # 连接线：管理员→用例
    for cx, cy, cw, ch, _ in cases[6:]:
        mx, my = cx, cy + ch/2
        items.append(line(140, 300, mx, my, LINE_COLOR, 1.2))
    
    # 包含关系（用例之间）
    # 智能问答 → 实体识别（可选子功能标注）
    items.append(arrow(400, 119, 260, 119, LINE_COLOR, 1, '包含:实体识别', 'above'))
    
    items.append(svg_footer())
    return save('图3.1_用户用例图.svg', '\n'.join(items), W, H)

# ============ 图3.2 管理员用例图 ============
def fig_3_2():
    H = 520
    items = [svg_header(W, H, '图3.2  管理员用例图')]
    
    sx, sy, sw, sh = 180, 50, 600, 460
    items.append(rect(sx, sy, sw, sh, WHITE, LINE_COLOR, 2))
    items.append(text(sx+sw/2, sy-8, '医药问答管理系统', FS_HEAD, 'middle', BLACK, True))
    
    # 管理员
    items.append(rect(40, 220, 100, 40, WHITE, LINE_COLOR, 1.5))
    items.append(text(90, 242, '管理员', FS_TEXT, 'middle', BLACK, True))
    
    cases = [
        (260, 80,  140, 38, '数据批量导入'),
        (460, 80,  140, 38, '数据导出'),
        (260, 160, 140, 38, '知识图谱维护'),
        (460, 160, 140, 38, '节点关系编辑'),
        (260, 250, 140, 38, '用户账号管理'),
        (460, 250, 140, 38, '权限管理'),
        (260, 340, 140, 38, '系统日志查看'),
        (460, 340, 140, 38, '数据备份恢复'),
    ]
    for (cx, cy, cw, ch, clbl) in cases:
        items.append(rect(cx, cy, cw, ch, WHITE, LINE_COLOR, 1.2))
        items.append(text(cx+cw/2, cy+ch/2+FS_TEXT*0.35, clbl, FS_TEXT, 'middle', BLACK))
    
    for cx, cy, cw, ch, _ in cases:
        mx, my = cx, cy + ch/2
        items.append(line(140, 240, mx, my, LINE_COLOR, 1.2))
    
    items.append(svg_footer())
    return save('图3.2_管理员用例图.svg', '\n'.join(items), W, H)

# ============ 图3.3 问答主流程图 ============
def fig_3_3():
    H = 640
    items = [svg_header(W, H, '图3.3  问答主流程图')]
    
    cx = W / 2  # 中心x
    
    # 起始
    items.append(circle(cx, 45, 8))
    items.append(arrow(cx, 53, cx, 75))
    
    # 输入框
    items.append(rect(cx-120, 75, 240, 40, WHITE, LINE_COLOR, 1.5))
    items.append(text(cx, 100, '用户输入自然语言问题', FS_TEXT, 'middle', BLACK))
    items.append(arrow(cx, 115, cx, 135))
    
    # 实体识别
    items.append(rect(cx-120, 135, 240, 40, WHITE, LINE_COLOR, 1.5))
    items.append(text(cx, 160, 'Aho-Corasick 实体识别', FS_TEXT, 'middle', BLACK))
    items.append(arrow(cx, 175, cx, 195))
    
    # 意图分类
    items.append(rect(cx-120, 195, 240, 40, WHITE, LINE_COLOR, 1.5))
    items.append(text(cx, 220, '意图分类（关键词匹配）', FS_TEXT, 'middle', BLACK))
    items.append(arrow(cx, 235, cx, 255))
    
    # 决策：是否识别到实体
    items.append(diamond(cx-60, 255, 120, 60))
    items.append(text(cx, 288, '识别\n成功？', FS_SMALL, 'middle', BLACK))
    
    # 是 → 生成Cypher
    items.append(arrow(cx+60, 285, cx+140, 285, lbl='是'))
    items.append(rect(cx+140, 265, 160, 40, WHITE, LINE_COLOR, 1.2))
    items.append(text(cx+220, 290, '生成Cypher查询', FS_SMALL, 'middle', BLACK))
    items.append(arrow(cx+300, 285, cx+300, 355))
    
    # 否 → 提示无法理解
    items.append(arrow(cx-60, 285, cx-140, 285, lbl='否', lbl_side='above'))
    items.append(rect(cx-300, 265, 160, 40, WHITE, LINE_COLOR, 1.2))
    items.append(text(cx-220, 290, '提示：无法理解问题', FS_SMALL, 'middle', BLACK))
    items.append(arrow(cx-220, 305, cx-220, 345))
    
    # 执行查询
    items.append(rect(cx+140, 355, 160, 40, WHITE, LINE_COLOR, 1.2))
    items.append(text(cx+220, 380, 'Neo4j执行查询', FS_SMALL, 'middle', BLACK))
    items.append(arrow(cx+220, 395, cx+220, 415))
    
    # 格式化答案
    items.append(rect(cx+140, 415, 160, 40, WHITE, LINE_COLOR, 1.2))
    items.append(text(cx+220, 440, '格式化答案', FS_SMALL, 'middle', BLACK))
    items.append(arrow(cx+220, 455, cx+220, 475))
    
    # 返回结果
    items.append(rect(cx-120, 475, 240, 40, WHITE, LINE_COLOR, 1.5))
    items.append(text(cx, 500, '返回答案+图谱可视化', FS_TEXT, 'middle', BLACK))
    items.append(arrow(cx, 515, cx, 535))
    
    # 结束
    items.append(circle(cx, 543, 8))
    
    # 连接"否"分支到结束
    items.append(arrow(cx-220, 345, cx-220, 395, lbl='结束'))
    items.append(rect(cx-300, 395, 160, 40, WHITE, LINE_COLOR, 1.2))
    items.append(text(cx-220, 420, '返回提示信息', FS_SMALL, 'middle', BLACK))
    items.append(arrow(cx-220, 435, cx-220, 455))
    items.append(arrow(cx-220, 455, cx-120, 475, lbl=''))
    
    items.append(svg_footer())
    return save('图3.3_问答主流程图.svg', '\n'.join(items), W, H)

# ============ 图3.4 疾病详情查询流程图 ============
def fig_3_4():
    H = 600
    items = [svg_header(W, H, '图3.4  疾病详情查询流程图')]
    
    cx = W / 2
    
    items.append(circle(cx, 40, 8))
    items.append(arrow(cx, 48, cx, 68))
    
    items.append(rect(cx-100, 68, 200, 38, WHITE, LINE_COLOR, 1.5))
    items.append(text(cx, 92, '进入疾病列表/搜索', FS_TEXT, 'middle', BLACK))
    items.append(arrow(cx, 106, cx, 126))
    
    # 决策：搜索方式
    items.append(diamond(cx-70, 126, 140, 60))
    items.append(text(cx, 160, '选择搜索\n方式？', FS_SMALL, 'middle', BLACK))
    
    # 字母索引
    items.append(arrow(cx-70, 156, cx-180, 156, lbl='字母索引'))
    items.append(rect(cx-280, 136, 140, 38, WHITE, LINE_COLOR, 1.2))
    items.append(text(cx-210, 159, '按字母导航', FS_SMALL, 'middle', BLACK))
    items.append(arrow(cx-210, 174, cx-210, 194))
    items.append(rect(cx-280, 194, 140, 38, WHITE, LINE_COLOR, 1.2))
    items.append(text(cx-210, 217, '显示疾病列表', FS_SMALL, 'middle', BLACK))
    items.append(arrow(cx-210, 232, cx-210, 252))
    
    # 关键词搜索
    items.append(arrow(cx+70, 156, cx+180, 156, lbl='关键词'))
    items.append(rect(cx+120, 136, 140, 38, WHITE, LINE_COLOR, 1.2))
    items.append(text(cx+190, 159, '输入疾病名称', FS_SMALL, 'middle', BLACK))
    items.append(arrow(cx+190, 174, cx+190, 194))
    
    # 决策：查询结果
    items.append(diamond(cx+120, 194, 140, 60))
    items.append(text(cx+190, 228, '找到\n结果？', FS_SMALL, 'middle', BLACK))
    
    # 找到 → 显示卡片
    items.append(arrow(cx+190, 254, cx+190, 274, lbl='找到'))
    items.append(rect(cx+120, 274, 140, 38, WHITE, LINE_COLOR, 1.2))
    items.append(text(cx+190, 297, '显示疾病卡片', FS_SMALL, 'middle', BLACK))
    
    # 未找到 → 提示
    items.append(arrow(cx+260, 228, cx+340, 228, lbl='未找到'))
    items.append(rect(cx+340, 208, 140, 38, WHITE, LINE_COLOR, 1.2))
    items.append(text(cx+410, 231, '提示：未找到', FS_SMALL, 'middle', BLACK))
    items.append(arrow(cx+410, 246, cx+410, 286))
    items.append(arrow(cx+410, 286, cx+190, 274))
    
    # 合并 → 点击查看详情
    items.append(arrow(cx-210, 232, cx-210, 320))
    items.append(arrow(cx+190, 312, cx+190, 320))
    items.append(rect(cx-100, 320, 200, 38, WHITE, LINE_COLOR, 1.5))
    items.append(text(cx, 344, '点击查看疾病详情', FS_TEXT, 'middle', BLACK))
    items.append(arrow(cx, 358, cx, 378))
    
    # 详情页
    items.append(rect(cx-100, 378, 200, 38, WHITE, LINE_COLOR, 1.5))
    items.append(text(cx, 402, '渲染疾病详情页', FS_TEXT, 'middle', BLACK))
    items.append(arrow(cx, 416, cx, 436))
    
    # 决策：继续浏览？
    items.append(diamond(cx-70, 436, 140, 60))
    items.append(text(cx, 470, '继续\n浏览？', FS_SMALL, 'middle', BLACK))
    
    # 是 → 循环
    items.append(arrow(cx-70, 466, cx-170, 466, lbl='是'))
    items.append(arrow(cx-170, 466, cx-170, 106))
    items.append(arrow(cx-170, 106, cx-100, 106))
    
    # 否 → 结束
    items.append(arrow(cx+70, 466, cx+170, 466, lbl='否'))
    items.append(arrow(cx+170, 466, cx+170, 543))
    items.append(circle(cx+170, 551, 8))
    
    items.append(svg_footer())
    return save('图3.4_疾病详情查询流程图.svg', '\n'.join(items), W, H)

# ============ 图4.1 系统总体架构图 ============
def fig_4_1():
    H = 560
    items = [svg_header(W, H, '图4.1  系统总体架构图')]
    
    # 三层架构
    layer_w = 760
    layer_x = 20
    
    # 表现层
    y1 = 45
    items.append(rect(layer_x, y1, layer_w, 130, WHITE, LINE_COLOR, 2))
    items.append(rect(layer_x, y1, 90, 130, '#F5F5F5', LINE_COLOR, 2))
    items.append(text(layer_x+45, y1+65, '表现层', FS_HEAD, 'middle', BLACK, True))
    
    comps1 = [
        (layer_x+110, y1+10, 160, 50, 'Web浏览器\n(HTML/CSS/JS)'),
        (layer_x+290, y1+10, 150, 50, 'Flask模板\n(Jinja2)'),
        (layer_x+460, y1+10, 140, 50, 'ECharts\n可视化组件'),
        (layer_x+110, y1+70, 320, 50, '前端路由 / AJAX异步请求'),
        (layer_x+460, y1+70, 140, 50, 'D3.js力导向图'),
    ]
    for (cx, cy, cw, ch, clbl) in comps1:
        items.append(rect(cx, cy, cw, ch, WHITE, LINE_COLOR, 1.2))
        items.append(text(cx+cw/2, cy+ch/2, clbl, FS_SMALL, 'middle', BLACK))
    
    # 双向箭头（层间）
    arrow_y1 = y1 + 130
    arrow_y2 = y1 + 150
    for ax in [layer_x+200, layer_x+365, layer_x+530]:
        items.append(line(ax, arrow_y1, ax, arrow_y2, LINE_COLOR, 1.5))
        items.append(text(ax, arrow_y1-4, '▲', FS_SMALL, 'middle', BLACK))
        items.append(text(ax, arrow_y2+4, '▼', FS_SMALL, 'middle', BLACK))
    
    # 业务逻辑层
    y2 = arrow_y2 + 14
    items.append(rect(layer_x, y2, layer_w, 130, WHITE, LINE_COLOR, 2))
    items.append(rect(layer_x, y2, 90, 130, '#F5F5F5', LINE_COLOR, 2))
    items.append(text(layer_x+45, y2+65, '业务逻辑层', FS_HEAD, 'middle', BLACK, True))
    
    comps2 = [
        (layer_x+110, y2+10, 160, 50, 'Flask路由\n控制器'),
        (layer_x+290, y2+10, 150, 50, '问题分类器\n(QuestionClassifier)'),
        (layer_x+460, y2+10, 150, 50, '问题解析器\n(QuestionParser)'),
        (layer_x+110, y2+70, 320, 50, 'Aho-Corasick多模式实体识别'),
        (layer_x+460, y2+70, 150, 50, 'Cypher查询生成\n答案格式化'),
    ]
    for (cx, cy, cw, ch, clbl) in comps2:
        items.append(rect(cx, cy, cw, ch, WHITE, LINE_COLOR, 1.2))
        items.append(text(cx+cw/2, cy+ch/2, clbl, FS_SMALL, 'middle', BLACK))
    
    # 层间箭头
    arrow_y3 = y2 + 130
    arrow_y4 = y2 + 150
    for ax in [layer_x+200, layer_x+365, layer_x+535]:
        items.append(line(ax, arrow_y3, ax, arrow_y4, LINE_COLOR, 1.5))
        items.append(text(ax, arrow_y3-4, '▲', FS_SMALL, 'middle', BLACK))
        items.append(text(ax, arrow_y4+4, '▼', FS_SMALL, 'middle', BLACK))
    
    # 数据访问层
    y3 = arrow_y4 + 14
    items.append(rect(layer_x, y3, layer_w, 130, WHITE, LINE_COLOR, 2))
    items.append(rect(layer_x, y3, 90, 130, '#F5F5F5', LINE_COLOR, 2))
    items.append(text(layer_x+45, y3+65, '数据访问层', FS_HEAD, 'middle', BLACK, True))
    
    comps3 = [
        (layer_x+110, y3+10, 180, 50, 'py2neo\nNeo4j Python驱动'),
        (layer_x+310, y3+10, 160, 50, 'Neo4j图数据库\n(v4.4)'),
        (layer_x+490, y3+10, 160, 50, '知识图谱\n(医疗实体与关系)'),
        (layer_x+110, y3+70, 530, 50, 'Cypher查询执行 / 图数据读取  |  medical2.json原始数据'),
    ]
    for (cx, cy, cw, ch, clbl) in comps3:
        items.append(rect(cx, cy, cw, ch, WHITE, LINE_COLOR, 1.2))
        items.append(text(cx+cw/2, cy+ch/2, clbl, FS_SMALL, 'middle', BLACK))
    
    items.append(svg_footer())
    return save('图4.1_系统总体架构图.svg', '\n'.join(items), W, H)

# ============ 图4.2 系统功能层次图 ============
def fig_4_2():
    H = 520
    items = [svg_header(W, H, '图4.2  系统功能层次图')]
    
    # 根节点
    root_w = 300
    root_x = (W - root_w) / 2
    items.append(rect(root_x, 42, root_w, 44, WHITE, LINE_COLOR, 2))
    items.append(text(W/2, 68, '医药知识图谱问答系统', FS_HEAD, 'middle', BLACK, True))
    
    # 一级模块
    mods = [
        (60,  110, 110, 40, '智能问答\n模块'),
        (200, 110, 110, 40, '知识图谱\n可视化'),
        (340, 110, 110, 40, '疾病百科\n模块'),
        (480, 110, 110, 40, '系统管理\n模块'),
        (620, 110, 110, 40, '数据管理\n模块'),
    ]
    for (mx, my, mw, mh, mlbl) in mods:
        items.append(rect(mx, my, mw, mh, WHITE, LINE_COLOR, 1.5))
        items.append(text(mx+mw/2, my+mh/2, mlbl, FS_SMALL, 'middle', BLACK))
    
    # 连接线（根→一级）
    for (mx, my, mw, mh, _) in mods:
        cx2 = mx + mw/2
        items.append(line(W/2, 86, cx2, my, LINE_COLOR, 1.2))
    
    # 二级功能
    sub_items = [
        # 智能问答
        (60,  170, 110, 34, ['自然语言理解', '意图识别', '实体抽取', 'Cypher生成']),
        # 知识图谱可视化
        (200, 170, 110, 34, ['力导向图展示', '节点搜索', '关系探索', '全局浏览']),
        # 疾病百科
        (340, 170, 110, 34, ['疾病列表', '字母筛选', '关键词搜索', '详情展示']),
        # 系统管理
        (480, 170, 110, 34, ['系统配置', '日志审计']),
        # 数据管理
        (620, 170, 110, 34, ['知识图谱导入', '数据维护']),
    ]
    
    for i, ((mx, my, mw, mh, _), (sx, sy, sw, sh, sub_labels)) in enumerate(zip(mods, sub_items)):
        cx2 = mx + mw/2
        items.append(line(cx2, my+mh, cx2, sy, LINE_COLOR, 1.2))
        n = len(sub_labels)
        sub_h = n * sh
        for j, sl in enumerate(sub_labels):
            sy2 = sy + j * sh
            items.append(rect(sx, sy2, sw, sh-2, WHITE, LINE_COLOR, 1))
            items.append(text(sx+sw/2, sy2+sh/2, sl, FS_SMALL-1, 'middle', BLACK))
    
    items.append(svg_footer())
    return save('图4.2_系统功能层次图.svg', '\n'.join(items), W, H)

# ============ 图4.3 知识图谱局部ER图 ============
def fig_4_3():
    H = 500
    items = [svg_header(W, H, '图4.3  知识图谱局部ER图')]
    
    # 实体框（矩形）
    entities = [
        (100, 80,  'Drug\n药品', '#E3F2FD'),
        (320, 80,  'Disease\n疾病', '#FFEBEE'),
        (540, 80,  'Symptom\n症状', '#E8F5E9'),
        (100, 260, 'Department\n科室', '#FFF9C4'),
        (320, 260, 'Check\n检查', '#F3E5F5'),
        (540, 260, 'Producer\n生产商', '#FFE0B2'),
    ]
    for (ex, ey, elbl, ecolor) in entities:
        ew, eh = 120, 50
        items.append(rect(ex, ey, ew, eh, ecolor, LINE_COLOR, 1.5))
        items.append(text(ex+ew/2, ey+eh/2, elbl, FS_TEXT, 'middle', BLACK))
    
    # 关系连线
    rels = [
        # (x1, y1, x2, y2, label)
        (220, 105, 320, 105, 'TREATS\n治疗'),
        (220, 105, 100, 285, 'BELONGS_TO\n属于'),
        (440, 105, 540, 105, 'HAS_SYMPTOM\n症状'),
        (100, 130, 100, 260, 'PRODUCED_BY\n生产'),
        (320, 130, 320, 260, 'NEED_CHECK\n需要检查'),
        (540, 130, 540, 260, 'HAS_SIDE_EFFECT\n副作用'),
        (220, 285, 320, 285, 'HAS_CHECK\n检查项目'),
    ]
    for (x1, y1, x2, y2, rlbl) in rels:
        items.append(line(x1, y1, x2, y2, LINE_COLOR, 1.2))
        mx, my = (x1+x2)/2, (y1+y2)/2
        items.append(text(mx, my-6, rlbl.split('\n')[0], FS_SMALL-1, 'middle', GRAY))
        items.append(text(mx, my+10, rlbl.split('\n')[1], FS_SMALL-1, 'middle', GRAY))
    
    # 说明
    items.append(text(100, 370, '说明：矩形框表示实体节点，连线表示实体间关系。', FS_SMALL, 'start', GRAY))
    items.append(text(100, 390, 'TREATS（治疗）、HAS_SYMPTOM（症状）等是Neo4j中的关系类型。', FS_SMALL, 'start', GRAY))
    
    items.append(svg_footer())
    return save('图4.3_知识图谱局部ER图.svg', '\n'.join(items), W, H)

# ============ 图4.4 知识图谱整合ER图 ============
def fig_4_4():
    H = 560
    items = [svg_header(W, H, '图4.4  知识图谱整合ER图')]
    
    # 中心：Drug实体
    cx, cy = 400, 80
    items.append(rect(cx-60, cy-25, 120, 50, '#E3F2FD', LINE_COLOR, 2))
    items.append(text(cx, cy, 'Drug\n(药品)', FS_TEXT, 'middle', BLACK, True))
    
    # 周围实体
    around = [
        (cx-280, cy,    'Disease\n(疾病)', '#FFEBEE'),
        (cx+280, cy,    'Symptom\n(症状)', '#E8F5E9'),
        (cx-280, cy+180, 'Department\n(科室)', '#FFF9C4'),
        (cx,      cy+180, 'Check\n(检查)', '#F3E5F5'),
        (cx+280, cy+180, 'Food\n(食物)', '#FFE0B2'),
        (cx,      cy+330, 'Producer\n(生产商)', '#E0E0E0'),
    ]
    for (ax, ay, albl, acolor) in around:
        items.append(rect(ax-60, ay-25, 120, 50, acolor, LINE_COLOR, 1.5))
        items.append(text(ax, ay, albl, FS_TEXT, 'middle', BLACK))
    
    # 关系连线
    edges = [
        (cx, cy+25,  cx-280, cy-25, 'TREATS'),
        (cx, cy+25,  cx+280, cy-25, 'HAS_SIDE_EFFECT'),
        (cx, cy+25,  cx-280, cy+155, 'BELONGS_TO'),
        (cx, cy+25,  cx,     cy+155, 'HAS_CHECK'),
        (cx, cy+25,  cx+280, cy+155, 'DO_EAT / NOT_EAT'),
        (cx-280, cy+25, cx-280, cy+155, 'HAS_SYMPTOM'),
        (cx, cy+25,  cx,     cy+305, 'PRODUCED_BY'),
    ]
    for (x1, y1, x2, y2, elbl) in edges:
        items.append(line(x1, y1, x2, y2, LINE_COLOR, 1.2))
        mx, my = (x1+x2)/2, (y1+y2)/2
        items.append(text(mx, my-5, elbl, FS_SMALL-1, 'middle', GRAY))
    
    # 说明
    items.append(text(60, 460, '说明：本图展示了医药知识图谱中所有核心实体及其关系。', FS_SMALL, 'start', GRAY))
    items.append(text(60, 480, 'Drug（药品）是核心实体，与其余6类实体均存在关系。', FS_SMALL, 'start', GRAY))
    items.append(text(60, 500, '数据来源：medical2.json，通过build_medicalgraph.py导入Neo4j。', FS_SMALL, 'start', GRAY))
    
    items.append(svg_footer())
    return save('图4.4_知识图谱整合ER图.svg', '\n'.join(items), W, H)

# ============ 图4.5 主页与问答界面结构图 ============
def fig_4_5():
    H = 500
    items = [svg_header(W, H, '图4.5  主页与问答界面结构图')]
    
    # 主页
    items.append(rect(250, 50, 300, 44, WHITE, LINE_COLOR, 2))
    items.append(text(400, 77, '系统主页（/）', FS_HEAD, 'middle', BLACK, True))
    
    # 一级页面
    pages = [
        (60,  130, 160, 40, '问答页\n（/ask）'),
        (250, 130, 160, 40, '图谱浏览页\n（/graph）'),
        (440, 130, 160, 40, '疾病列表页\n（/diseases）'),
        (620, 130, 120, 40, '管理页\n（/admin）'),
    ]
    for (px, py, pw, ph, plbl) in pages:
        items.append(rect(px, py, pw, ph, WHITE, LINE_COLOR, 1.5))
        items.append(text(px+pw/2, py+ph/2, plbl, FS_SMALL, 'middle', BLACK))
        cx2 = px + pw/2
        items.append(line(400, 94, cx2, py, LINE_COLOR, 1.2))
    
    # 二级页面/组件
    # 问答页展开
    sub1 = [
        (60,  200, 155, 34, '问题输入框'),
        (60,  240, 155, 34, '意图识别结果'),
        (60,  280, 155, 34, '答案文本区'),
    ]
    for (sx, sy, sw, sh, slbl) in sub1:
        items.append(rect(sx, sy, sw, sh, WHITE, LINE_COLOR, 1))
        items.append(text(sx+sw/2, sy+sh/2, slbl, FS_SMALL-1, 'middle', BLACK))
        items.append(line(140, 170, sx+sw/2, sy, LINE_COLOR, 1))
    
    # 图谱浏览页展开
    sub2 = [
        (250, 200, 160, 34, '全局图谱展示'),
        (250, 240, 160, 34, '节点搜索框'),
        (250, 280, 160, 34, '点击展开关系'),
    ]
    for (sx, sy, sw, sh, slbl) in sub2:
        items.append(rect(sx, sy, sw, sh, WHITE, LINE_COLOR, 1))
        items.append(text(sx+sw/2, sy+sh/2, slbl, FS_SMALL-1, 'middle', BLACK))
        items.append(line(330, 170, sx+sw/2, sy, LINE_COLOR, 1))
    
    # 疾病列表页展开
    sub3 = [
        (440, 200, 160, 34, '字母索引导航'),
        (440, 240, 160, 34, '疾病卡片列表'),
        (440, 280, 160, 34, '疾病详情页'),
    ]
    for (sx, sy, sw, sh, slbl) in sub3:
        items.append(rect(sx, sy, sw, sh, WHITE, LINE_COLOR, 1))
        items.append(text(sx+sw/2, sy+sh/2, slbl, FS_SMALL-1, 'middle', BLACK))
        items.append(line(520, 170, sx+sw/2, sy, LINE_COLOR, 1))
    
    items.append(svg_footer())
    return save('图4.5_主页与问答界面结构图.svg', '\n'.join(items), W, H)

# ============ 图4.6 图谱浏览与疾病百科界面结构图 ============
def fig_4_6():
    H = 480
    items = [svg_header(W, H, '图4.6  图谱浏览与疾病百科界面结构图')]
    
    # 图谱浏览界面
    items.append(rect(30, 45, 340, 380, WHITE, LINE_COLOR, 1.5))
    items.append(rect(30, 45, 340, 36, '#F5F5F5', LINE_COLOR, 1.5))
    items.append(text(200, 68, '图谱浏览界面（/graph）', FS_SMALL, 'middle', BLACK, True))
    
    browser_comps = [
        (50, 100, 300, 38, '搜索框（实体名/关键词）'),
        (50, 148, 300, 38, '力导向图画布（ECharts）'),
        (50, 196, 145, 34, '节点拖拽交互'),
        (205, 196, 145, 34, '缩放/平移控制'),
        (50, 244, 300, 38, '点击节点→显示详情弹窗'),
        (50, 292, 300, 38, '关系边高亮显示'),
        (50, 340, 300, 38, '返回/重置视图按钮'),
    ]
    for (bx, by, bw, bh, blbl) in browser_comps:
        items.append(rect(bx, by, bw, bh, WHITE, LINE_COLOR, 1))
        items.append(text(bx+bw/2, by+bh/2, blbl, FS_SMALL-1, 'middle', BLACK))
    
    # 疾病百科界面
    items.append(rect(430, 45, 340, 380, WHITE, LINE_COLOR, 1.5))
    items.append(rect(430, 45, 340, 36, '#F5F5F5', LINE_COLOR, 1.5))
    items.append(text(600, 68, '疾病百科界面（/diseases）', FS_SMALL, 'middle', BLACK, True))
    
    wiki_comps = [
        (450, 100, 300, 38, '字母索引栏（A-Z）'),
        (450, 148, 300, 38, '搜索框（疾病名）'),
        (450, 196, 300, 38, '疾病卡片列表'),
        (450, 244, 300, 38, '分页控制器'),
        (450, 292, 300, 38, '点击卡片→详情页'),
        (450, 340, 300, 38, '详情页：描述、症状、药品'),
    ]
    for (bx, by, bw, bh, blbl) in wiki_comps:
        items.append(rect(bx, by, bw, bh, WHITE, LINE_COLOR, 1))
        items.append(text(bx+bw/2, by+bh/2, blbl, FS_SMALL-1, 'middle', BLACK))
    
    items.append(svg_footer())
    return save('图4.6_图谱浏览与疾病百科界面结构图.svg', '\n'.join(items), W, H)

# ============ 图6.1 系统功能测试结果 ============
def fig_6_1():
    H = 520
    items = [svg_header(W, H, '图6.1  系统功能测试结果')]
    
    # 表格
    table_x, table_y = 30, 48
    cols = [50, 220, 200, 220, 100]  # 列宽
    headers = ['编号', '测试问题', '问题类型', '系统回答摘要', '测试结果']
    rows = [
        ('1', '感冒有什么症状？', 'disease_symptom', '发烧、咳嗽、流涕...', '通过'),
        ('2', '发烧应该吃什么药？', 'symptom_disease', '对乙酰氨基酚、布洛芬...', '通过'),
        ('3', '糖尿病不能吃什么？', 'disease_not_food', '高糖、高脂肪食物...', '通过'),
        ('4', '高血压吃什么好？', 'disease_do_food', '芹菜、海带、洋葱...', '通过'),
        ('5', '肺炎的病因是什么？', 'disease_cause', '细菌、病毒感染...', '通过'),
        ('6', '糖尿病怎么预防？', 'disease_prevent', '控制饮食、适量运动...', '通过'),
        ('7', '冠心病做什么检查？', 'disease_check', '心电图、心脏彩超...', '通过'),
        ('8', '感冒一般多久好？', 'disease_lasttime', '通常7-10天可自愈...', '通过'),
    ]
    
    # 表头
    cx = table_x
    for i, (hdr, cw) in enumerate(zip(headers, cols)):
        items.append(rect(cx, table_y, cw, 38, '#F0F0F0', LINE_COLOR, 1.2))
        items.append(text(cx+cw/2, table_y+22, hdr, FS_TEXT, 'middle', BLACK, True))
        cx += cw
    
    # 表体
    for r, row in enumerate(rows):
        cy = table_y + 38 + r * 36
        fill = WHITE if r % 2 == 0 else '#FAFAFA'
        cx2 = table_x
        for c, (cell, cw) in enumerate(zip(row, cols)):
            if c == 4:  # 结果列
                items.append(rect(cx2, cy, cw, 36, '#E8F5E9', LINE_COLOR, 1))
                items.append(text(cx2+cw/2, cy+22, cell, FS_SMALL, 'middle', '#2E7D32', True))
            else:
                items.append(rect(cx2, cy, cw, 36, fill, LINE_COLOR, 1))
                items.append(text(cx2+cw/2, cy+22, cell, FS_SMALL, 'middle', BLACK))
            cx2 += cw
    
    total_h = 38 + len(rows) * 36
    
    # 统计信息
    stat_y = table_y + total_h + 25
    items.append(text(table_x, stat_y, '测试统计：', FS_HEAD, 'start', BLACK, True))
    
    stats = [
        ('总用例数', '8', '#F0F0F0'),
        ('通过数', '8', '#E8F5E9'),
        ('失败数', '0', '#FFEBEE'),
        ('通过率', '100%', '#E8F5E9'),
    ]
    stat_x = table_x
    for lbl, val, bg in stats:
        items.append(rect(stat_x, stat_y+10, 100, 50, bg, LINE_COLOR, 1.2))
        items.append(text(stat_x+50, stat_y+30, val, FS_TEXT+2, 'middle', BLACK, True))
        items.append(text(stat_x+50, stat_y+50, lbl, FS_SMALL-1, 'middle', GRAY))
        stat_x += 115
    
    # 测试环境
    env_y = stat_y + 80
    items.append(text(table_x, env_y, '测试环境：macOS + Python 3.8 + Neo4j 4.4.31 + Flask 2.3', FS_SMALL-1, 'start', GRAY))
    items.append(text(table_x, env_y+20, '测试时间：2026年4月', FS_SMALL-1, 'start', GRAY))
    
    items.append(svg_footer())
    return save('图6.1_系统功能测试结果.svg', '\n'.join(items), W, H)

# ============ 主程序 ============
if __name__ == '__main__':
    print('正在生成11张论文图表SVG（白底黑字学术风格，大字号）...\n')
    fig_3_1()
    fig_3_2()
    fig_3_3()
    fig_3_4()
    fig_4_1()
    fig_4_2()
    fig_4_3()
    fig_4_4()
    fig_4_5()
    fig_4_6()
    fig_6_1()
    print(f'\n全部完成！SVG文件已保存至：\n  {OUT_DIR}')
    print('可直接插入Word文档，放大不失真。')
