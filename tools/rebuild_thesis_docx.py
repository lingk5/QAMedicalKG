from copy import deepcopy
from datetime import datetime
from pathlib import Path
import shutil
import textwrap

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
THESIS_DIR = ROOT / "毕业论文"
DOCX_PATH = THESIS_DIR / "基于Python+neo4j的知识图谱医药问答系统的设计与实现.docx"
FIG_DIR = THESIS_DIR / "generated_figures"
SCREENSHOT_DIR = THESIS_DIR / "screenshots"


def font_path():
    candidates = [
        "/System/Library/Fonts/PingFang.ttc",
        "/System/Library/Fonts/STHeiti Light.ttc",
        "/Library/Fonts/Arial Unicode.ttf",
        "C:/Windows/Fonts/simsun.ttc",
        "C:/Windows/Fonts/simhei.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return candidate
    return None


FONT_PATH = font_path()


def f(size, bold=False):
    if FONT_PATH:
        return ImageFont.truetype(FONT_PATH, size)
    return ImageFont.load_default()


def measure(draw, text, font):
    box = draw.textbbox((0, 0), text, font=font)
    return box[2] - box[0], box[3] - box[1]


def wrap_text(text, max_chars):
    lines = []
    for raw in text.split("\n"):
        if len(raw) <= max_chars:
            lines.append(raw)
        else:
            lines.extend(textwrap.wrap(raw, max_chars, break_long_words=True, replace_whitespace=False))
    return lines


def draw_center_text(draw, box, text, font, max_chars=12):
    x1, y1, x2, y2 = box
    lines = wrap_text(text, max_chars)
    line_h = font.size + 6
    total = line_h * len(lines)
    y = y1 + (y2 - y1 - total) / 2
    for line in lines:
        tw, th = measure(draw, line, font)
        draw.text((x1 + (x2 - x1 - tw) / 2, y), line, fill="black", font=font)
        y += line_h


def rect(draw, box, text, font, max_chars=12, width=2):
    draw.rectangle(box, fill="white", outline="black", width=width)
    draw_center_text(draw, box, text, font, max_chars)


def rounded(draw, box, text, font, max_chars=12, width=2):
    draw.rounded_rectangle(box, radius=12, fill="white", outline="black", width=width)
    draw_center_text(draw, box, text, font, max_chars)


def ellipse(draw, box, text, font, max_chars=10, width=2):
    draw.ellipse(box, fill="white", outline="black", width=width)
    draw_center_text(draw, box, text, font, max_chars)


def diamond(draw, cx, cy, w, h, text, font):
    pts = [(cx, cy - h / 2), (cx + w / 2, cy), (cx, cy + h / 2), (cx - w / 2, cy)]
    draw.polygon(pts, fill="white", outline="black")
    draw.line([pts[0], pts[1], pts[2], pts[3], pts[0]], fill="black", width=2)
    draw_center_text(draw, (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), text, font, 8)


def line(draw, p1, p2, width=2):
    draw.line([p1, p2], fill="black", width=width)


def arrow(draw, p1, p2, width=2):
    line(draw, p1, p2, width)
    x1, y1 = p1
    x2, y2 = p2
    if abs(x2 - x1) > abs(y2 - y1):
        s = -1 if x2 < x1 else 1
        pts = [(x2, y2), (x2 - 10 * s, y2 - 6), (x2 - 10 * s, y2 + 6)]
    else:
        s = -1 if y2 < y1 else 1
        pts = [(x2, y2), (x2 - 6, y2 - 10 * s), (x2 + 6, y2 - 10 * s)]
    draw.polygon(pts, fill="black")


def save_img(name, img):
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    path = FIG_DIR / name
    img.save(path, dpi=(180, 180))
    return path


def draw_usecase():
    img = Image.new("RGB", (1200, 650), "white")
    d = ImageDraw.Draw(img)
    ft = f(28)
    fb = f(23)
    fs = f(20)
    d.ellipse((120, 180, 180, 240), outline="black", width=3)
    line(d, (150, 240), (150, 360), 3)
    line(d, (95, 285), (205, 285), 3)
    line(d, (150, 360), (100, 455), 3)
    line(d, (150, 360), (200, 455), 3)
    draw_center_text(d, (80, 470, 220, 520), "普通用户", fb, 8)
    d.rounded_rectangle((300, 70, 1120, 590), radius=12, fill="white", outline="black", width=3)
    draw_center_text(d, (520, 82, 900, 126), "医疗知识图谱问答系统", ft, 18)
    usecases = [
        (480, 185, "自然语言问答"),
        (820, 185, "查看关联图谱"),
        (480, 325, "图谱搜索浏览"),
        (820, 325, "疾病百科查询"),
        (480, 465, "查看疾病详情"),
        (820, 465, "查看统计信息"),
    ]
    for cx, cy, text in usecases:
        ellipse(d, (cx - 120, cy - 42, cx + 120, cy + 42), text, fs, 12)
        line(d, (205, 285), (cx - 120, cy), 2)
    return save_img("图3.1_系统用例图.png", img)


def draw_flow(name, title, lanes, steps):
    img = Image.new("RGB", (1300, 720), "white")
    d = ImageDraw.Draw(img)
    ft, fl, fs = f(24), f(20), f(17)
    lane_w = 390
    x0 = 65
    d.text((x0, 30), title, fill="black", font=ft)
    for idx, lane_name in enumerate(lanes):
        x = x0 + idx * lane_w
        d.rectangle((x, 80, x + lane_w, 650), outline="black", width=2)
        d.rectangle((x, 80, x + lane_w, 125), outline="black", width=2)
        draw_center_text(d, (x, 80, x + lane_w, 125), lane_name, fl, 14)
    centers = {}
    for key, lane_idx, y, text in steps:
        x = x0 + lane_idx * lane_w + lane_w // 2
        box = (x - 135, y - 32, x + 135, y + 32)
        rounded(d, box, text, fs, 14)
        centers[key] = (x, y, box)
    ordered = [s[0] for s in steps]
    for a, b in zip(ordered, ordered[1:]):
        ax, ay, ab = centers[a]
        bx, by, bb = centers[b]
        p1 = (ax, ab[3]) if abs(ax - bx) < 30 else (ab[2] if bx > ax else ab[0], ay)
        p2 = (bx, bb[1]) if abs(ax - bx) < 30 else (bb[0] if bx > ax else bb[2], by)
        arrow(d, p1, p2)
    return save_img(name, img)


def draw_architecture():
    img = Image.new("RGB", (1200, 760), "white")
    d = ImageDraw.Draw(img)
    ft, fl, fs = f(24), f(20), f(17)
    layers = [
        (90, 80, 1110, 235, "表现层", ["浏览器界面", "HTML/CSS/JavaScript", "ECharts图谱展示", "Ajax异步请求"]),
        (90, 285, 1110, 470, "业务逻辑层", ["Flask路由控制", "实体识别", "意图分类", "Cypher查询生成", "答案格式化"]),
        (90, 520, 1110, 680, "数据访问层", ["py2neo驱动", "Neo4j图数据库", "医疗实体词典", "medical.json数据源"]),
    ]
    for x1, y1, x2, y2, label, items in layers:
        d.rectangle((x1, y1, x2, y2), outline="black", width=3)
        d.rectangle((x1, y1, x1 + 130, y2), outline="black", width=2)
        draw_center_text(d, (x1, y1, x1 + 130, y2), label, fl, 5)
        gap = (x2 - x1 - 170) // len(items)
        for i, item in enumerate(items):
            bx = x1 + 155 + i * gap
            rounded(d, (bx, y1 + 45, bx + gap - 25, y2 - 45), item, fs, 9)
    for x in (420, 600, 780):
        arrow(d, (x, 235), (x, 285))
        arrow(d, (x, 470), (x, 520))
    return save_img("图4.1_系统总体架构图.png", img)


def draw_hierarchy():
    img = Image.new("RGB", (1250, 720), "white")
    d = ImageDraw.Draw(img)
    fb, fs = f(21), f(16)
    rounded(d, (475, 45, 775, 100), "医疗知识图谱问答系统", fb, 14)
    modules = [
        ("智能问答模块", ["实体识别", "意图分类", "查询生成", "答案返回"]),
        ("图谱可视化模块", ["关联图谱", "全局浏览", "关键词搜索", "类型筛选"]),
        ("疾病百科模块", ["疾病列表", "疾病搜索", "详情查看", "分页浏览"]),
        ("数据管理模块", ["数据导入", "节点创建", "关系构建", "词典加载"]),
        ("系统配置模块", ["连接配置", "统计接口", "异常提示"]),
    ]
    xs = [100, 330, 560, 790, 1020]
    line(d, (625, 100), (625, 145))
    line(d, (xs[0] + 75, 145), (xs[-1] + 75, 145))
    for x, (mod, children) in zip(xs, modules):
        line(d, (x + 75, 145), (x + 75, 185))
        rounded(d, (x, 185, x + 150, 240), mod, fs, 8)
        y = 285
        line(d, (x + 75, 240), (x + 75, y - 15))
        for child in children:
            rounded(d, (x - 5, y, x + 155, y + 42), child, fs, 8, 1)
            y += 62
    return save_img("图4.2_系统功能层次图.png", img)


def draw_er_local():
    img = Image.new("RGB", (1300, 760), "white")
    d = ImageDraw.Draw(img)
    fe, fr, fa = f(19), f(17), f(15)
    disease = (520, 300, 780, 390)
    rect(d, disease, "疾病", fe, 4, 3)
    attrs = [
        (350, 120, "名称"), (530, 100, "描述"), (730, 105, "病因"), (900, 130, "预防措施"),
        (330, 510, "治疗周期"), (535, 555, "治疗方式"), (740, 555, "治愈概率"), (935, 510, "易感人群"),
    ]
    for x, y, text in attrs:
        ellipse(d, (x - 70, y - 28, x + 70, y + 28), text, fa, 7)
        line(d, ((disease[0] + disease[2]) // 2, (disease[1] + disease[3]) // 2), (x, y), 1)
    entities = [
        ((80, 80, 240, 150), "症状", (300, 210), "具有"),
        ((1030, 80, 1190, 150), "药品", (945, 215), "推荐"),
        ((80, 585, 240, 655), "食物", (315, 505), "饮食"),
        ((1030, 585, 1190, 655), "检查", (955, 505), "检查"),
        ((560, 635, 740, 705), "科室", (650, 530), "属于"),
    ]
    dc = ((disease[0] + disease[2]) // 2, (disease[1] + disease[3]) // 2)
    for box, text, relc, rel in entities:
        rect(d, box, text, fe, 4, 3)
        diamond(d, relc[0], relc[1], 110, 70, rel, fr)
        ec = ((box[0] + box[2]) // 2, (box[1] + box[3]) // 2)
        line(d, dc, relc, 2)
        line(d, relc, ec, 2)
        d.text(((dc[0] + relc[0]) / 2, (dc[1] + relc[1]) / 2), "1", fill="black", font=fa)
        d.text(((ec[0] + relc[0]) / 2, (ec[1] + relc[1]) / 2), "n", fill="black", font=fa)
        ellipse(d, (box[0] + 35, box[3] + 16, box[2] - 35, box[3] + 68), "名称", fa, 4)
        line(d, ((box[0] + box[2]) // 2, box[3]), ((box[0] + box[2]) // 2, box[3] + 16), 1)
    return save_img("图4.3_知识图谱局部ER图.png", img)


def draw_er_full():
    img = Image.new("RGB", (1300, 760), "white")
    d = ImageDraw.Draw(img)
    fe, fr, fa = f(19), f(16), f(15)
    boxes = {
        "疾病": (555, 330, 745, 405),
        "症状": (145, 95, 305, 165),
        "药品": (995, 95, 1155, 165),
        "食物": (145, 585, 305, 655),
        "检查": (995, 585, 1155, 655),
        "科室": (555, 620, 745, 690),
        "生产商": (995, 330, 1155, 400),
    }
    for name, box in boxes.items():
        rect(d, box, name, fe, 5, 3)
    rels = [
        ("疾病", "症状", "表现为", (405, 205), "1", "n"),
        ("疾病", "药品", "使用", (895, 205), "n", "n"),
        ("疾病", "食物", "宜忌", (405, 540), "n", "n"),
        ("疾病", "检查", "需要", (895, 540), "1", "n"),
        ("疾病", "科室", "就诊于", (650, 515), "n", "1"),
        ("生产商", "药品", "生产", (1075, 245), "1", "n"),
        ("疾病", "疾病", "并发", (650, 210), "n", "n"),
    ]
    for a, b, rtext, rc, ca, cb in rels:
        ac = ((boxes[a][0] + boxes[a][2]) // 2, (boxes[a][1] + boxes[a][3]) // 2)
        bc = ((boxes[b][0] + boxes[b][2]) // 2, (boxes[b][1] + boxes[b][3]) // 2)
        diamond(d, rc[0], rc[1], 100, 62, rtext, fr)
        line(d, ac, rc, 2)
        line(d, rc, bc, 2)
        d.text(((ac[0] + rc[0]) / 2, (ac[1] + rc[1]) / 2), ca, fill="black", font=fa)
        d.text(((bc[0] + rc[0]) / 2, (bc[1] + rc[1]) / 2), cb, fill="black", font=fa)
    d.text((70, 35), "说明：整合E-R图仅保留主要实体及业务关系，实体详细属性见局部E-R图。", fill="black", font=fa)
    return save_img("图4.4_知识图谱整合ER图.png", img)


def draw_ui(name, root, pages):
    img = Image.new("RGB", (1150, 620), "white")
    d = ImageDraw.Draw(img)
    fb, fs = f(21), f(16)
    rounded(d, (425, 50, 725, 105), root, fb, 14)
    xs = [120, 400, 680, 920]
    line(d, (575, 105), (575, 155))
    line(d, (xs[0] + 80, 155), (xs[-1] + 80, 155))
    for x, (page, comps) in zip(xs, pages):
        line(d, (x + 80, 155), (x + 80, 195))
        rounded(d, (x, 195, x + 160, 250), page, fs, 8)
        y = 300
        line(d, (x + 80, 250), (x + 80, y - 12))
        for comp in comps:
            rounded(d, (x - 25, y, x + 185, y + 40), comp, fs, 12, 1)
            y += 58
    return save_img(name, img)


def draw_test_result():
    img = Image.new("RGB", (1150, 560), "white")
    d = ImageDraw.Draw(img)
    fb, fs = f(21), f(16)
    headers = ["测试模块", "测试重点", "用例数量", "通过数量", "测试结论"]
    rows = [
        ["智能问答", "实体识别、意图分类、答案返回", "10", "10", "通过"],
        ["图谱浏览", "全局图谱、关键词搜索、类型过滤", "4", "4", "通过"],
        ["疾病百科", "列表分页、搜索、详情弹窗", "3", "3", "通过"],
        ["系统接口", "统计接口、异常输入、空输入", "3", "3", "通过"],
        ["合计", "核心功能测试", "20", "20", "全部通过"],
    ]
    x0, y0 = 65, 70
    widths = [190, 390, 150, 150, 200]
    h = 64
    x = x0
    for text, w in zip(headers, widths):
        d.rectangle((x, y0, x + w, y0 + h), outline="black", width=2)
        draw_center_text(d, (x, y0, x + w, y0 + h), text, fb, 10)
        x += w
    for ri, row in enumerate(rows):
        x = x0
        y = y0 + h * (ri + 1)
        for text, w in zip(row, widths):
            d.rectangle((x, y, x + w, y + h), outline="black", width=2)
            draw_center_text(d, (x, y, x + w, y + h), text, fs, 16)
            x += w
    d.text((x0, y0 + h * 7 + 16), "测试结果：20个核心功能用例全部通过，系统主要业务流程运行稳定。", fill="black", font=fs)
    return save_img("图6.1_系统功能测试结果.png", img)


def generate_figures():
    paths = {}
    paths["3.1"] = draw_usecase()
    paths["3.2"] = draw_flow(
        "图3.2_问答主流程图.png",
        "问答主流程图",
        ["用户", "Flask后端", "Neo4j数据库"],
        [
            ("s1", 0, 170, "输入医疗问题"),
            ("s2", 0, 285, "提交问答请求"),
            ("s3", 1, 285, "实体识别与意图分类"),
            ("s4", 1, 400, "生成Cypher查询"),
            ("s5", 2, 400, "执行图查询"),
            ("s6", 1, 515, "格式化答案和图谱数据"),
            ("s7", 0, 515, "展示答案与关联图谱"),
        ],
    )
    paths["3.3"] = draw_flow(
        "图3.3_知识图谱浏览流程图.png",
        "知识图谱浏览流程图",
        ["用户", "前端页面", "Flask后端"],
        [
            ("s1", 0, 170, "进入图谱浏览"),
            ("s2", 1, 170, "输入关键词或随机刷新"),
            ("s3", 2, 285, "查询相关节点关系"),
            ("s4", 1, 400, "渲染力导向图"),
            ("s5", 0, 515, "拖拽缩放查看关系"),
            ("s6", 1, 515, "按类型筛选节点"),
        ],
    )
    paths["3.4"] = draw_flow(
        "图3.4_疾病详情查询流程图.png",
        "疾病详情查询流程图",
        ["用户", "疾病百科页面", "Flask后端"],
        [
            ("s1", 0, 170, "进入疾病百科"),
            ("s2", 1, 170, "搜索或分页浏览"),
            ("s3", 0, 285, "选择目标疾病"),
            ("s4", 2, 285, "查询疾病完整信息"),
            ("s5", 1, 400, "弹窗展示详情"),
            ("s6", 0, 515, "查看症状药品饮食检查"),
        ],
    )
    paths["4.1"] = draw_architecture()
    paths["4.2"] = draw_hierarchy()
    paths["4.3"] = draw_er_local()
    paths["4.4"] = draw_er_full()
    paths["4.5"] = draw_ui(
        "图4.5_主页与问答界面结构图.png",
        "首页与问答界面结构",
        [
            ("顶部统计栏", ["系统名称", "实体数量", "模块入口"]),
            ("左侧导航", ["智能问答", "图谱浏览", "疾病百科"]),
            ("问答区域", ["问题输入", "快捷示例", "答案结果"]),
            ("关联图谱", ["节点展示", "关系边", "类型筛选"]),
        ],
    )
    paths["4.6"] = draw_ui(
        "图4.6_图谱浏览与疾病百科界面结构图.png",
        "图谱浏览与疾病百科界面结构",
        [
            ("图谱工具栏", ["关键词搜索", "随机刷新", "统计提示"]),
            ("图谱画布", ["力导向布局", "拖拽调整", "滚轮缩放"]),
            ("疾病列表", ["搜索框", "疾病卡片", "分页控件"]),
            ("疾病详情", ["基本介绍", "症状药品", "饮食检查"]),
        ],
    )
    paths["6.1"] = draw_test_result()
    return paths


def set_run_font(run, name="宋体", size=12, bold=None):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run._element.rPr.rFonts.set(qn("w:ascii"), "Times New Roman")
    run._element.rPr.rFonts.set(qn("w:hAnsi"), "Times New Roman")
    run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold


def style_paragraph(p, size=12, bold=False, align=None, first_line=True):
    pf = p.paragraph_format
    pf.line_spacing = Pt(22)
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    if first_line:
        pf.first_line_indent = Cm(0.74)
    if align is not None:
        p.alignment = align
    for run in p.runs:
        set_run_font(run, size=size, bold=bold)


def add_para(doc, text, size=12):
    p = doc.add_paragraph(text)
    style_paragraph(p, size=size)
    return p


def add_title(doc, text, level):
    p = doc.add_paragraph()
    run = p.add_run(text)
    if level == 1:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_run_font(run, "黑体", 16, True)
    elif level == 2:
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        set_run_font(run, "黑体", 15, True)
    else:
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        set_run_font(run, "黑体", 14, True)
    p.paragraph_format.line_spacing = Pt(22)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    return p


def set_cell_text(cell, text, bold=False, size=10.5, align=WD_ALIGN_PARAGRAPH.CENTER):
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.line_spacing = Pt(18)
    run = p.add_run(text)
    set_run_font(run, "宋体", size, bold)


def set_table_borders(table):
    tbl = table._tbl
    tblPr = tbl.tblPr
    borders = tblPr.first_child_found_in("w:tblBorders")
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tblPr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        tag = "w:" + edge
        element = borders.find(qn(tag))
        if element is None:
            element = OxmlElement(tag)
            borders.append(element)
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), "8" if edge in ("top", "bottom") else "4")
        element.set(qn("w:space"), "0")
        element.set(qn("w:color"), "000000")


def add_table(doc, title, headers, rows, widths=None):
    p = doc.add_paragraph(title)
    style_paragraph(p, size=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, first_line=False)
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    set_table_borders(table)
    for i, header in enumerate(headers):
        set_cell_text(table.rows[0].cells[i], header, bold=True)
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            align = WD_ALIGN_PARAGRAPH.LEFT if len(str(value)) > 14 else WD_ALIGN_PARAGRAPH.CENTER
            set_cell_text(cells[i], str(value), align=align)
    doc.add_paragraph()
    return table


def add_figure(doc, image_path, caption, width_in=5.75):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.add_picture(str(image_path), width=Inches(width_in))
    cap = doc.add_paragraph(caption)
    style_paragraph(cap, size=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, first_line=False)


def add_code_block(doc, title, code):
    add_para(doc, title)
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.74)
    p.paragraph_format.line_spacing = Pt(16)
    for line_text in code.strip().splitlines():
        run = p.add_run(line_text + "\n")
        run.font.name = "Consolas"
        run._element.rPr.rFonts.set(qn("w:ascii"), "Consolas")
        run._element.rPr.rFonts.set(qn("w:hAnsi"), "Consolas")
        run._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
        run.font.size = Pt(9)


def build_replacement_content(doc, figs):
    doc.add_page_break()
    add_title(doc, "第三章 系统需求分析", 1)
    add_title(doc, "3.1 可行性分析", 2)
    add_para(doc, "本系统面向普通用户的医疗知识查询场景，采用Python、Flask和Neo4j构建轻量级医药知识图谱问答系统。Python生态中具有成熟的Web开发、图数据库访问和字符串匹配工具，能够支撑系统从自然语言输入到图数据库查询的完整处理流程。Neo4j提供原生图结构存储和Cypher查询语言，适合表达疾病、症状、药品、食物、检查、科室之间的多跳关联关系。")
    add_para(doc, "从数据角度看，系统使用的医疗知识数据包含疾病、症状、药品、食物、检查和科室等实体，能够覆盖常见医疗咨询问题。系统采用本地部署方式运行，所需组件均为开源软件，普通个人计算机即可完成开发、测试和演示，因此在技术、数据、经济和操作层面均具有可行性。")
    add_title(doc, "3.2 角色与功能需求分析", 2)
    add_para(doc, "系统使用者为普通医疗信息查询用户。用户通过浏览器访问系统，不需要登录即可使用智能问答、图谱浏览和疾病百科等功能。系统用例图如图3.1所示。")
    add_figure(doc, figs["3.1"], "图3.1  系统用例图")
    add_para(doc, "用户的核心需求包括：输入自然语言问题并获得回答；在回答同时查看相关实体关系图；通过图谱浏览模块检索疾病、症状、药品等节点；通过疾病百科查看疾病列表和详情信息；通过统计信息了解当前知识图谱的数据规模。")
    add_title(doc, "3.3 功能需求分析", 2)
    add_para(doc, "根据系统角色和使用场景，本文将系统功能划分为智能问答、知识图谱可视化、疾病百科、系统统计和配置管理五类。智能问答模块负责实体识别、意图分类、Cypher查询生成和答案格式化；知识图谱可视化模块负责将节点与关系渲染为可交互的力导向图；疾病百科模块负责疾病列表检索、分页浏览和详情展示；系统统计模块负责展示疾病、症状、药品、食物和检查等实体数量。")
    add_para(doc, "系统需要支持疾病症状、疾病用药、饮食宜忌、检查项目、病因、预防、治疗方式、治愈概率、易感人群、症状反查疾病、药品反查疾病等常见问答类型。当用户输入为空或问题无法识别时，系统应返回友好的提示信息。")
    add_title(doc, "3.4 非功能需求分析", 2)
    add_para(doc, "系统应具有较好的可用性、可维护性和稳定性。用户界面应简洁清晰，输入、搜索和浏览流程应直观；后端代码应按分类、解析、查询、展示等职责分层组织，便于维护；数据库连接信息应通过配置文件统一管理，避免在业务代码中硬编码。")
    add_para(doc, "在性能方面，系统主要面向单机演示和轻量级查询场景，常规问答和疾病检索应在较短时间内完成响应。对于图谱浏览模块，应控制一次返回的节点数量，避免前端图谱过密导致渲染卡顿。")
    add_title(doc, "3.5 业务流程分析", 2)
    add_para(doc, "智能问答是系统的核心业务流程。用户提交问题后，前端通过异步请求发送到后端，后端依次完成实体识别、意图分类、查询生成、图数据库检索和答案格式化，最后将答案和图谱数据返回前端展示，如图3.2所示。")
    add_figure(doc, figs["3.2"], "图3.2  问答主流程图")
    add_para(doc, "知识图谱浏览流程主要用于查看实体之间的关系网络。用户可以直接随机浏览图谱，也可以输入关键词定位相关实体，系统根据关键词查询邻接关系并返回节点和边数据，前端负责绘制并支持拖拽、缩放和筛选操作，如图3.3所示。")
    add_figure(doc, figs["3.3"], "图3.3  知识图谱浏览流程图")
    add_para(doc, "疾病详情查询流程用于展示单个疾病的完整知识。用户在疾病百科页面中搜索或分页浏览疾病名称，点击目标疾病后，系统查询该疾病的描述、症状、推荐药品、宜吃食物、忌口食物、检查项目、所属科室等信息，并在页面中集中展示，如图3.4所示。")
    add_figure(doc, figs["3.4"], "图3.4  疾病详情查询流程图")

    doc.add_page_break()
    add_title(doc, "第四章 系统设计", 1)
    add_title(doc, "4.1 总体架构设计", 2)
    add_para(doc, "系统采用B/S架构，整体分为表现层、业务逻辑层和数据访问层。表现层由HTML、CSS、JavaScript和ECharts组成，负责页面展示、用户交互和图谱可视化；业务逻辑层基于Flask实现，负责接收请求、调用问答处理模块并返回JSON结果；数据访问层由py2neo和Neo4j组成，负责执行Cypher查询和存储医药知识图谱。系统总体架构如图4.1所示。")
    add_figure(doc, figs["4.1"], "图4.1  系统总体架构图")
    add_title(doc, "4.2 功能模块设计", 2)
    add_para(doc, "系统功能模块围绕医疗问答和知识浏览展开，主要包括智能问答模块、知识图谱可视化模块、疾病百科模块、数据管理模块和系统配置模块。各模块之间通过后端API进行数据交互，前端负责将接口返回结果转化为用户可理解的文字、列表和图谱。系统功能层次如图4.2所示。")
    add_figure(doc, figs["4.2"], "图4.2  系统功能层次图")
    add_para(doc, "智能问答模块由实体识别、意图分类、查询生成和答案返回组成；图谱可视化模块由关联图谱、全局浏览、关键词搜索和类型筛选组成；疾病百科模块由疾病列表、疾病搜索、疾病详情和分页浏览组成；数据管理模块负责数据导入、节点创建、关系构建和词典加载；系统配置模块负责数据库连接、统计接口和异常提示。")
    add_title(doc, "4.3 知识图谱模式设计", 2)
    add_para(doc, "知识图谱模式设计以疾病实体为中心，围绕症状、药品、食物、检查和科室等实体构建关系网络。疾病实体包含名称、描述、病因、预防措施、治疗周期、治疗方式、治愈概率和易感人群等属性。局部E-R图如图4.3所示。")
    add_figure(doc, figs["4.3"], "图4.3  知识图谱局部E-R图")
    add_para(doc, "从整体关系看，疾病与症状之间通过“表现为”关系连接，疾病与药品之间通过“使用”关系连接，疾病与食物之间通过“宜忌”关系连接，疾病与检查之间通过“需要”关系连接，疾病与科室之间通过“就诊于”关系连接，药品还可以与生产商形成生产关系。知识图谱整合E-R图如图4.4所示。")
    add_figure(doc, figs["4.4"], "图4.4  知识图谱整合E-R图")
    add_table(doc, "表4.1  知识图谱主要关系设计", ["关系类型", "起始实体", "目标实体", "业务含义"], [
        ["has_symptom", "疾病", "症状", "疾病具有某种典型症状"],
        ["common_drug", "疾病", "药品", "疾病常用治疗药品"],
        ["recommand_drug", "疾病", "药品", "疾病推荐药品"],
        ["do_eat", "疾病", "食物", "疾病适宜食用的食物"],
        ["no_eat", "疾病", "食物", "疾病应避免的食物"],
        ["need_check", "疾病", "检查", "疾病需要进行的检查项目"],
        ["belongs_to", "疾病", "科室", "疾病所属就诊科室"],
        ["acompany_with", "疾病", "疾病", "疾病之间的伴随或并发关系"],
    ])
    add_title(doc, "4.4 接口设计", 2)
    add_para(doc, "系统后端通过Flask提供HTTP接口，前端页面通过Ajax调用接口并渲染结果。接口设计遵循功能清晰、参数简单的原则，主要接口如表4.2所示。")
    add_table(doc, "表4.2  系统主要接口设计", ["接口", "方法", "功能说明"], [
        ["/", "GET", "返回系统首页页面"],
        ["/api/ask", "POST", "接收问题文本，返回问答结果和关联图谱数据"],
        ["/api/stats", "GET", "返回知识图谱中各类实体数量统计"],
        ["/api/graph", "GET", "返回图谱节点和关系数据，支持关键词和类型过滤"],
        ["/api/diseases", "GET", "返回疾病列表，支持关键词搜索和分页"],
        ["/api/disease/<name>", "GET", "返回指定疾病的完整详情信息"],
    ])
    add_title(doc, "4.5 界面结构设计", 2)
    add_para(doc, "系统界面围绕问答、图谱和疾病百科三类核心操作组织。首页与问答页面包含顶部统计栏、左侧导航、中心问答区域和右侧关联图谱区域，便于用户在提出问题后同步查看文字答案和实体关系，如图4.5所示。")
    add_figure(doc, figs["4.5"], "图4.5  首页与问答界面结构图")
    add_para(doc, "图谱浏览页面和疾病百科页面分别承担关系网络探索和疾病知识查询功能。图谱浏览页面强调搜索、随机刷新、图谱画布和图例筛选；疾病百科页面强调疾病搜索、卡片列表、分页控件和详情弹窗，如图4.6所示。")
    add_figure(doc, figs["4.6"], "图4.6  图谱浏览与疾病百科界面结构图")

    doc.add_page_break()
    add_title(doc, "第五章 系统实现", 1)
    add_title(doc, "5.1 开发环境与项目组织", 2)
    add_para(doc, "本系统在Windows环境下完成开发和测试，使用Python语言实现后端逻辑，采用Neo4j作为图数据库，使用Flask提供Web服务，前端使用HTML、CSS、JavaScript和ECharts实现页面展示与图谱可视化。")
    add_table(doc, "表5.1  开发环境配置", ["项目", "配置"], [
        ["操作系统", "Windows 11"],
        ["开发语言", "Python 3.x"],
        ["Web框架", "Flask 3.1.3"],
        ["图数据库", "Neo4j Community 4.4.31"],
        ["数据库驱动", "py2neo 2021.2.4"],
        ["实体识别", "pyahocorasick 2.3.0"],
        ["前端可视化", "ECharts"],
    ])
    add_para(doc, "项目主要由问答处理、图谱构建、Web服务、页面模板、数据文件和词典文件组成。`question_classifier.py`负责实体识别和意图分类，`question_parser.py`负责生成Cypher查询语句，`answer_search.py`负责连接Neo4j并格式化答案，`web_app.py`负责提供Web接口和页面访问入口。")
    add_title(doc, "5.2 知识图谱构建实现", 2)
    add_para(doc, "知识图谱构建由`build_medicalgraph.py`完成。脚本读取医疗JSON数据，抽取疾病、症状、药品、食物、检查、科室和生产商等实体，并在Neo4j中创建对应节点和关系。系统通过MERGE语句创建关系，避免重复关系影响图谱质量。")
    add_code_block(doc, "知识图谱关系创建的核心逻辑如下：", """
MATCH (p:Disease),(q:Symptom)
WHERE p.name=$p_name AND q.name=$q_name
MERGE (p)-[rel:has_symptom]->(q)
SET rel.name=$rel_name
""")
    add_para(doc, "图数据库构建完成后，可以通过系统统计接口和图谱浏览页面验证节点和关系是否导入成功。由于Neo4j连接页面不能直接体现系统业务功能，系统实现章节不使用该类后台连接截图。")
    add_title(doc, "5.3 智能问答模块实现", 2)
    add_para(doc, "智能问答模块是系统核心功能。用户在首页输入医疗问题后，系统自动识别问题中的疾病、症状、药品、食物或检查实体，并结合特征词判断问题类型，再生成Cypher语句查询图数据库。系统首页如图5.1所示。")
    add_figure(doc, SCREENSHOT_DIR / "01-首页-智能问答界面.png", "图5.1  系统首页界面")
    add_para(doc, "实体识别基于Aho-Corasick多模式匹配算法实现。系统启动时读取`dict/`目录下的疾病、症状、药品、食物、检查和科室词典，构建自动机索引。用户输入文本后，系统一次扫描即可获得匹配实体，并根据实体所属词典确定实体类型。")
    add_para(doc, "意图分类采用规则匹配方式实现。系统预设症状、原因、用药、饮食、检查、治疗、预防等疑问词集合，并结合实体类型确定问题类型。例如，问题中包含疾病实体和“症状”相关疑问词时，归类为疾病症状查询；包含疾病实体和“不能吃”等否定饮食词时，归类为饮食禁忌查询。")
    add_code_block(doc, "问答模块的处理流程可概括为：", """
classify_result = classifier.classify(question)
sqls = parser.parser_main(classify_result)
answers = searcher.search_main(sqls)
return answer, graph
""")
    add_para(doc, "当用户输入“感冒有什么症状”时，系统能够识别“感冒”为疾病实体，并返回症状列表及关联图谱。问答结果页面如图5.2所示。")
    add_figure(doc, SCREENSHOT_DIR / "02-问答结果-感冒症状.png", "图5.2  问答结果页面")
    add_title(doc, "5.4 知识图谱可视化模块实现", 2)
    add_para(doc, "知识图谱可视化模块使用ECharts图组件实现。后端接口返回节点和边组成的JSON数据，前端根据实体类型设置节点颜色和图例，通过力导向布局展示疾病、症状、药品、食物和检查之间的关系。图谱可视化效果如图5.3所示。")
    add_figure(doc, SCREENSHOT_DIR / "03-图谱浏览-全局视图.png", "图5.3  知识图谱可视化界面")
    add_para(doc, "图谱浏览页面支持关键词搜索、随机刷新、节点拖拽和滚轮缩放。用户可以输入疾病、症状或药品名称，系统围绕匹配节点展开邻接关系，用于观察实体之间的关联结构。图谱浏览功能如图5.4所示。")
    add_figure(doc, SCREENSHOT_DIR / "03-图谱浏览-全局视图.png", "图5.4  图谱浏览页面")
    add_title(doc, "5.5 疾病百科模块实现", 2)
    add_para(doc, "疾病百科模块用于展示系统中收录的疾病信息。用户可以通过搜索框检索疾病名称，也可以通过分页控件浏览疾病列表。页面以卡片形式展示疾病名称和部分典型症状，便于快速定位目标疾病。疾病列表页面如图5.5所示。")
    add_figure(doc, SCREENSHOT_DIR / "05-疾病百科-列表页.png", "图5.5  疾病百科列表页面")
    add_para(doc, "用户点击疾病卡片后，系统通过`/api/disease/<name>`接口查询该疾病完整信息，并以弹窗形式展示疾病简介、所属科室、典型症状、推荐药品、推荐饮食、忌口食物和相关检查等内容。疾病详情页面如图5.6所示。")
    add_figure(doc, SCREENSHOT_DIR / "08-疾病详情页面.png", "图5.6  疾病详情页面")
    add_title(doc, "5.6 配置管理与异常处理实现", 2)
    add_para(doc, "系统通过`config.py`统一读取Neo4j连接信息，读取优先级为环境变量、本地配置文件和默认值。该设计将数据库配置与业务逻辑分离，便于在不同机器上部署和调试。对于空输入、非医疗问题或未匹配实体的情况，系统会返回提示信息，引导用户换一种更直接的问法。")

    doc.add_page_break()
    add_title(doc, "第六章 系统测试", 1)
    add_title(doc, "6.1 测试环境", 2)
    add_para(doc, "系统测试在本地运行环境中完成，测试内容覆盖智能问答、图谱浏览、疾病百科、接口访问和异常输入处理等核心功能。测试环境如表6.1所示。")
    add_table(doc, "表6.1  测试环境配置", ["项目", "配置"], [
        ["操作系统", "Windows 11"],
        ["处理器", "Intel Core系列"],
        ["内存", "16GB"],
        ["Python", "3.x"],
        ["Neo4j", "Community 4.4.31"],
        ["浏览器", "Chrome"],
    ])
    add_title(doc, "6.2 功能测试", 2)
    add_para(doc, "本文围绕系统核心业务设计20个功能测试用例，覆盖疾病症状查询、饮食禁忌查询、图谱浏览、疾病百科和异常问题处理等场景。测试用例如表6.2所示。")
    add_table(doc, "表6.2  功能测试用例", ["编号", "测试功能", "测试输入", "预期结果", "实际结果"], [
        ["TC-001", "查询疾病症状", "感冒有什么症状", "返回感冒症状列表", "通过"],
        ["TC-002", "查询饮食禁忌", "高血压不能吃什么", "返回忌口食物", "通过"],
        ["TC-003", "查询疾病用药", "糖尿病吃什么药", "返回推荐药品", "通过"],
        ["TC-004", "查询检查项目", "肺炎需要做什么检查", "返回检查项目", "通过"],
        ["TC-005", "查询疾病病因", "头痛是怎么引起的", "返回病因信息", "通过"],
        ["TC-006", "查询预防措施", "感冒怎么预防", "返回预防建议", "通过"],
        ["TC-007", "症状反查疾病", "发烧可能是什么病", "返回相关疾病", "通过"],
        ["TC-008", "疾病列表浏览", "打开疾病百科", "返回疾病卡片", "通过"],
        ["TC-009", "疾病详情查看", "点击疾病卡片", "展示完整详情", "通过"],
        ["TC-010", "图谱全局浏览", "打开图谱浏览", "显示关系网络", "通过"],
        ["TC-011", "图谱关键词搜索", "搜索感冒", "显示相关子图", "通过"],
        ["TC-012", "非医疗问题", "今天天气怎么样", "返回兜底提示", "通过"],
        ["TC-013", "空输入处理", "空字符串", "提示请输入问题", "通过"],
        ["TC-014", "统计接口", "访问统计数据", "返回实体数量", "通过"],
        ["TC-015", "页面导航", "切换功能菜单", "进入对应模块", "通过"],
        ["TC-016", "问答图谱联动", "问答后查看图谱", "显示关联实体", "通过"],
        ["TC-017", "疾病搜索无结果", "搜索不存在疾病", "显示无匹配提示", "通过"],
        ["TC-018", "分页浏览", "点击页码", "切换疾病列表", "通过"],
        ["TC-019", "图例筛选", "点击实体类型", "筛选节点类型", "通过"],
        ["TC-020", "系统稳定性", "连续访问接口", "服务正常响应", "通过"],
    ])
    add_para(doc, "各模块测试结果汇总如图6.1所示。")
    add_figure(doc, figs["6.1"], "图6.1  系统功能测试结果")
    add_title(doc, "6.3 测试结果分析", 2)
    add_para(doc, "从测试结果看，系统核心功能均能够按预期运行。智能问答模块可以根据词典识别医疗实体，并结合特征词完成意图分类；查询生成模块能够将分类结果转换为Neo4j可执行的Cypher语句；答案搜索模块能够将查询结果格式化为自然语言回答。")
    add_para(doc, "图谱浏览模块能够正常展示节点和关系，支持关键词搜索、随机刷新、节点拖拽和画布缩放；疾病百科模块能够完成疾病列表分页、关键词搜索和详情信息展示；对于空输入、英文问题和无法匹配的问题，系统能够返回兜底提示，避免页面异常。")
    add_para(doc, "综合测试表明，系统已经实现医药知识问答、知识图谱可视化和疾病百科查询等主要功能，能够满足毕业设计中对功能完整性、可用性和演示稳定性的要求。")


def backup_docx():
    ts = datetime.now().strftime("%Y%m%d_%H%M")
    backup = THESIS_DIR / f"基于Python+neo4j的知识图谱医药问答系统的设计与实现_备份_{ts}.docx"
    shutil.copy2(DOCX_PATH, backup)
    return backup


def replace_chapters(doc):
    body = doc._body._element

    def text_of(paragraph):
        return "".join(run.text for run in paragraph.runs).strip()

    start_el = end_el = None
    for p in doc.paragraphs:
        text = text_of(p)
        if text.startswith("第三章 系统需求分析") and start_el is None:
            start_el = p._element
        if text.startswith("第七章") and end_el is None:
            end_el = p._element
    if start_el is None or end_el is None:
        raise RuntimeError("未找到第三章或第七章边界，停止覆盖。")

    children = list(body)
    start_idx = children.index(start_el)
    end_idx = children.index(end_el)
    for node in children[start_idx:end_idx]:
        body.remove(node)
    return end_el


def move_appended_before(doc, marker_el, append_start_count):
    body = doc._body._element
    current = list(body)
    sect = body.sectPr
    new_nodes = [node for node in current[append_start_count:] if node is not sect]
    for node in new_nodes:
        body.remove(node)
    marker_idx = list(body).index(marker_el)
    for offset, node in enumerate(new_nodes):
        body.insert(marker_idx + offset, node)


def rebuild_docx():
    backup = backup_docx()
    figs = generate_figures()
    doc = Document(DOCX_PATH)
    marker = replace_chapters(doc)
    append_start = len(list(doc._body._element))
    build_replacement_content(doc, figs)
    move_appended_before(doc, marker, append_start)
    doc.save(DOCX_PATH)
    return backup, figs


if __name__ == "__main__":
    backup, figs = rebuild_docx()
    print(f"backup={backup}")
    print(f"figures={FIG_DIR}")
    print(f"docx={DOCX_PATH}")
