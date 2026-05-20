"""
重新绘制第四章图片 —— 白底黑字风格（学术论文标准）
需要重做：图4.1 系统总体架构图、图4.2 系统功能层次图、图4.5 系统整体界面结构图
保留不动：图4.3 E-R图、图4.4 整合E-R图
"""
from PIL import Image, ImageDraw, ImageFont
import os

OUTPUT_DIR = r"C:\Users\张阳扬\Desktop\QAMedicalKG\docs\charts"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ─────────────────── 通用配置 ───────────────────
BG      = (255, 255, 255)   # 白底
FG      = (0, 0, 0)         # 黑字
GRAY    = (80, 80, 80)      # 深灰（次要文字）
BORDER  = (0, 0, 0)         # 黑色边框
DASHED  = (120, 120, 120)   # 虚线颜色
LINE_W  = 2                  # 线宽

# 字体加载
def get_font(size):
    tries = [
        r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\simhei.ttf",
        r"C:\Windows\Fonts\simsun.ttc",
    ]
    for p in tries:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except:
                pass
    return ImageFont.load_default()

def draw_rect(draw, x1, y1, x2, y2, text, font, fill=BG, border=BORDER, lw=LINE_W, text_color=FG):
    draw.rectangle([x1, y1, x2, y2], fill=fill, outline=border, width=lw)
    # 文字居中
    try:
        bbox = font.getbbox(text)
        tw, th = bbox[2]-bbox[0], bbox[3]-bbox[1]
    except:
        tw, th = draw.textsize(text, font=font)
    tx = x1 + (x2 - x1 - tw) / 2
    ty = y1 + (y2 - y1 - th) / 2
    draw.text((tx, ty), text, fill=text_color, font=font)

def draw_multiline_rect(draw, x1, y1, x2, y2, lines, font, fill=BG, border=BORDER, lw=LINE_W, text_color=FG):
    draw.rectangle([x1, y1, x2, y2], fill=fill, outline=border, width=lw)
    try:
        line_h = font.getbbox("A")[3] + 4
    except:
        line_h = 18
    total_h = len(lines) * line_h
    start_y = y1 + (y2 - y1 - total_h) / 2
    for i, line in enumerate(lines):
        try:
            bbox = font.getbbox(line)
            tw = bbox[2] - bbox[0]
        except:
            tw, _ = draw.textsize(line, font=font)
        tx = x1 + (x2 - x1 - tw) / 2
        draw.text((tx, start_y + i * line_h), line, fill=text_color, font=font)

def arrow_down(draw, x, y1, y2, color=BORDER, lw=LINE_W):
    draw.line([(x, y1), (x, y2)], fill=color, width=lw)
    draw.polygon([(x-6, y2-10), (x+6, y2-10), (x, y2)], fill=color)

def arrow_right(draw, x1, x2, y, color=BORDER, lw=LINE_W):
    draw.line([(x1, y), (x2, y)], fill=color, width=lw)
    draw.polygon([(x2-10, y-6), (x2-10, y+6), (x2, y)], fill=color)

def line_h(draw, x1, x2, y, color=BORDER, lw=LINE_W):
    draw.line([(x1, y), (x2, y)], fill=color, width=lw)

def line_v(draw, x, y1, y2, color=BORDER, lw=LINE_W):
    draw.line([(x, y1), (x, y2)], fill=color, width=lw)


# ═══════════════════════════════════════════════
# 图4.1 系统总体架构图（三层架构 + 各组件）
# ═══════════════════════════════════════════════
def create_architecture():
    W, H = 900, 620
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    f_title = get_font(22)
    f_layer = get_font(17)
    f_comp  = get_font(14)
    f_small = get_font(12)

    # 标题
    title = "系统总体架构图"
    try:
        tw = f_title.getbbox(title)[2]
    except:
        tw, _ = draw.textsize(title, font=f_title)
    draw.text(((W - tw) / 2, 18), title, fill=FG, font=f_title)

    # 外框
    draw.rectangle([30, 55, W-30, H-30], outline=BORDER, width=2)

    # ── 表现层 ──
    LAYER_X1, LAYER_X2 = 30, W-30
    ly1, ly2 = 55, 200
    draw.rectangle([LAYER_X1, ly1, LAYER_X2, ly2], outline=BORDER, width=2)
    # 左侧层名
    draw.rectangle([LAYER_X1, ly1, LAYER_X1+100, ly2], fill=(230,230,230), outline=BORDER, width=2)
    draw.text((LAYER_X1+8, ly1 + (ly2-ly1)//2 - 10), "表现层", fill=FG, font=f_layer)
    # 组件
    boxes = [
        (160, 85, 310, 130, "Web 浏览器\n(HTML/CSS/JS)"),
        (350, 85, 500, 130, "Flask 模板\n(Jinja2)"),
        (540, 85, 690, 130, "ECharts\n可视化组件"),
        (730, 85, 860, 130, "Bootstrap\nUI框架"),
        (160, 145, 500, 185, "前端路由 / AJAX 异步请求"),
        (540, 145, 860, 185, "知识图谱 D3.js 力导向图"),
    ]
    for (bx1, by1, bx2, by2, text) in boxes:
        lines = text.split("\n")
        draw_multiline_rect(draw, bx1, by1, bx2, by2, lines, f_comp)

    # ── 双向箭头（层间） ──
    for x in [350, 500, 650]:
        draw.line([(x, 200), (x, 240)], fill=BORDER, width=2)
        draw.polygon([(x-6, 235), (x+6, 235), (x, 240)], fill=BORDER)
        draw.polygon([(x-6, 205), (x+6, 205), (x, 200)], fill=BORDER)

    # ── 业务逻辑层 ──
    by1_l, by2_l = 240, 400
    draw.rectangle([LAYER_X1, by1_l, LAYER_X2, by2_l], outline=BORDER, width=2)
    draw.rectangle([LAYER_X1, by1_l, LAYER_X1+100, by2_l], fill=(230,230,230), outline=BORDER, width=2)
    draw.text((LAYER_X1+8, by1_l + (by2_l-by1_l)//2 - 10), "业务逻辑层", fill=FG, font=f_layer)
    boxes2 = [
        (160, 260, 310, 310, "Flask 路由\n控制器"),
        (350, 260, 500, 310, "问题分类器\n(QuestionClassifier)"),
        (540, 260, 690, 310, "问题解析器\n(QuestionParser)"),
        (730, 260, 860, 310, "答案搜索器\n(AnswerSearch)"),
        (160, 330, 500, 375, "Aho-Corasick 多模式实体识别"),
        (540, 330, 860, 375, "Cypher 查询语句生成 & 答案格式化"),
    ]
    for (bx1, by1, bx2, by2, text) in boxes2:
        lines = text.split("\n")
        draw_multiline_rect(draw, bx1, by1, bx2, by2, lines, f_comp)

    # ── 层间箭头 ──
    for x in [350, 500, 650]:
        draw.line([(x, 400), (x, 440)], fill=BORDER, width=2)
        draw.polygon([(x-6, 435), (x+6, 435), (x, 440)], fill=BORDER)
        draw.polygon([(x-6, 405), (x+6, 405), (x, 400)], fill=BORDER)

    # ── 数据访问层 ──
    dy1, dy2 = 440, 580
    draw.rectangle([LAYER_X1, dy1, LAYER_X2, dy2], outline=BORDER, width=2)
    draw.rectangle([LAYER_X1, dy1, LAYER_X1+100, dy2], fill=(230,230,230), outline=BORDER, width=2)
    draw.text((LAYER_X1+8, dy1 + (dy2-dy1)//2 - 10), "数据访问层", fill=FG, font=f_layer)
    boxes3 = [
        (160, 460, 360, 510, "py2neo\nNeo4j Python驱动"),
        (400, 460, 580, 510, "Neo4j 图数据库\n(v4.4)"),
        (620, 460, 800, 510, "知识图谱\n(医疗实体与关系)"),
        (160, 525, 480, 565, "Cypher 查询执行 / 图数据读取"),
        (500, 525, 800, 565, "medical2.json 原始数据"),
    ]
    for (bx1, by1, bx2, by2, text) in boxes3:
        lines = text.split("\n")
        draw_multiline_rect(draw, bx1, by1, bx2, by2, lines, f_comp)

    path = os.path.join(OUTPUT_DIR, "architecture_bw.png")
    img.save(path, dpi=(150, 150))
    print("OK architecture_bw.png")
    return path


# ═══════════════════════════════════════════════
# 图4.2 系统功能层次图
# ═══════════════════════════════════════════════
def create_function_hierarchy():
    W, H = 900, 500
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    f_title = get_font(22)
    f_node  = get_font(15)
    f_leaf  = get_font(13)

    title = "系统功能层次图"
    try:
        tw = f_title.getbbox(title)[2]
    except:
        tw, _ = draw.textsize(title, font=f_title)
    draw.text(((W - tw) / 2, 15), title, fill=FG, font=f_title)

    # 根节点
    RX1, RY1, RX2, RY2 = 330, 60, 570, 110
    draw_rect(draw, RX1, RY1, RX2, RY2, "医疗知识图谱问答系统", f_node)
    root_cx = (RX1 + RX2) // 2
    root_cy_bottom = RY2

    # 5个一级模块
    L1 = [
        (60,  170, 200, 220, "智能问答\n模块"),
        (220, 170, 360, 220, "知识图谱\n可视化模块"),
        (380, 170, 520, 220, "疾病百科\n模块"),
        (540, 170, 680, 220, "系统管理\n模块"),
        (700, 170, 840, 220, "数据管理\n模块"),
    ]

    # 横线
    line_y = 148
    draw.line([(root_cx, root_cy_bottom), (root_cx, line_y)], fill=BORDER, width=2)
    xs = [(b[0]+b[2])//2 for b in L1]
    draw.line([(xs[0], line_y), (xs[-1], line_y)], fill=BORDER, width=2)
    for x, box in zip(xs, L1):
        draw.line([(x, line_y), (x, box[1])], fill=BORDER, width=2)
        draw.polygon([(x-6, box[1]-10), (x+6, box[1]-10), (x, box[1])], fill=BORDER)
        lines = box[4].split("\n")
        draw_multiline_rect(draw, box[0], box[1], box[2], box[3], lines, f_node)

    # 二级功能（叶节点）
    L2 = {
        0: ["自然语言理解", "意图识别", "实体抽取", "Cypher查询生成", "自然语言回答"],
        1: ["力导向图展示", "节点搜索", "关系路径探索", "全局图谱浏览"],
        2: ["疾病列表浏览", "按字母筛选", "关键词搜索", "疾病详情展示"],
        3: ["系统配置管理", "日志记录"],
        4: ["知识图谱导入", "数据更新维护"],
    }

    leaf_h = 34
    for idx, box in enumerate(L1):
        px = (box[0] + box[2]) // 2
        py = box[3]
        children = L2[idx]
        # 计算布局
        total_w = len(children) * 120 + (len(children)-1) * 10
        start_x = px - total_w // 2
        cy1 = py + 40
        cy2 = cy1 + leaf_h

        line_y2 = py + 20
        draw.line([(px, py), (px, line_y2)], fill=BORDER, width=2)
        cxs = [start_x + i * 130 + 60 for i in range(len(children))]
        draw.line([(cxs[0], line_y2), (cxs[-1], line_y2)], fill=BORDER, width=2)

        for ci, (cx, ctext) in enumerate(zip(cxs, children)):
            lx1 = cx - 58
            lx2 = cx + 58
            draw.line([(cx, line_y2), (cx, cy1)], fill=BORDER, width=2)
            draw.polygon([(cx-5, cy1-8), (cx+5, cy1-8), (cx, cy1)], fill=BORDER)
            draw.rectangle([lx1, cy1, lx2, cy2], outline=BORDER, width=1)
            try:
                tw2 = f_leaf.getbbox(ctext)[2]
            except:
                tw2, _ = draw.textsize(ctext, font=f_leaf)
            draw.text((cx - tw2//2, cy1 + (leaf_h-16)//2), ctext, fill=FG, font=f_leaf)

    path = os.path.join(OUTPUT_DIR, "function_hierarchy_bw.png")
    img.save(path, dpi=(150, 150))
    print("OK function_hierarchy_bw.png")
    return path


# ═══════════════════════════════════════════════
# 图4.5 系统整体界面结构图（页面层级）
# ═══════════════════════════════════════════════
def create_ui_structure():
    W, H = 860, 480
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    f_title = get_font(22)
    f_page  = get_font(15)
    f_sub   = get_font(13)

    title = "系统整体界面结构图"
    try:
        tw = f_title.getbbox(title)[2]
    except:
        tw, _ = draw.textsize(title, font=f_title)
    draw.text(((W - tw) / 2, 15), title, fill=FG, font=f_title)

    # 根节点：首页
    r1, r2, r3, r4 = 320, 60, 540, 110
    draw_rect(draw, r1, r2, r3, r4, "系统首页 /", f_page)
    root_cx = (r1 + r3) // 2

    # 一级页面
    pages1 = [
        (60,  190, 230, 240, "问答结果页\n/answer"),
        (270, 190, 440, 240, "知识图谱浏览页\n/graph"),
        (480, 190, 650, 240, "疾病列表页\n/diseases"),
        (690, 190, 830, 240, "统计信息页\n/stats"),
    ]
    line_y = 158
    draw.line([(root_cx, r4), (root_cx, line_y)], fill=BORDER, width=2)
    pxs = [(b[0]+b[2])//2 for b in pages1]
    draw.line([(pxs[0], line_y), (pxs[-1], line_y)], fill=BORDER, width=2)
    for px, box in zip(pxs, pages1):
        draw.line([(px, line_y), (px, box[1])], fill=BORDER, width=2)
        draw.polygon([(px-6, box[1]-10), (px+6, box[1]-10), (px, box[1])], fill=BORDER)
        draw_multiline_rect(draw, box[0], box[1], box[2], box[3], box[4].split("\n"), f_page)

    # 二级页面
    subs = {
        0: ["问题输入框\n自动补全", "分类器结果\n展示区域", "答案文本\n渲染区"],
        2: ["按字母索引\n筛选", "关键词搜索\n输入框", "疾病详情页\n/disease/<id>"],
    }

    for idx, box in enumerate(pages1):
        if idx not in subs:
            continue
        px2 = (box[0] + box[2]) // 2
        py2 = box[3]
        children2 = subs[idx]
        total_w2 = len(children2) * 130
        sx = px2 - total_w2 // 2
        cy1 = py2 + 45
        cy2 = cy1 + 50
        ly2 = py2 + 22
        draw.line([(px2, py2), (px2, ly2)], fill=BORDER, width=2)
        cxs2 = [sx + i * 130 + 65 for i in range(len(children2))]
        draw.line([(cxs2[0], ly2), (cxs2[-1], ly2)], fill=BORDER, width=2)
        for cx2, ctext2 in zip(cxs2, children2):
            draw.line([(cx2, ly2), (cx2, cy1)], fill=BORDER, width=2)
            draw.polygon([(cx2-5, cy1-8), (cx2+5, cy1-8), (cx2, cy1)], fill=BORDER)
            lines2 = ctext2.split("\n")
            draw_multiline_rect(draw, cx2-62, cy1, cx2+62, cy2, lines2, f_sub)

    # 注释
    note = "注：虚线框表示弹出/局部组件，实线框表示独立页面"
    draw.text((30, H-30), note, fill=(100,100,100), font=get_font(12))

    path = os.path.join(OUTPUT_DIR, "ui_structure_bw.png")
    img.save(path, dpi=(150, 150))
    print("OK ui_structure_bw.png")
    return path


if __name__ == "__main__":
    a = create_architecture()
    b = create_function_hierarchy()
    c = create_ui_structure()
    print("\nDone!")
    print(f"  {a}")
    print(f"  {b}")
    print(f"  {c}")
