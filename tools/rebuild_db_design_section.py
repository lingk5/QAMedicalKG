from __future__ import annotations

from pathlib import Path
import math

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from PIL import Image, ImageDraw, ImageFont


ROOT = Path("/Users/a2914452089/Desktop/QAMedicalKG")
DOCX = ROOT / "4.docx"
FIG_DIR = ROOT / "毕业论文" / "generated_figures" / "db_design"
FIG_DIR.mkdir(parents=True, exist_ok=True)

FONT_REG = "/System/Library/Fonts/Supplemental/Songti.ttc"
FONT_BOLD = "/System/Library/Fonts/STHeiti Medium.ttc"


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)


def text_size(draw: ImageDraw.ImageDraw, text: str, fnt: ImageFont.FreeTypeFont) -> tuple[int, int]:
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0], box[3] - box[1]


def centre_text(draw: ImageDraw.ImageDraw, xy: tuple[float, float], text: str, fnt, underline=False) -> None:
    w, h = text_size(draw, text, fnt)
    x, y = xy[0] - w / 2, xy[1] - h / 2 - 1
    draw.text((x, y), text, fill="black", font=fnt)
    if underline:
        draw.line((x, y + h + 2, x + w, y + h + 2), fill="black", width=2)


def rect(draw, cx, cy, w, h, text, fnt=None, width=3):
    draw.rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), outline="black", width=width)
    centre_text(draw, (cx, cy), text, fnt or font(30, True))


def ellipse(draw, cx, cy, w, h, text, underline=False, fnt=None, width=2):
    draw.ellipse((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), outline="black", width=width)
    centre_text(draw, (cx, cy), text, fnt or font(24), underline=underline)


def diamond(draw, cx, cy, w, h, text, fnt=None, width=3):
    pts = [(cx, cy - h / 2), (cx + w / 2, cy), (cx, cy + h / 2), (cx - w / 2, cy)]
    draw.polygon(pts, outline="black", fill="white")
    draw.line(pts + [pts[0]], fill="black", width=width)
    centre_text(draw, (cx, cy), text, fnt or font(24, True))


def line(draw, a, b, width=2):
    draw.line((a[0], a[1], b[0], b[1]), fill="black", width=width)


def cardinal(draw, xy, text):
    centre_text(draw, xy, text, font(22, True))


def save(img: Image.Image, name: str) -> Path:
    path = FIG_DIR / name
    img.save(path, "PNG")
    return path


def disease_attr_diagram() -> Path:
    img = Image.new("RGB", (1800, 1180), "white")
    d = ImageDraw.Draw(img)
    cx, cy = 900, 560
    rect(d, cx, cy, 250, 95, "疾病")
    attrs = [
        ("疾病名称", True, 900, 150),
        ("疾病描述", False, 560, 220),
        ("发病原因", False, 1240, 220),
        ("预防措施", False, 390, 470),
        ("易感人群", False, 1410, 470),
        ("治疗方式", False, 480, 820),
        ("治疗周期", False, 1320, 820),
        ("治愈概率", False, 720, 980),
        ("所属科室字段", False, 1080, 980),
    ]
    for text, under, ax, ay in attrs:
        line(d, (cx, cy), (ax, ay))
        ellipse(d, ax, ay, 230 if len(text) <= 4 else 280, 80, text, underline=under)
    return save(img, "fig_4_8_disease_attr_er.png")


def diagnosis_diagram() -> Path:
    img = Image.new("RGB", (1900, 1180), "white")
    d = ImageDraw.Draw(img)
    # entities
    rect(d, 310, 540, 230, 85, "症状")
    rect(d, 890, 540, 230, 85, "疾病")
    rect(d, 1470, 260, 230, 85, "检查项目")
    rect(d, 1470, 820, 230, 85, "科室")
    # relationships
    diamond(d, 600, 540, 170, 90, "表现")
    diamond(d, 1180, 330, 170, 90, "检查")
    diamond(d, 1180, 760, 170, 90, "归属")
    diamond(d, 1470, 540, 170, 90, "上级")
    # lines + cardinality
    line(d, (425, 540), (515, 540)); cardinal(d, (470, 510), "n")
    line(d, (685, 540), (775, 540)); cardinal(d, (730, 510), "1")
    line(d, (1005, 520), (1110, 360)); cardinal(d, (1040, 420), "1")
    line(d, (1250, 320), (1355, 275)); cardinal(d, (1305, 285), "n")
    line(d, (1005, 560), (1110, 730)); cardinal(d, (1040, 680), "1")
    line(d, (1250, 770), (1355, 820)); cardinal(d, (1305, 815), "n")
    line(d, (1470, 305), (1470, 495)); cardinal(d, (1510, 390), "1")
    line(d, (1470, 585), (1470, 775)); cardinal(d, (1510, 690), "n")
    # attrs
    for ex, ey, label in [(310, 360, "症状名称"), (890, 350, "疾病名称"), (1470, 80, "检查名称"), (1470, 1000, "科室名称")]:
        line(d, (ex, ey + 60 if ey < 500 else ey - 60), (ex, ey))
        ellipse(d, ex, ey, 220, 75, label, underline=True)
    return save(img, "fig_4_9_diagnosis_er.png")


def treatment_diagram() -> Path:
    img = Image.new("RGB", (2000, 1240), "white")
    d = ImageDraw.Draw(img)
    rect(d, 1000, 620, 230, 85, "疾病")
    rect(d, 360, 280, 230, 85, "药品")
    rect(d, 360, 960, 230, 85, "食物")
    rect(d, 1640, 280, 230, 85, "生产商")
    diamond(d, 690, 380, 185, 90, "常用")
    diamond(d, 690, 530, 185, 90, "推荐")
    diamond(d, 690, 780, 185, 90, "宜吃")
    diamond(d, 690, 930, 185, 90, "忌吃")
    diamond(d, 1000, 1060, 205, 90, "推荐食谱")
    diamond(d, 1320, 280, 185, 90, "生产")
    # relationship lines
    for y, relx in [(380, 690), (530, 690)]:
        line(d, (475, 300), (relx - 92, y)); cardinal(d, (555, y - 35), "n")
        line(d, (relx + 92, y), (885, 600)); cardinal(d, (805, y + 10), "1")
    for y in [780, 930]:
        line(d, (475, 955), (598, y)); cardinal(d, (550, y + 35), "n")
        line(d, (782, y), (885, 650)); cardinal(d, (830, y - 25), "1")
    line(d, (475, 960), (900, 1060)); cardinal(d, (675, 1040), "n")
    line(d, (1102, 1060), (1000, 665)); cardinal(d, (1070, 890), "1")
    line(d, (475, 280), (1228, 280)); cardinal(d, (800, 250), "n")
    line(d, (1412, 280), (1525, 280)); cardinal(d, (1470, 250), "1")
    # attrs
    for ex, ey, label in [(1000, 430, "疾病名称"), (360, 100, "药品名称"), (360, 1140, "食物名称"), (1640, 100, "厂商名称")]:
        line(d, (ex, ey + 55 if ey < 500 else ey - 55), (ex, ey))
        ellipse(d, ex, ey, 220, 75, label, underline=True)
    return save(img, "fig_4_10_treatment_food_er.png")


def summary_diagram() -> Path:
    img = Image.new("RGB", (2100, 1300), "white")
    d = ImageDraw.Draw(img)
    # central and outer entities
    rect(d, 1050, 650, 230, 90, "疾病")
    positions = {
        "症状": (350, 230),
        "药品": (350, 650),
        "食物": (350, 1070),
        "检查项目": (1750, 230),
        "科室": (1750, 650),
        "生产商": (1750, 1070),
    }
    for label, (x, y) in positions.items():
        rect(d, x, y, 240 if label == "检查项目" else 220, 85, label)
    rels = [
        ("症状", "表现症状", (700, 380)),
        ("药品", "常用/推荐", (700, 650)),
        ("食物", "饮食关系", (700, 920)),
        ("检查项目", "诊断检查", (1400, 380)),
        ("科室", "所属科室", (1400, 650)),
        ("生产商", "生产药品", (1400, 1070)),
    ]
    for entity, rlabel, (rx, ry) in rels:
        ex, ey = positions[entity]
        diamond(d, rx, ry, 205, 95, rlabel)
        if entity == "生产商":
            line(d, (ex - 110, ey), (rx + 102, ry)); cardinal(d, (1580, 1030), "1")
            line(d, (rx - 102, ry), (460, 650)); cardinal(d, (970, 990), "n")
        else:
            line(d, (ex + (120 if ex < 1050 else -120), ey), (rx + (-102 if ex < 1050 else 102), ry))
            line(d, (rx + (102 if ex < 1050 else -102), ry), (935 if ex < 1050 else 1165, 650))
            cardinal(d, ((ex + rx) / 2, (ey + ry) / 2 - 30), "n")
            cardinal(d, ((1050 + rx) / 2, (650 + ry) / 2 - 30), "1")
    # disease self relationship
    diamond(d, 1050, 230, 205, 95, "并发")
    line(d, (1050, 605), (1050, 278)); cardinal(d, (1010, 470), "n")
    line(d, (935, 650), (900, 430)); line(d, (900, 430), (948, 230)); cardinal(d, (900, 530), "n")
    return save(img, "fig_4_11_summary_er.png")


def set_run_font(run, name="宋体", size=12, bold=False):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    run.bold = bold


def add_para(doc, text="", size=12, first_line=True, align=None):
    p = doc.add_paragraph()
    if text:
        r = p.add_run(text)
        set_run_font(r, size=size)
    pf = p.paragraph_format
    pf.line_spacing = 1.5
    pf.space_after = Pt(0)
    pf.space_before = Pt(0)
    if first_line:
        pf.first_line_indent = Pt(24)
    if align:
        p.alignment = align
    return p


def add_heading(doc, text, level=1):
    p = doc.add_paragraph()
    r = p.add_run(text)
    set_run_font(r, name="黑体", size=15 if level == 1 else 14, bold=True)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(0)
    return p


def add_caption(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    set_run_font(r, name="黑体", size=10.5, bold=True)
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(6)
    return p


def add_fig(doc, path: Path, caption: str, width_cm: float = 14.5):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(path), width=Cm(width_cm))
    add_caption(doc, caption)


def clear_doc(doc: Document):
    body = doc._body._element
    for child in list(body):
        if child.tag.endswith("sectPr"):
            continue
        body.remove(child)


def set_cell_text(cell, text, bold=False):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if bold else WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(text)
    set_run_font(r, name="黑体" if bold else "宋体", size=10.5, bold=bold)


def add_relation_table(doc):
    rows = [
        ("疾病-症状", "has_symptom", "症状", "疾病表现出的临床症状"),
        ("疾病-疾病", "acompany_with", "并发症", "疾病之间的并发或伴随关系"),
        ("疾病-药品", "common_drug", "常用药品", "治疗该疾病的常用药品"),
        ("疾病-药品", "recommand_drug", "好评药品", "治疗该疾病的推荐药品，关系名沿用源码拼写"),
        ("生产商-药品", "drugs_of", "生产药品", "药品与生产厂商的对应关系"),
        ("疾病-食物", "do_eat", "宜吃", "疾病适宜食用的食物"),
        ("疾病-食物", "no_eat", "忌吃", "疾病不宜食用的食物"),
        ("疾病-食物", "recommand_eat", "推荐食谱", "疾病对应的推荐饮食或食谱"),
        ("疾病-检查", "need_check", "诊断检查", "疾病诊断所需的检查项目"),
        ("疾病-科室", "belongs_to", "所属科室", "疾病所属诊疗科室"),
        ("科室-科室", "belongs_to", "属于", "科室之间的上下级归属关系"),
    ]
    table = doc.add_table(rows=1, cols=4)
    tbl_pr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        tag = OxmlElement(f"w:{edge}")
        tag.set(qn("w:val"), "single")
        tag.set(qn("w:sz"), "8")
        tag.set(qn("w:space"), "0")
        tag.set(qn("w:color"), "000000")
        borders.append(tag)
    tbl_pr.append(borders)
    headers = ["关联实体", "关系类型", "关系名称", "说明"]
    for i, h in enumerate(headers):
        set_cell_text(table.rows[0].cells[i], h, bold=True)
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            set_cell_text(cells[i], value)
    for row in table.rows:
        for cell in row.cells:
            tc_pr = cell._tc.get_or_add_tcPr()
            v_align = OxmlElement("w:vAlign")
            v_align.set(qn("w:val"), "center")
            tc_pr.append(v_align)
    add_caption(doc, "表4.3  知识图谱关系类型设计")


def rebuild_doc():
    figs = [
        disease_attr_diagram(),
        diagnosis_diagram(),
        treatment_diagram(),
        summary_diagram(),
    ]
    doc = Document(str(DOCX))
    clear_doc(doc)
    sec = doc.sections[0]
    sec.top_margin = Cm(2.54)
    sec.bottom_margin = Cm(2.54)
    sec.left_margin = Cm(3.0)
    sec.right_margin = Cm(2.6)

    add_heading(doc, "4.5 数据库设计", 1)
    add_heading(doc, "4.5.1 概念设计", 2)
    add_para(
        doc,
        "本系统采用 Neo4j 图数据库存储医疗知识图谱。根据数据构建脚本 build_medicalgraph.py 和问答查询模块 question_parser.py 的实现，系统抽象出疾病、症状、药品、食物、检查项目、科室和生产商七类实体。各实体通过有向关系连接，形成以疾病实体为核心的知识网络，用于支持疾病症状查询、疾病用药查询、饮食禁忌查询、检查项目查询和疾病百科详情展示等功能。",
    )
    add_para(
        doc,
        "从概念模型上看，疾病实体承担中心节点作用。疾病节点不仅保存疾病名称、描述、病因、预防措施、治疗方式等文本属性，还通过关系连接症状、药品、食物、检查项目和科室等实体。为了避免总 E-R 图过于密集，本文先给出关键局部 E-R 图，再给出整合后的总体 E-R 图。",
    )
    add_fig(doc, figs[0], "图4.8  疾病实体属性局部E-R图", 14.2)
    add_para(
        doc,
        "如图4.8所示，疾病实体是知识图谱中属性最丰富的实体。系统在 Disease 节点中保存 name、desc、cause、prevent、easy_get、cure_way、cure_lasttime、cured_prob 和 cure_department 等属性，其中 name 用于实体识别和 Cypher 精确匹配，其余属性用于生成疾病介绍、病因、预防、治疗周期和治愈概率等回答内容。",
    )
    add_fig(doc, figs[1], "图4.9  诊疗信息局部E-R图", 14.8)
    add_para(
        doc,
        "图4.9描述疾病与诊疗信息之间的局部关系。疾病与症状之间通过 has_symptom 关系连接，用于回答“某疾病有什么症状”和“某症状可能是什么病”等问题；疾病与检查项目之间通过 need_check 关系连接，用于查询诊断检查；疾病与科室之间通过 belongs_to 关系连接，科室实体之间也使用 belongs_to 表示上下级科室归属。",
    )
    add_fig(doc, figs[2], "图4.10  用药与饮食局部E-R图", 15.2)
    add_para(
        doc,
        "图4.10描述用药和饮食相关知识。疾病与药品之间分别通过 common_drug 和 recommand_drug 关系连接，表示常用药品和推荐药品；生产商与药品之间通过 drugs_of 关系连接，表示药品生产厂商；疾病与食物之间通过 do_eat、no_eat 和 recommand_eat 三类关系连接，分别表示宜吃、忌吃和推荐食谱。源码中保留了 recommand 的拼写形式，因此论文在逻辑设计表中同时给出实际关系类型名称，避免与程序实现不一致。",
    )
    add_fig(doc, figs[3], "图4.11  知识图谱整合E-R图", 15.5)
    add_para(
        doc,
        "图4.11为知识图谱整合E-R图。该图省略了大部分属性，仅保留实体和核心关系，以突出知识图谱的总体结构。总体模型以疾病为中心，向外连接症状、药品、食物、检查项目、科室和生产商等实体，其中疾病到症状、药品、食物、检查项目和科室均可形成一对多或多对多的业务关联；疾病之间还存在并发关系。该模型对应 Neo4j 中的节点标签、节点属性和关系类型，是后续数据导入与问答查询的结构基础。",
    )

    add_heading(doc, "4.5.2 逻辑设计", 2)
    add_para(
        doc,
        "在 Neo4j 中，概念模型中的实体被映射为节点标签，实体属性被映射为节点属性，实体之间的联系被映射为有向关系。系统通过 py2neo 库连接 Neo4j，并在 build_medicalgraph.py 中完成节点和关系写入。各类节点均以 name 作为主要识别属性，其中 Disease 节点额外保存疾病描述、病因、预防、治疗方式、治疗周期、易感人群和治愈概率等属性。症状、药品、食物、检查项目、科室和生产商节点主要保存 name 属性，用于实体匹配、关系查询和前端图谱展示。",
    )
    add_relation_table(doc)
    add_para(
        doc,
        "关系查询由 question_parser.py 根据问题分类结果生成 Cypher 语句。例如，当用户输入“感冒有什么症状”时，系统识别出疾病实体“感冒”和问题类型 disease_symptom，并生成类似 MATCH (m:Disease)-[r:has_symptom]->(n:Symptom) WHERE m.name='感冒' RETURN m.name,r.name,n.name 的查询语句。AnswerSearcher 执行查询后，将返回结果整理为自然语言答案，同时 Web 端根据实体和关系数据生成局部知识图谱。",
    )
    add_para(
        doc,
        "这种设计使结构化知识和问答流程保持一致：数据导入阶段按照节点标签和关系类型构建图谱，问答阶段按照同一组标签和关系进行模式匹配，前端展示阶段再将查询结果转换为节点和边。与传统关系数据库相比，图数据库能够更直观地表达疾病、症状、药品、食物和检查项目之间的多跳关联，适合医疗知识图谱问答系统的查询和展示需求。",
    )

    doc.save(str(DOCX))


if __name__ == "__main__":
    rebuild_doc()
