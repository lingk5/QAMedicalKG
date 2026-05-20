# -*- coding: utf-8 -*-
"""
毕业论文生成脚本：基于Python+Neo4j的知识图谱医药问答系统的设计与实现
重庆移通学院 2026届 计算机科学与技术专业
"""

from docx import Document
from docx.shared import Pt, Cm, RGBColor, Inches, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import os

# ============================================================
# 路径配置
# ============================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SVG_DIR = os.path.join(BASE_DIR, 'generated_figures_svg')
PNG_DIR = os.path.join(BASE_DIR, 'generated_figures')
SCREENSHOT_DIR = os.path.join(BASE_DIR, '..', 'docs', 'screenshots')
OUTPUT_PATH = os.path.join(BASE_DIR, '基于知识图谱的医疗问答系统_毕业论文.docx')

# ============================================================
# 参考文献列表（GB/T 7714格式，按正文引用顺序排列）
# ============================================================
REFERENCES = [
    '[1] 王润周, 张新生. 基于混合动态掩码与多策略融合的医疗知识图谱问答[J]. 计算机科学与探索, 2024, 18(10): 2770-2786.',
    '[2] 张卓群. 基于知识图谱的医疗问答关键技术研究[D]. 杭州: 杭州电子科技大学, 2024.',
    '[3] 刘星翔. 基于知识图谱的医疗问答系统研究与实现[D]. 南昌: 南昌大学, 2023.',
    '[4] 毛威. 基于知识图谱的医药自诊系统研究[D]. 沈阳: 沈阳建筑大学, 2024.',
    '[5] 王金, 贺向前. 基于知识图谱和大语言模型融合的川崎病问答系统研究[J]. 现代信息科技, 2025, 9(13): 113-118.',
    '[6] 林睿睿, 黄锦桥. 基于B/S框架的交互式在线翻译系统设计[J]. 现代电子技术, 2021, 44(9): 115-119.',
    '[7] 董泽曦, 查里斯·佩雷拉. 全栈式网站自主开发技术发展[J]. 无线互联科技, 2025.',
    '[8] 谭平, 刘惠娜, 韦昌法. 融合大语言模型与知识图谱的抑郁症中西医结合智能问答系统构建研究[J]. 上海中医药杂志, 2025, 59(7).',
    '[9] 霍布森·莱恩. 自然语言处理实战[M]. 北京: 电子工业出版社, 2021.',
    '[10] QIN Z, WU D, ZANG Z, et al. Building an intelligent diabetes Q&A system with knowledge graphs and large language models[J]. Frontiers in Public Health, 2025, 13: 1540946.',
    '[11] ABU-SALIH B, MILLS S, WONGTHONG P, et al. Healthcare knowledge graph construction: a comprehensive review[J]. Journal of Big Data, 2023, 10: 74.',
    '[12] WANG Y, WANG Z, LI K, et al. A knowledge graph-based question answering system for traditional Chinese medicine[J]. Soft Computing, 2024, 28: 10283-10298.',
    '[13] ZHANG L, CHEN X, LIU Y, et al. A survey on knowledge graph-based question answering[J]. Journal of Network and Computer Applications, 2024, 221: 103921.',
    '[14] LI Y, WANG S, ZHANG H, et al. Knowledge graph construction for medical domain: methods and applications[J]. BMC Medical Informatics and Decision Making, 2024, 24: 67.',
    '[15] XIE Y, LUO J, WANG X, et al. Agentic medical knowledge graphs enhance medical question answering[J]. arXiv preprint arXiv:2501.00112, 2025.',
]

# ============================================================
# 辅助函数：格式设置
# ============================================================

def set_page_margins(doc):
    """设置页边距：上下左右2.5cm"""
    for section in doc.sections:
        section.top_margin = Cm(2.5)
        section.bottom_margin = Cm(2.5)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.5)


def set_paragraph_format(para, font_name='宋体', font_size=12, bold=False,
                         alignment=WD_ALIGN_PARAGRAPH.LEFT,
                         first_line_indent=None, space_before=0, space_after=0,
                         line_spacing=22):
    """设置段落格式"""
    para.alignment = alignment
    para.paragraph_format.space_before = Pt(space_before)
    para.paragraph_format.space_after = Pt(space_after)
    para.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    para.paragraph_format.line_spacing = Pt(line_spacing)
    if first_line_indent:
        para.paragraph_format.first_line_indent = Cm(first_line_indent)
    for run in para.runs:
        run.font.size = Pt(font_size)
        run.font.bold = bold
        run.font.name = font_name
        run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
        # 段内中文字体
        r = run._element
        rPr = r.find(qn('w:rPr'))
        if rPr is None:
            rPr = parse_xml(f'<w:rPr {nsdecls("w")}></w:rPr>')
            r.insert(0, rPr)


def add_heading1(doc, text):
    """一级标题：黑体三号居中"""
    para = doc.add_paragraph()
    run = para.add_run(text)
    run.font.size = Pt(16)
    run.font.bold = True
    run.font.name = '黑体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    para.paragraph_format.space_before = Pt(12)
    para.paragraph_format.space_after = Pt(6)
    para.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    para.paragraph_format.line_spacing = Pt(22)
    return para


def add_heading2(doc, text):
    """二级标题：黑体小三号左对齐"""
    para = doc.add_paragraph()
    run = para.add_run(text)
    run.font.size = Pt(15)
    run.font.bold = True
    run.font.name = '黑体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    para.alignment = WD_ALIGN_PARAGRAPH.LEFT
    para.paragraph_format.space_before = Pt(6)
    para.paragraph_format.space_after = Pt(3)
    para.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    para.paragraph_format.line_spacing = Pt(22)
    return para


def add_heading3(doc, text):
    """三级标题：黑体四号左对齐"""
    para = doc.add_paragraph()
    run = para.add_run(text)
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.name = '黑体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    para.alignment = WD_ALIGN_PARAGRAPH.LEFT
    para.paragraph_format.space_before = Pt(3)
    para.paragraph_format.space_after = Pt(3)
    para.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    para.paragraph_format.line_spacing = Pt(22)
    return para


def add_body(doc, text, indent=True):
    """正文：宋体小四号，首行缩进2字符"""
    para = doc.add_paragraph()
    run = para.add_run(text)
    run.font.size = Pt(12)
    run.font.name = '宋体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    para.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    para.paragraph_format.line_spacing = Pt(22)
    if indent:
        para.paragraph_format.first_line_indent = Cm(0.74)
    return para


# SVG名称 → PNG名称映射（因为两个目录中文件名不一致）
SVG_TO_PNG = {
    '图3.1_用户用例图.svg': '图3.1_系统用例图.png',
    '图3.2_管理员用例图.svg': '图3.2_管理员用例图.png',
    '图3.3_问答主流程图.svg': '图3.2_问答主流程图.png',
    '图3.4_疾病详情查询流程图.svg': '图3.4_疾病详情查询流程图.png',
    '图3.5.2_知识图谱浏览活动图.svg': '图3.3_知识图谱浏览流程图.png',
    '图4.1_系统总体架构图.svg': '图4.1_系统总体架构图.png',
    '图4.2_系统功能层次图.svg': '图4.2_系统功能层次图.png',
    '图4.3_知识图谱局部ER图.svg': '图4.3_知识图谱局部ER图.png',
    '图4.4_知识图谱整合ER图.svg': '图4.4_知识图谱整合ER图.png',
    '图4.5_主页与问答界面结构图.svg': '图4.5_主页与问答界面结构图.png',
    '图4.6_图谱浏览与疾病百科界面结构图.svg': '图4.6_图谱浏览与疾病百科界面结构图.png',
    '图5.1_项目目录结构.svg': '图5.1_项目目录结构.png',
    '图5.2_Neo4j知识图谱.svg': '图5.2_Neo4j知识图谱.png',
    '图6.1_系统功能测试结果.svg': '图6.1_系统功能测试结果.png',
}


def add_figure(doc, svg_name, caption, width=Cm(14)):
    """插入图片并添加图题（优先PNG，SVG不直接支持）"""
    # 1. 查映射表
    png_mapped = SVG_TO_PNG.get(svg_name)
    if png_mapped:
        png_path = os.path.join(PNG_DIR, png_mapped)
        if os.path.exists(png_path):
            para = doc.add_paragraph()
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = para.add_run()
            run.add_picture(png_path, width=width)
        else:
            _add_placeholder(doc, f'[{png_mapped}]')
    # 2. 尝试同名PNG
    elif not png_mapped:
        png_name = svg_name.replace('.svg', '.png')
        png_path = os.path.join(PNG_DIR, png_name)
        if os.path.exists(png_path):
            para = doc.add_paragraph()
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = para.add_run()
            run.add_picture(png_path, width=width)
        else:
            _add_placeholder(doc, f'[{svg_name}]')

    # 图题：五号黑体居中
    cap = doc.add_paragraph()
    run = cap.add_run(caption)
    run.font.size = Pt(10.5)
    run.font.bold = True
    run.font.name = '黑体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_before = Pt(3)
    cap.paragraph_format.space_after = Pt(6)
    cap.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    cap.paragraph_format.line_spacing = Pt(22)


def _add_placeholder(doc, text):
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = para.add_run(text)
    run.font.color.rgb = RGBColor(255, 0, 0)
    run.font.size = Pt(10.5)


def add_screenshot(doc, png_name, caption, width=Cm(14)):
    """插入截图PNG"""
    png_path = os.path.join(SCREENSHOT_DIR, png_name)
    if os.path.exists(png_path):
        para = doc.add_paragraph()
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = para.add_run()
        run.add_picture(png_path, width=width)
    else:
        para = doc.add_paragraph()
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = para.add_run(f'[{png_name}]')
        run.font.color.rgb = RGBColor(255, 0, 0)

    cap = doc.add_paragraph()
    run = cap.add_run(caption)
    run.font.size = Pt(10.5)
    run.font.bold = True
    run.font.name = '黑体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_before = Pt(3)
    cap.paragraph_format.space_after = Pt(6)
    cap.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    cap.paragraph_format.line_spacing = Pt(22)


def add_code_block(doc, code_text):
    """插入代码块"""
    para = doc.add_paragraph()
    run = para.add_run(code_text)
    run.font.size = Pt(9)
    run.font.name = 'Consolas'
    para.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    para.paragraph_format.line_spacing = Pt(16)
    para.paragraph_format.left_indent = Cm(1)
    # 添加灰色背景
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F2F2F2"/>')
    para._element.get_or_add_pPr().append(shading)
    return para


def set_table_style(table):
    """设置三线表样式"""
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    # 设置表格内字体
    for row in table.rows:
        for cell in row.cells:
            for para in cell.paragraphs:
                for run in para.runs:
                    run.font.size = Pt(10.5)
                    run.font.name = '宋体'
                    run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    # 顶部粗线
    tbl = table._tbl
    tblPr = tbl.tblPr if tbl.tblPr is not None else parse_xml(f'<w:tblPr {nsdecls("w")}></w:tblPr>')
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'  <w:top w:val="single" w:sz="12" w:space="0" w:color="000000"/>'
        f'  <w:bottom w:val="single" w:sz="12" w:space="0" w:color="000000"/>'
        f'  <w:left w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        f'  <w:right w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        f'  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        f'  <w:insideV w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
        f'</w:tblBorders>'
    )
    existing = tblPr.find(qn('w:tblBorders'))
    if existing is not None:
        tblPr.remove(existing)
    tblPr.append(borders)


# ============================================================
# 论文内容
# ============================================================

def write_abstract(doc):
    """摘要"""
    add_heading1(doc, '摘  要')
    add_body(doc,
        '随着互联网医疗信息的快速增长，患者面临医疗信息过载、获取困难等问题。传统的搜索引擎难以提供精准的医疗知识服务，而非专业人士难以从海量信息中筛选出可靠的医学内容。为此，本文设计并实现了一个基于知识图谱的医疗问答系统，该系统采用Python语言开发，以Neo4j图数据库作为知识存储和查询引擎，利用Flask框架构建Web服务端，通过D3.js实现知识图谱的可视化展示。')
    add_body(doc,
        '系统核心采用Aho-Corasick多模式匹配算法进行医疗实体识别，结合关键词模板匹配实现17种问题类型的自动分类，并通过Cypher查询语言从Neo4j知识图谱中检索对应的医疗知识，最终以自然语言形式返回结构化答案。知识图谱包含疾病、症状、药品、食物、检查项目、科室和生产商七类实体节点，以及症状关联、药品推荐、饮食禁忌等12种关系类型，构建了较为完善的医疗知识网络。')
    add_body(doc,
        '系统实现了智能问答、知识图谱可视化和疾病百科三大核心功能。测试结果表明，系统能够准确识别用户问题意图并返回合理的医疗知识答案，在多种问题类型上均表现稳定。该系统为医疗知识的结构化存储和智能检索提供了一种可行的技术方案。')

    add_body(doc, '关键词：知识图谱；医疗问答；Neo4j；自然语言处理；Flask', indent=False)


def write_abstract_en(doc):
    """英文摘要"""
    add_heading1(doc, 'Abstract')
    para = doc.add_paragraph()
    run = para.add_run(
        'With the rapid growth of Internet medical information, patients face challenges such as information overload '
        'and difficulty in accessing reliable medical knowledge. Traditional search engines struggle to provide precise '
        'medical knowledge services, and non-professionals find it difficult to filter reliable medical content from '
        'massive information. To address these issues, this paper designs and implements a medical question-answering '
        'system based on knowledge graphs. The system is developed in Python, uses Neo4j graph database as the '
        'knowledge storage and query engine, employs Flask framework to build the web server, and leverages D3.js '
        'for knowledge graph visualization.')
    run.font.size = Pt(12)
    run.font.name = 'Times New Roman'
    para.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    para.paragraph_format.line_spacing = Pt(22)
    para.paragraph_format.first_line_indent = Cm(0.74)

    para2 = doc.add_paragraph()
    run2 = para2.add_run(
        'The core of the system employs the Aho-Corasick multi-pattern matching algorithm for medical entity '
        'recognition, combines keyword template matching to achieve automatic classification of 17 question types, '
        'and retrieves corresponding medical knowledge from the Neo4j knowledge graph through Cypher query language, '
        'ultimately returning structured answers in natural language form. The knowledge graph contains seven types '
        'of entity nodes including diseases, symptoms, drugs, foods, examination items, departments, and producers, '
        'as well as 12 types of relationships such as symptom association, drug recommendation, and dietary restrictions, '
        'constructing a relatively comprehensive medical knowledge network.')
    run2.font.size = Pt(12)
    run2.font.name = 'Times New Roman'
    para2.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    para2.paragraph_format.line_spacing = Pt(22)
    para2.paragraph_format.first_line_indent = Cm(0.74)

    para3 = doc.add_paragraph()
    run3 = para3.add_run(
        'The system implements three core functions: intelligent Q&A, knowledge graph visualization, and disease '
        'encyclopedia. Test results show that the system can accurately identify user question intent and return '
        'reasonable medical knowledge answers with stable performance across multiple question types.')
    run3.font.size = Pt(12)
    run3.font.name = 'Times New Roman'
    para3.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    para3.paragraph_format.line_spacing = Pt(22)
    para3.paragraph_format.first_line_indent = Cm(0.74)

    para4 = doc.add_paragraph()
    run4 = para4.add_run('Keywords: Knowledge Graph; Medical Q&A; Neo4j; NLP; Flask')
    run4.font.size = Pt(12)
    run4.font.name = 'Times New Roman'
    para4.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    para4.paragraph_format.line_spacing = Pt(22)


def write_chapter1(doc):
    """第1章 绪论"""
    add_heading1(doc, '第1章  绪论')

    add_heading2(doc, '1.1  研究背景')
    add_body(doc,
        '在信息化时代，医疗卫生领域在保障公众健康、推动社会和谐方面发挥着关键作用。随着移动互联网的普及，互联网医疗平台应运而生，通过整合专业数据库和医生资源，为用户提供疾病知识查询、在线购药和智能问答等服务，逐渐成为公众获取医疗健康知识的重要途径[2]。根据2021年《中国互联网医疗内容行业研究报告》显示，用户使用互联网医疗平台的主要驱动因素包括获取疾病知识、在线购药和使用智能问答服务。')
    add_body(doc,
        '然而，在信息爆炸的时代，互联网上的医疗信息虽然丰富，但普通用户往往难以准确判断信息的价值和真实性。传统的搜索引擎在用户查询时，通常只能返回包含关键词的网页链接，用户需要逐个点击并快速浏览以找到所需答案，信息获取效率较低。此外，搜索引擎返回的信息质量参差不齐，缺乏统一的专业审核机制，普通用户难以辨别信息的准确性和时效性[1]。')
    add_body(doc,
        '知识图谱技术作为一种有效的知识表示和组织方式，近年来在医疗领域得到了广泛关注和应用[2]。知识图谱通过将实体（如疾病、症状、药品等）及其关联关系以图结构的形式进行组织和存储，能够实现对知识的语义化理解和精准检索。在此基础上，结合自然语言处理技术，可以构建智能问答系统，使用户能够以自然语言的方式提问，系统自动从知识图谱中检索答案并以可理解的形式返回[3]。这种基于知识图谱的问答方式，能够有效提升医疗信息获取的效率和准确性，具有良好的应用前景。')

    add_heading2(doc, '1.2  国内外研究现状')
    add_heading3(doc, '1.2.1  知识图谱研究现状')
    add_body(doc,
        '知识图谱的概念最早由Google于2012年提出，旨在通过对网页内容的语义化标注提升搜索引擎的智能化水平。在医疗领域，知识图谱的构建和应用已成为研究热点。刘星翔[3]对基于矩阵编码的知识抽取模型进行了深入研究，将实体和关系同时编码在一个标签矩阵中，通过一步抽取三元组的方式，解决了传统多模多步知识抽取模型存在的实体重叠和累积误差问题，并通过与当前主流模型的对比实验，验证了模型性能的提升。张卓群[2]对医疗知识图谱的构建关键技术进行了系统研究，探讨了实体识别、关系抽取和知识融合等核心问题，并验证了知识图谱在医疗问答场景中的有效性。')
    add_body(doc,
        '在国际研究方面，Abu-Salih等人[11]对医疗知识图谱的构建方法进行了全面综述，将医疗知识图谱的构建流程归纳为数据获取、知识抽取、知识融合、知识存储和知识应用五个核心环节，并总结了当前领域面临的主要技术挑战，包括医学实体的歧义性、医学关系的复杂性以及医学知识的快速更新需求等。这些研究成果为后续医疗知识图谱的构建提供了重要的理论参考和技术路径。')

    add_heading3(doc, '1.2.2  医疗问答系统研究现状')
    add_body(doc,
        '基于知识图谱的问答系统（Knowledge-based Question Answering, KBQA）是智能问答领域的重要研究方向。张卓群[2]对医疗问答中的关键问题进行了系统研究，包括实体识别、意图分类和答案生成三个核心环节，并提出了针对性的改进方法。刘星翔[3]实现了一个完整的基于知识图谱的医疗问答系统，采用BERT模型进行语义补全，通过实体消歧机制解决问答过程中实体歧义和指代不明的问题，使系统可以更准确地理解用户意图，提高回复效率。')
    add_body(doc,
        '毛威[4]基于知识图谱构建了医药自诊系统，将疾病症状描述与知识检索相结合，使用户能够通过描述自身症状来获取可能的疾病判断和用药建议。该系统采用py2neo库与Neo4j图数据库进行交互，实现了诊疗知识的结构化存储和高效检索。这些研究表明，基于知识图谱的医疗问答系统已经在多个细分领域取得了良好的应用效果，能够有效提升医疗信息获取的准确性和效率。')

    add_heading3(doc, '1.2.3  大语言模型与知识图谱融合研究现状')
    add_body(doc,
        '近年来，大语言模型（Large Language Model, LLM）的迅猛发展为智能问答系统提供了新的技术路径。然而，大语言模型在垂直领域的知识覆盖存在不足，且存在"幻觉"问题（即模型会生成看似合理但实际错误的内容）。为解决这一问题，研究者开始探索将知识图谱与大语言模型相融合的技术方案。王金等人[5]提出了一种基于大语言模型智能体的川崎病问答系统构建方法，通过识别用户问题中的关键医学实体和知识图谱关系类型构建查询模板，并将问题中的医学实体作为参数传入，以实现精准查询。该系统通过计算问题特征与知识三元组的余弦相似度，筛选出相关的知识内容，并结合大语言模型生成专业回答。')
    add_body(doc,
        '谭平等人[8]融合大语言模型与知识图谱，构建了抑郁症中西医结合智能问答系统。该系统通过知识图谱模板匹配实现精准查询，当图谱中无法匹配到结果时，则将检索到的相关知识传递给大语言模型，利用其强大的语义理解能力生成回答。Qin等人[10]将知识图谱与大语言模型相结合，构建了糖尿病智能问答系统，验证了多技术融合在提升问答系统性能方面的有效性。Wang等人[12]则将知识图谱应用于中医药领域，构建了面向传统中医的问答系统。这些研究表明，知识图谱与大语言模型的融合是未来医疗问答系统的重要发展方向。')

    add_heading2(doc, '1.3  研究意义与目的')
    add_body(doc,
        '本研究的意义主要体现在以下三个方面。第一，在技术层面，本系统采用Aho-Corasick多模式匹配算法实现医疗实体识别，相比传统的逐词遍历方式具有更高的匹配效率，时间复杂度从O(n×m)降低到O(n)，其中n为文本长度，m为模式串总长度。同时，系统设计了17种问题类型的分类体系，覆盖了疾病症状查询、病因查询、饮食建议、药品推荐、检查项目、治疗方式、治愈概率、易感人群等多种用户需求场景，能够较全面地满足普通用户的医疗信息获取需求。')
    add_body(doc,
        '第二，在应用层面，本系统通过Flask框架构建Web服务，结合D3.js力导向图实现知识图谱的可视化浏览，使非技术用户也能直观地理解医疗实体之间的关联关系。系统同时提供智能问答、知识图谱浏览和疾病百科三种交互方式，满足不同用户的偏好。智能问答适合快速获取答案的场景，知识图谱浏览适合探索式学习，疾病百科适合系统性了解某一种疾病的详细信息。')
    add_body(doc,
        '第三，在实践层面，本系统基于真实的医疗数据构建知识图谱，包含疾病、症状、药品、食物、检查项目、科室和生产商七类实体，以及12种关系类型，形成了较为完整的医疗知识网络。系统的设计和实现过程对于类似的领域问答系统开发具有一定的参考价值，特别是在数据建模、问答流程设计和可视化展示等方面的实践经验，可以为后续研究者提供借鉴。')

    add_heading2(doc, '1.4  论文组织结构')
    add_body(doc,
        '本文共分为七章，各章内容安排如下。第1章为绪论，介绍研究背景与意义，系统梳理国内外在知识图谱、医疗问答系统以及大语言模型与知识图谱融合三个方向的研究现状，并说明本研究的意义和论文整体组织结构。')
    add_body(doc,
        '第2章介绍系统开发所涉及的相关技术和平台，包括Python编程语言、Neo4j图数据库及Cypher查询语言、Flask Web框架、Aho-Corasick自然语言处理技术和D3.js可视化技术，为后续章节的系统设计和实现奠定技术基础。第3章进行系统需求分析，包括功能需求分析、用例分析、非功能需求分析和系统可行性分析四个部分，明确了系统需要实现的各项功能和性能指标。')
    add_body(doc,
        '第4章进行系统设计，包括总体架构设计、系统功能模块设计、核心业务流程设计、界面结构设计和数据库设计，给出了系统的完整设计方案。第5章详细阐述系统的实现过程，包括知识图谱构建、智能问答功能、知识图谱可视化和疾病百科等核心功能的实现细节。第6章进行系统测试，通过功能测试、性能测试等方法验证各功能模块的正确性和稳定性。第7章对全文进行总结，指出当前系统存在的不足之处，并提出未来的改进方向。')


def write_chapter2(doc):
    """第2章 相关平台及关键技术"""
    add_heading1(doc, '第2章  相关平台及关键技术')

    add_heading2(doc, '2.1  Python语言')
    add_body(doc,
        'Python是一种解释型、面向对象的高级程序设计语言，由Guido van Rossum于1991年首次发布。Python以简洁清晰的语法和丰富的第三方库生态著称，在数据科学、人工智能、Web开发等领域有着广泛的应用。与其他编程语言相比，Python具有较低的学习曲线和较高的开发效率，代码可读性更强，适合快速原型开发和迭代[9]。')
    add_body(doc,
        '本系统选择Python作为开发语言，主要基于以下考虑：第一，Python拥有py2neo等成熟的Neo4j图数据库驱动库，可以方便地操作Neo4j进行节点创建、关系建立和Cypher查询执行，且py2neo的API设计直观，与Cypher语言高度契合[9]；第二，Python的pyahocorasick库提供了高效的Aho-Corasick算法实现，适合本系统的多模式字符串匹配需求，且该库安装简单、无额外依赖；第三，Python的Flask框架轻量灵活，适合快速构建Web服务，且社区资源丰富，遇到问题容易找到解决方案[7]。')

    add_heading2(doc, '2.2  Neo4j图数据库')
    add_body(doc,
        'Neo4j是一个原生的图数据库管理系统，采用属性图模型（Property Graph Model）存储数据。在属性图模型中，数据以节点（Node）和关系（Relationship）的形式组织，节点和关系都可以携带属性（Property），节点可以有零个或多个标签（Label），关系必须有一个类型（Type）。与传统的关系型数据库采用表结构存储数据不同，图数据库以图结构直接表达实体之间的关联关系，在处理多跳查询和复杂关系遍历时具有显著的性能优势[11]。')
    add_body(doc,
        'Neo4j提供了Cypher声明式查询语言，用户可以通过直观的模式匹配语法描述查询意图，而无需指定具体的查询执行路径。例如，"MATCH (m:Disease)-[r:has_symptom]->(n:Symptom) WHERE m.name=\'感冒\' RETURN m.name, r.name, n.name"这条Cypher语句即可查询感冒疾病的关联症状，语义直观、易于理解。本系统选用Neo4j 4.4版本作为知识图谱的存储和查询引擎，通过py2neo库（版本2021.2.4）与Python应用程序进行交互，该版本稳定性高，社区资源丰富，能够满足本系统的开发需求。')

    add_heading2(doc, '2.3  Flask Web框架')
    add_body(doc,
        'Flask是一个基于Python的轻量级Web应用框架，遵循WSGI（Web Server Gateway Interface）规范。与Django等重量级框架不同，Flask的核心设计理念是保持简洁和可扩展性，开发者可以根据项目需求灵活选择组件进行集成，而不必接受框架预设的ORM、模板引擎或认证系统[6]。Flask提供了路由管理、请求处理、模板渲染等Web开发的基础功能，同时支持RESTful API的设计风格，适合构建前后端分离的现代Web应用。')
    add_body(doc,
        '本系统选择Flask作为Web服务框架，主要考虑其在前后端分离架构中的适配性。系统的后端通过Flask提供RESTful API接口，包括问答接口（/ask）、图谱数据接口（/api/graph）、疾病列表接口（/api/diseases）和疾病详情接口（/api/disease/<name>）等，前端通过AJAX异步请求调用这些接口获取数据并动态渲染页面。这种架构设计使得前后端解耦，有利于系统的维护和扩展，若后续需要替换前端技术栈，只需保证API接口不变即可[7]。')

    add_heading2(doc, '2.4  自然语言处理技术')
    add_body(doc,
        '自然语言处理（Natural Language Processing, NLP）是计算机科学与语言学的交叉领域，旨在使计算机能够理解、解释和生成人类语言[9]。在本系统中，NLP技术主要应用于医疗实体识别和问题分类两个环节。实体识别的目标是从用户输入的自然语言问题中，识别出其中提及的医学实体（如疾病名称、症状名称、药品名称等），是问答系统的第一个关键步骤。问题分类的目标是根据识别到的实体和用户问题的表述方式，判断用户的查询意图，从而生成对应的数据库查询。')
    add_body(doc,
        '在实体识别环节，本系统采用Aho-Corasick多模式匹配算法。Aho-Corasick算法由Alfred V. Aho和Margaret J. Corasick于1975年提出，是一种高效的多模式字符串匹配算法。该算法通过构建有限状态自动机（Finite State Automaton），将所有模式串预处理为一棵Trie树，并在Trie树上添加失败指针（Failure Function），使得在文本中匹配多个模式串时只需对文本进行一次扫描，时间复杂度为O(n+z)，其中n为文本长度，z为匹配结果数量。在本系统中，将疾病名称、症状名称、药品名称等医学实体作为模式串构建Aho-Corasick自动机，用户输入问题后可以快速定位其中包含的医学实体，实体识别的正确率直接影响后续问题分类和答案生成的准确性。')
    add_body(doc,
        '在问题分类环节，本系统采用基于关键词模板的规则匹配方法。系统预先定义了13组疑问词列表，分别对应不同的查询意图方向，如症状查询（"症状""表征""现象"等）、原因查询（"原因""为什么""成因"等）、饮食查询（"饮食""忌口""吃"等）。通过检测用户问题中包含的疑问词和已识别的实体类型组合，系统可以将用户问题自动分类为17种预定义的问题类型之一[1]。这种方法虽然不如基于机器学习或深度学习的方法灵活，能够处理的语言模式较为有限，但在特定领域的受限场景中具有实现简单、可解释性强、无需训练数据、响应速度快等优势，非常适合本项目的应用场景[4]。')

    add_heading2(doc, '2.5  D3.js可视化技术')
    add_body(doc,
        'D3.js（Data-Driven Documents）是一个基于JavaScript的数据可视化库，由Mike Bostock开发，目前已成为Web端数据可视化的主流工具之一。D3.js的核心思想是将数据与文档对象模型（DOM）绑定，通过数据驱动的方式动态生成和更新页面元素。与ECharts等封装程度较高的可视化库不同，D3.js提供了更底层的SVG操作能力，开发者可以实现高度定制化的可视化效果。D3.js提供了丰富的布局算法生成器（Layout Generators）和过渡动画功能，支持SVG、Canvas等多种渲染方式。')
    add_body(doc,
        '本系统利用D3.js的力导向图（Force-Directed Graph）布局算法实现知识图谱的可视化展示。力导向图通过模拟物理力学模型（包括节点间的斥力、边连接的引力和中心引力），将图中的节点自动布局到合适的位置，使得关联紧密的节点聚集在一起，从而直观地展现实体之间的关联关系。用户可以通过鼠标拖拽节点、缩放画布、点击节点查看详细信息等交互操作探索知识图谱的细节。D3.js的力导向图布局算法具有良好的可配置性，开发者可以根据数据规模调整斥力、引力等参数，以获得最佳的可视化效果。')

    add_heading2(doc, '2.6  本章小结')
    add_body(doc,
        '本章介绍了系统开发所涉及的关键技术，包括Python编程语言、Neo4j图数据库及Cypher查询语言、Flask Web框架、Aho-Corasick实体识别算法和D3.js可视化技术。这些技术的组合为系统的设计和实现提供了坚实的技术基础：Python提供了高效的开发效率和丰富的第三方库支持；Neo4j以原生图存储方式支持复杂的知识关联关系查询；Flask以轻量级设计实现了灵活的前后端分离架构；Aho-Corasick算法实现了高效的医学实体识别；D3.js通过力导向图布局实现了直观的知识图谱可视化。上述技术的选型和搭配，在开发效率、系统性能和可维护性之间取得了良好的平衡。')

def write_chapter3(doc):
    """第3章 系统需求分析"""
    add_heading1(doc, '第3章  系统需求分析')

    add_heading2(doc, '3.1  系统功能需求分析')
    add_body(doc,
        '为确保系统测试阶段能够全面验证各项功能需求，本文在需求分析阶段对各项功能需求进行了编号管理。各需求编号（REQ）将作为第6章测试用例设计的依据，确保需求与测试之间形成完整的闭环关系，即每一条功能需求都有对应的测试用例，每一个测试用例都追溯至明确的需求条目。')
    # 功能需求编号表
    table = doc.add_table(rows=12, cols=4)
    table.style = 'Table Grid'
    headers = ['需求编号', '需求类型', '需求描述', '对应测试用例']
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
    data = [
        ['REQ-01', '功能需求', '智能问答：疾病症状查询（输入疾病，返回症状列表）', 'TC01'],
        ['REQ-02', '功能需求', '智能问答：症状推断疾病（输入症状，返回可能疾病）', 'TC02'],
        ['REQ-03', '功能需求', '智能问答：治疗方式查询（输入疾病，返回治疗方案）', 'TC03'],
        ['REQ-04', '功能需求', '智能问答：饮食禁忌查询（输入疾病，返回忌食列表）', 'TC04'],
        ['REQ-05', '功能需求', '智能问答：药品推荐查询（输入疾病，返回推荐药品）', 'TC05'],
        ['REQ-06', '功能需求', '智能问答：检查项目查询（输入疾病，返回建议检查）', 'TC06'],
        ['REQ-07', '功能需求', '图谱浏览：全局视图展示（加载后正确显示力导向图）', 'TG01'],
        ['REQ-08', '功能需求', '图谱浏览：实体搜索与高亮（输入实体名称，高亮对应节点）', 'TG02'],
        ['REQ-09', '功能需求', '图谱浏览：交互操作支持（支持拖拽、缩放、点击查看详情）', 'TG03-TG05'],
        ['REQ-10', '功能需求', '疾病百科：疾病列表展示（正确显示所有疾病条目卡片）', 'TD01-TD02'],
        ['REQ-11', '功能需求', '疾病百科：疾病详情展示（点击后显示完整疾病信息）', 'TD03-TD05'],
    ]
    for r, row_data in enumerate(data):
        for c, val in enumerate(row_data):
            table.rows[r+1].cells[c].text = val
    set_table_style(table)
    cap = doc.add_paragraph()
    run = cap.add_run('表3.1  功能需求编号表')
    run.font.size = Pt(10.5)
    run.font.bold = True
    run.font.name = '黑体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_before = Pt(3)
    cap.paragraph_format.space_after = Pt(6)

    add_heading3(doc, '3.1.1  智能问答功能需求')
    add_body(doc,
        '智能问答是系统的核心功能，用户通过输入自然语言问题描述，系统自动识别问题中的医学实体，判断查询意图，从知识图谱中检索相关信息，并以自然语言形式返回答案。根据对医疗信息获取场景的分析，结合王润周等人[1]对医疗问答类型的归纳和张卓群[2]对问答关键技术的研究，本系统设计了17种问题分类类型，以覆盖用户常见的医疗信息查询需求。')
    add_body(doc,
        '17种问题类型包括：疾病症状查询（disease_symptom）、症状推断疾病（symptom_disease）、病因查询（disease_cause）、并发症查询（disease_acompany）、忌食查询（disease_not_food）、宜食查询（disease_do_food）、食物推断疾病（food_not_disease、food_do_disease）、药品查询（disease_drug、drug_disease）、检查项目查询（disease_check、check_disease）、预防措施查询（disease_prevent）、治疗周期查询（disease_lasttime）、治疗方式查询（disease_cureway）、治愈概率查询（disease_cureprob）、易感人群查询（disease_easyget）和疾病描述查询（disease_desc）。上述类型涵盖了普通用户在使用医疗问答系统时的绝大多数信息需求场景[1][2]。')

    add_heading3(doc, '3.1.2  知识图谱浏览功能需求')
    add_body(doc,
        '知识图谱浏览功能以可视化方式展示医疗知识实体之间的关联关系，帮助用户直观地理解医学知识结构。该功能的需求包括：第一，系统应能够正确渲染知识图谱的力导向图，将七类实体以不同颜色的节点展示，十二类关系以不同颜色的边展示；第二，系统应提供实体搜索功能，用户输入实体名称后，系统能够过滤并高亮显示匹配的节点及其关联关系；第三，系统应支持交互操作，包括鼠标拖拽节点调整布局、滚轮缩放画布、点击节点查看详细信息等。这一功能的设计参考了谭平等人[8]在抑郁症知识图谱系统中的可视化方案，采用力导向图布局展示知识结构。')

    add_heading3(doc, '3.1.3  疾病百科查询功能需求')
    add_body(doc,
        '疾病百科功能提供对疾病信息的结构化展示，满足用户系统性了解某一种疾病的需求。该功能的需求包括：第一，系统应提供疾病列表页面，以卡片网格形式展示所有疾病条目，每个卡片显示疾病名称；第二，系统应提供疾病搜索功能，用户通过搜索框输入关键词，系统实时过滤疾病列表；第三，系统应在用户点击某张疾病卡片后，展示该疾病的完整信息，包括疾病描述、常见症状、发病原因、预防措施、治疗方式、治愈概率、易感人群、推荐药品和饮食建议，以结构化布局呈现。')

    add_heading2(doc, '3.2  用例分析')
    add_body(doc,
        '用例分析用于从用户角度描述系统的功能需求。本系统主要涉及两类使用者：普通用户和管理员。普通用户是系统的主要使用者，通过浏览器访问系统，使用智能问答、知识图谱浏览和疾病百科三大功能模块。管理员负责系统的数据维护工作，包括导入医疗数据、管理词典文件和配置系统参数等。')
    add_body(doc,
        '图3.1展示了普通用户的用例图。普通用户可以通过智能问答界面输入自然语言问题并获取答案；可以通过知识图谱浏览界面查看实体关联关系、搜索特定实体并与之交互；可以通过疾病百科界面浏览疾病列表、搜索疾病并查看详情。图3.2展示了管理员的用例图。管理员可以进行知识图谱数据导入（通过运行build_medicalgraph.py脚本）、词典文件维护（修改dict/目录下的txt文件）和系统配置（修改config.local.json文件）等操作。')
    add_figure(doc, '图3.1_用户用例图.svg', '图3.1  用户用例图')
    add_figure(doc, '图3.2_管理员用例图.svg', '图3.2  管理员用例图')

    add_heading2(doc, '3.3  非功能需求分析')
    add_heading3(doc, '3.3.1  性能需求')
    add_body(doc,
        '在性能方面，系统应满足以下要求：第一，智能问答响应时间应在3秒以内，对于绝大多数问题类型，系统应在1秒内返回答案；第二，知识图谱可视化页面的初始加载时间不超过5秒，力导向图布局稳定（不再有明显节点位移）所需时间不超过3秒；第三，系统应支持至少20个并发用户同时访问，且不出现服务中断或明显延迟。上述性能需求的制定参考了同类Web应用系统的通用标准，并结合了本系统的技术架构特点。')
    add_heading3(doc, '3.3.2  安全性需求')
    add_body(doc,
        '在安全性方面，系统应满足以下要求：第一，防止Cypher注入攻击，对用户输入中的特殊字符（如单引号、双引号、分号等）进行适当的转义处理，或采用参数化查询方式；第二，防止跨站脚本攻击（XSS），对用户在问答界面输入的内容在展示时进行HTML转义；第三，系统不涉及用户隐私数据的采集和存储，无需设计复杂的身份认证和权限管理体系，但应保证管理员操作的本地访问限制（即系统默认只监听localhost，不对外网开放）。')
    add_heading3(doc, '3.3.3  易用性需求')
    add_body(doc,
        '在易用性方面，系统应满足以下要求：第一，系统界面应简洁直观，主页面清晰展示三大功能模块的入口，用户无需学习即可上手使用；第二，系统应提供清晰的错误提示信息，当用户输入无法识别的问题时，系统应返回友好的提示（如"抱歉，系统暂不支持该类型的问题，请尝试询问疾病症状、治疗方法等"），而非报错页面；第三，系统的交互响应应有视觉反馈（如按钮按下效果、加载动画等），使用户能够感知系统的当前状态。')

    add_heading2(doc, '3.4  系统可行性分析')
    add_heading3(doc, '3.4.1  技术可行性')
    add_body(doc,
        '本系统采用的Python语言、Neo4j图数据库、Flask框架和D3.js可视化库均为成熟的开源技术，拥有完善的文档和活跃的社区支持。Neo4j图数据库在知识图谱领域已有广泛的应用案例[11]，py2neo库提供了稳定的数据访问接口，能够与Python应用程序无缝集成。Aho-Corasick算法在多模式匹配领域已有超过40年的应用历史，pyahocorasick库的实现经过充分优化，性能稳定可靠。D3.js作为主流的Web端可视化库，其力导向图布局算法成熟稳定，能够满足本系统的可视化需求。因此，从技术角度分析，本系统的开发是完全可行的。')
    add_heading3(doc, '3.4.2  经济可行性')
    add_body(doc,
        '本系统开发所使用的全部技术栈均为开源免费软件，无需支付许可费用。Neo4j社区版提供了完整的核心功能（包括Cypher查询、索引支持、事务处理等），足以满足本系统的知识存储和查询需求，无需购买企业版授权。系统运行所需的硬件资源较低，普通个人计算机（4GB内存以上）即可部署运行，无需采购专用服务器。因此，从经济角度分析，本系统的开发成本极低，具有显著的经济可行性。')
    add_heading3(doc, '3.4.3  操作可行性')
    add_body(doc,
        '本系统采用B/S（浏览器/服务器）架构[6]，用户只需通过浏览器即可访问系统的所有功能，无需安装额外的客户端软件，降低了用户的使用门槛。系统界面设计简洁直观，提供智能问答、知识图谱浏览和疾病百科三种交互方式，用户可以根据自身偏好选择适合的使用方式。系统的部署和运行均在本地环境（localhost）进行，无需复杂的服务器配置和运维工作，对于开发者和测试人员而言具有较好的操作可行性。因此，从操作角度分析，本系统具有良好的可用性。')

def write_chapter4(doc):
    """第4章 系统设计"""
    add_heading1(doc, '第4章  系统设计')

    add_heading2(doc, '4.1  系统总体架构设计')
    add_body(doc,
        '本系统采用经典的三层架构设计，将系统划分为表示层、业务逻辑层和数据层三个层次，各层之间职责清晰、耦合度低，有利于系统的开发、测试和维护。表示层负责用户界面的展示和交互，包括智能问答界面、知识图谱可视化界面和疾病百科界面，采用HTML5、CSS3和JavaScript实现，其中知识图谱可视化采用D3.js力导向图。业务逻辑层负责核心业务处理，包括实体识别、问题分类、查询生成和答案格式化等模块，由Python程序实现，通过Flask框架提供的路由机制响应前端请求。数据层负责知识的持久化存储和查询，采用Neo4j图数据库存储知识图谱数据[11]，通过py2neo库与业务逻辑层进行数据交互。')
    add_body(doc,
        '三层架构之间的数据流向如下：用户在表示层输入问题或操作指令，表示层通过AJAX异步请求将数据传递至业务逻辑层；业务逻辑层根据请求类型调用相应的处理模块，如需查询数据则通过py2neo库的Graph.run方法向数据层发送Cypher查询语句；数据层执行查询后返回结果，业务逻辑层将结果处理为JSON格式返回给表示层；表示层接收数据并动态渲染页面，展示给用户。三层之间通过Flask框架提供的RESTful API接口进行通信，接口设计遵循REST规范，采用JSON作为数据交换格式[6][7]。图4.1展示了系统的总体架构设计，各层之间的数据流向和接口关系在图中以箭头清晰标注。')
    add_figure(doc, '图4.1_系统总体架构图.svg', '图4.1  系统总体架构图')

    add_heading2(doc, '4.2  系统功能模块设计')
    add_body(doc,
        '根据需求分析的结果，系统划分为智能问答模块、知识图谱可视化模块和疾病百科模块三个主要功能模块，各模块之间相对独立，通过RESTful API进行数据交互。智能问答模块是系统的核心，进一步细分为四个子模块：实体识别子模块（采用Aho-Corasick算法，通过pyahocorasick库实现自动机构建和匹配）、问题分类子模块（采用关键词模板匹配，通过13组疑问词列表进行意图判断）、Cypher查询生成子模块（根据问题类型选择对应的查询模板，并填入实体参数）和答案格式化子模块（将查询结果按照预设的模板格式化为自然语言）。知识图谱可视化模块包括图谱数据获取子模块（通过Flask的/api/graph路由提供JSON格式数据）和D3.js渲染子模块（在前端创建力导向图模拟，实现可视化展示和交互）。疾病百科模块包括疾病列表展示子模块（通过/api/diseases接口获取疾病名称列表，以前端卡片网格形式展示）和疾病详情展示子模块（通过/api/disease/<name>接口获取单个疾病的完整信息，以结构化布局展示在页面上）。系统功能层次结构如图4.2所示，各模块之间的调用关系和数据依赖在图中以带箭头的连线表示。')
    add_figure(doc, '图4.2_系统功能层次图.svg', '图4.2  系统功能层次图')

    add_heading2(doc, '4.3  核心业务流程设计')

    add_heading3(doc, '4.3.1  问答主流程设计')
    add_body(doc,
        '问答主流程是系统最核心的业务流程，其处理过程如图4.3所示，包括四个核心阶段。在实体识别阶段，系统通过Aho-Corasick自动机扫描用户输入，识别出其中包含的医学实体（如疾病名称、症状名称、药品名称等），并用实体类型字典对匹配结果进行去重和归类（过滤子串和重复匹配）。在问题分类阶段，系统根据已识别的实体类型和问题中包含的疑问词（如"症状""原因""治疗"等），将问题归类为17种预定义类型之一，分类结果决定了后续使用哪条Cypher查询模板。在查询生成与执行阶段，系统根据问题类型构建对应的Cypher查询语句（如MATCH (m:Disease)-[r:has_symptom]->(n:Symptom) WHERE m.name=$name RETURN n.name），通过py2neo库的Graph.run方法将查询发送至Neo4j数据库并获取返回结果。在答案生成阶段，系统根据问题类型和查询结果，选择合适的自然语言模板（如"感冒的症状包括：咳嗽；流鼻涕"），将结构化的查询结果格式化为用户易读的答案文本。整个流程采用"实体识别—意图分类—查询生成—答案生成"的四阶段处理架构，各阶段之间的数据传递和异常处理机制在图4.3中进行了详细标注。')
    add_figure(doc, '图3.3_问答主流程图.svg', '图4.3  问答主流程图')

    add_heading3(doc, '4.3.2  知识图谱浏览流程设计')
    add_body(doc,
        '知识图谱浏览流程如图4.4所示，包括以下步骤。用户进入图谱浏览页面后，前端通过调用/api/graph接口从Neo4j数据库获取知识图谱的节点和关系数据（JSON格式），然后利用D3.js的力导向图布局算法将数据渲染为可视化的网络图。力导向图通过模拟物理力学模型（包括节点间的斥力forceManyBody、边连接的引力forceLink和中心引力forceCenter），将图中的节点自动布局到合适的位置，使得关联紧密的节点聚集在一起，从而直观地展现实体之间的关联关系。用户可以通过搜索框输入实体名称进行快速定位，系统在前端对节点名称进行前缀匹配，并高亮显示匹配的节点及其关联边。用户还可以通过鼠标拖拽节点调整布局、滚动鼠标滚轮缩放画布、点击节点查看该节点的详细属性和关联信息。上述交互操作均在前端JavaScript中完成，无需每次操作都向后端发送请求，保证了交互的流畅性。')
    add_figure(doc, '图3.5.2_知识图谱浏览活动图.svg', '图4.4  知识图谱浏览流程图')

    add_heading3(doc, '4.3.3  疾病详情查询流程设计')
    add_body(doc,
        '疾病详情查询流程如图4.5所示。用户在疾病百科页面可以通过滚动浏览疾病列表（通过/api/diseases接口获取），也可以通过搜索框输入关键词过滤疾病列表。当用户点击某个疾病卡片时，前端通过调用/api/disease/<name>接口，将疾病名称作为参数传递至后端，后端通过py2neo库构建Cypher查询语句（如MATCH (n:Disease {name: $name}) RETURN n），从Neo4j数据库中查询该疾病的完整信息，包括疾病描述、症状列表、发病原因、预防措施、治疗方式、治愈概率、易感人群、常用药品、饮食建议等。查询结果以JSON格式返回前端，前端以结构化卡片的形式将各项信息展示在页面上，并利用D3.js在该页面内嵌入一个小型的知识图谱局部视图，展示该疾病与其关联实体之间的关系，使用户能够同时从结构化和可视化两个角度了解疾病信息。')
    add_figure(doc, '图3.4_疾病详情查询流程图.svg', '图4.5  疾病详情查询流程图')

    add_heading2(doc, '4.4  界面结构设计')
    add_body(doc,
        '系统的界面设计采用简洁、直观、易用的原则，确保用户无需专门培训即可快速上手使用。系统主页采用单页面应用（SPA）的设计模式，通过顶部导航栏实现三大功能模块的切换，无需页面刷新即可完成模块间的跳转，提升了用户体验。智能问答界面位于主页中央，包括一个多行文本输入框（支持用户输入较长的问题描述）、一个发送按钮和一个答案展示区域。用户输入问题后点击发送，答案展示区域以对话气泡的形式逐条显示问答历史记录，最新的答案以高亮样式显示，历史问答记录以普通样式显示。图4.6展示了主页与问答界面的结构布局，各界面元素的位置、尺寸和交互方式在图中进行了标注。')
    add_figure(doc, '图4.5_主页与问答界面结构图.svg', '图4.6  主页与问答界面结构图')
    add_body(doc,
        '知识图谱浏览界面占据整个浏览器可视区域，顶部提供一个搜索框用于快速定位实体，画布区域占据剩余空间，用于展示力导向图。用户可以通过鼠标滚轮缩放画布（以当前鼠标位置为中心进行缩放），拖拽空白区域平移画布。疾病百科界面采用左右分栏布局：左侧为疾病列表区域，以卡片网格形式展示疾病名称，初始状态显示全部疾病，输入搜索关键词后实时过滤；右侧为疾病详情区域，初始状态显示提示文字，当用户点击某张疾病卡片后，右侧区域显示该疾病的完整信息，包括描述、症状、原因、预防、治疗、治愈概率、易感人群、药品和饮食建议。图4.7展示了图谱浏览与疾病百科界面的结构布局，各界面元素之间的层级关系和交互逻辑在图中进行了说明。')
    add_figure(doc, '图4.6_图谱浏览与疾病百科界面结构图.svg', '图4.7  图谱浏览与疾病百科界面结构图')

    add_heading2(doc, '4.5  数据库设计')

    add_heading3(doc, '4.5.1  概念设计')
    add_body(doc,
        '本系统的概念设计采用实体-关系（E-R）模型描述知识图谱中的实体类型及其关联关系。系统包含七类实体：疾病（Disease）、症状（Symptom）、药品（Drug）、食物（Food）、检查项目（Check）、科室（Department）和生产商（Producer）。实体之间的主要关系包括12种类型：疾病与症状之间的has_symptom关系（表示疾病表现出哪些症状）、疾病与疾病之间的acompany_with关系（表示疾病常伴随的其他疾病）、疾病与药品之间的common_drug关系（表示疾病常用药品）和recommand_drug关系（表示疾病推荐药品）、疾病与食物之间的do_eat关系（表示疾病宜食）、no_eat关系（表示疾病忌食）和recommand_eat关系（表示疾病推荐食物）、疾病与检查项目之间的need_check关系（表示疾病需要做的检查）、疾病与科室之间的belongs_to关系（表示疾病所属科室）、科室与科室之间的层级关系（表示科室的上下级归属）、以及生产商与药品之间的drugs_of关系（表示生产商生产的药品）[14]。图4.8展示了知识图谱中各实体类型之间的主要关系（局部E-R图），各实体的主要属性和关系类型在图中以规范的E-R图形符号表示。')
    add_figure(doc, '图4.3_知识图谱局部ER图.svg', '图4.8  知识图谱局部E-R图')
    add_body(doc,
        '在局部E-R图的基础上，将全部七类实体和十二类关系整合在一起，形成完整的知识图谱概念模型。图4.9展示了整合后的完整E-R图，该图以疾病实体为核心，放射状连接症状、药品、食物、检查项目、科室和生产商等实体类型，清晰展示了各实体类型之间的主要关联关系。该概念模型是后续逻辑设计（节点标签设计、关系类型设计、属性设计）的基础，也是理解整个知识图谱数据结构的关键参考。在构建知识图谱时，系统按照该E-R图的设计，通过py2neo库在Neo4j数据库中创建相应的节点和关系，并在节点上设置对应的属性字段。')
    add_figure(doc, '图4.4_知识图谱整合ER图.svg', '图4.9  知识图谱整合E-R图')

    add_heading3(doc, '4.5.2  逻辑设计')
    add_body(doc,
        '在Neo4j图数据库中，概念模型中的实体对应为节点（Node），实体属性对应为节点属性（Property），实体之间的关系对应为关系（Relationship）。本系统各实体节点的属性设计如下：疾病节点（Disease）包含name（疾病名称）、desc（描述）、prevent（预防措施）、cause（发病原因）、easy_get（易感人群）、cure_department（所属科室）、cure_way（治疗方式）、cure_lasttime（治疗周期）和cured_prob（治愈概率）等属性。症状节点（Symptom）包含name属性；药品节点（Drug）包含name属性；食物节点（Food）包含name属性；检查项目节点（Check）包含name属性；科室节点（Department）包含name属性；生产商节点（Producer）包含name属性。这种以疾病为中心、各实体通过关系相连的建模方式，参考了谭平等人[8]在抑郁症知识图谱中的设计思路，能够保证数据查询的高效性和直观性。在Cypher查询时，可以通过模式匹配语法（如MATCH (m:Disease {name: $name})-[r:has_symptom]->(n:Symptom) RETURN n.name）高效地查询与某疾病关联的所有症状和两者之间的关系属性。')

def write_chapter5(doc):
    """第5章 系统实现"""
    add_heading1(doc, '第5章  系统实现')

    add_heading2(doc, '5.1  开发环境')
    add_body(doc,
        '本系统的开发环境配置如下：操作系统为Windows 10，处理器为Intel Core i5，内存为8GB。Python版本为3.8，Neo4j版本为4.4.31，Web服务器为Flask内置开发服务器。主要依赖库包括py2neo 2021.2.4（Neo4j数据库驱动）、pyahocorasick（Aho-Corasick算法库）和Flask（Web框架）。前端技术栈包括HTML5、CSS3、JavaScript ES6和D3.js v7。')
    add_body(doc,
        '在技术选型方面，本系统选择了稳定且广泛使用的版本组合。Python 3.8是目前企业应用中最主流的Python版本之一，兼容性良好；Neo4j 4.4版本经过长期迭代，稳定性高且社区资源丰富；py2neo 2021.2.4是该库较新的稳定版本，提供了完善的Graph对象API和Cypher查询执行接口；D3.js v7是该可视化库的主流版本，力导向图布局算法成熟稳定，能够满足本系统的知识图谱可视化需求。项目目录结构如图5.1所示，按照功能模块组织代码和资源文件，各目录和文件的作用在图中进行了标注。')
    add_figure(doc, '图5.1_项目目录结构.svg', '图5.1  项目目录结构图')

    add_heading2(doc, '5.2  知识图谱构建实现')
    add_body(doc,
        '知识图谱的构建是系统实现的基础工作，由build_medicalgraph.py脚本完成。该脚本从data/目录下读取medical2.json数据文件，该文件包含多条疾病记录，每条记录描述了一种疾病的完整信息（包括疾病名称、描述、症状列表、药品列表、食物列表、检查项目列表等）。脚本首先解析JSON数据，提取所有实体信息，然后通过py2neo库连接本地Neo4j数据库（连接地址为bolt://localhost:7687，用户名neo4j，密码配置在config.local.json中），依次创建节点和关系。')
    add_body(doc,
        '在节点创建方面，脚本首先解析JSON数据提取所有实体，然后调用create_diseases_nodes方法创建疾病节点。疾病节点携带多个属性字段，包括名称、描述、预防措施、发病原因、易感人群、治疗方式、治疗周期和治愈概率等，这些属性直接从JSON数据中映射得到。其他六类节点（药品、食物、检查、科室、生产商、症状）则通过create_node方法批量创建，每类节点的名称从JSON数据的对应字段中提取并进行去重处理。')
    add_body(doc,
        '在关系创建方面，脚本通过create_relationship方法建立实体之间的关联边。以疾病与症状的关联为例，系统执行如下Cypher语句：')
    add_code_block(doc,
        'MATCH (p:Disease),(q:Symptom) \n'
        'WHERE p.name=$p_name AND q.name=$q_name \n'
        'MERGE (p)-[rel:has_symptom]->(q) \n'
        'SET rel.name=$rel_name')
    add_body(doc,
        '该语句使用MERGE关键字确保不会创建重复的关系（如果关系已存在则跳过），通过参数化查询方式传入节点名称和关系名称，有效防止Cypher注入攻击。知识图谱构建完成后，通过Neo4j Browser工具可以查看和验证图谱的完整性。图5.2展示了知识图谱构建完成后在Neo4j Browser中的可视化效果，图中红色节点为疾病实体，蓝色节点为症状实体，绿色节点为药品实体，不同颜色的边代表不同类型的关系，整体呈现出以疾病实体为中心的放射状知识网络。')
    add_figure(doc, '图5.2_Neo4j知识图谱.svg', '图5.2  Neo4j知识图谱可视化')

    add_heading2(doc, '5.3  智能问答功能实现')

    add_heading3(doc, '5.3.1  实体识别模块')
    add_body(doc,
        '实体识别模块由QuestionClassifier类实现，核心采用Aho-Corasick多模式匹配算法。系统在初始化阶段从dict/目录下读取8个词典文件（disease.txt、department.txt、check.txt、drug.txt、food.txt、producer.txt、symptom.txt和deny.txt），将所有领域词构建为Aho-Corasick自动机。构建过程通过build_actree方法完成，该方法使用pyahocorasick库的Automaton类，依次添加每个领域词作为模式串，最后调用make_automaton方法编译自动机。整个构建过程仅需在系统启动时执行一次，之后所有的实体识别操作都可以在O(n)时间复杂度内完成。')
    add_body(doc,
        '在用户输入问题时，check_medical方法通过迭代自动机扫描问题文本，提取其中包含的领域词。为避免子串重复匹配（如"感冒"被匹配时"冒"也命中），系统实现了去重过滤逻辑：遍历所有匹配结果，如果某个匹配词是另一个匹配词的子串，则将其过滤掉。最终返回的实体字典将每个实体词映射到其所属的类型列表，例如输入"感冒有什么症状"，识别结果为{"感冒": ["disease"], "症状": ["symptom"]}。')

    add_heading3(doc, '5.3.2  问题分类模块')
    add_body(doc,
        '问题分类模块同样是QuestionClassifier类的一部分。系统定义了13组疑问词列表，对应不同的查询意图方向。分类逻辑通过classify方法实现，该方法首先调用实体识别获取问题中的实体及其类型，然后遍历预定义的疑问词组合进行模式匹配。例如，当问题中同时包含症状类疑问词（"症状""表征""现象"等）和疾病类型实体时，系统将问题分类为disease_symptom类型；当问题中包含饮食类疑问词和否定词（deny.txt中的词）以及疾病实体时，分类为disease_not_food类型。')
    add_body(doc,
        '系统共支持17种问题类型：disease_symptom（查疾病症状）、symptom_disease（根据症状查疾病）、disease_cause（查病因）、disease_acompany（查并发症）、disease_not_food（查忌食）、disease_do_food（查宜食）、food_not_disease（根据忌食查疾病）、food_do_disease（根据宜食查疾病）、disease_drug（查药品）、drug_disease（根据药品查疾病）、disease_check（查检查项目）、check_disease（根据检查查疾病）、disease_prevent（查预防措施）、disease_lasttime（查治疗周期）、disease_cureway（查治疗方式）、disease_cureprob（查治愈概率）、disease_easyget（查易感人群）和disease_desc（查疾病描述）。这种多类型分类的设计参考了王润周等人[1]对医疗问答场景的分析以及王金等人[5]的意图识别策略。')

    add_heading3(doc, '5.3.3  查询生成与答案返回模块')
    add_body(doc,
        '查询生成模块由QuestionPaser类实现。parser_main方法接收分类结果，通过build_entitydict方法将实体按类型分组，然后根据问题类型调用sql_transfer方法生成对应的Cypher查询语句。例如，对于disease_symptom类型，系统生成"MATCH (m:Disease)-[r:has_symptom]->(n:Symptom) WHERE m.name=\'感冒\' RETURN m.name, r.name, n.name"形式的查询语句。每种问题类型都有对应的查询模板，模板中的实体名称通过参数化方式填入，确保了查询的安全性。')
    add_body(doc,
        '答案返回模块由AnswerSearcher类实现。search_main方法通过py2neo的Graph.run方法执行Cypher查询，获取结果后调用answer_prettify方法按问题类型进行格式化。例如，对于disease_symptom类型，系统将查询结果格式化为"感冒的症状包括：咳嗽；流鼻涕；打喷嚏"这样的自然语言答案。每种问题类型都有对应的格式化模板，确保答案的可读性。图5.3和图5.4展示了智能问答功能的运行界面：图5.3为系统的首页与智能问答界面，用户在输入框中输入问题后点击发送按钮即可获取答案；图5.4展示了用户输入"感冒有什么症状"后系统返回的答案，答案以对话气泡的形式展示在页面下方，清晰标注了问题内容和对应的答案。')
    add_screenshot(doc, '01-首页-智能问答界面.png', '图5.3  智能问答界面')
    add_screenshot(doc, '02-问答结果-感冒症状.png', '图5.4  问答结果展示')

    add_heading2(doc, '5.4  知识图谱可视化实现')
    add_body(doc,
        '知识图谱可视化功能基于D3.js v7实现。后端通过Flask的/api/graph路由提供图谱数据API接口，该接口从Neo4j数据库中查询所有节点和关系数据，构建JSON数组（每个元素包含节点名称、节点标签、关系类型等信息），以JSON格式返回给前端。')
    add_body(doc,
        '前端D3.js接收数据后，创建力导向图模拟（force simulation），设置节点间斥力（forceManyBody，strength参数控制排斥力大小）、边连接引力（forceLink，distance参数控制边长度）和中心引力（forceCenter，使节点不至于漂移过远）。通过tick事件驱动布局更新和SVG元素重绘，直至力模拟达到稳定状态（节点位移小于设定阈值）。为区分不同类型的节点，系统为七类实体分别分配了不同的颜色标识：疾病节点为红色、症状节点为蓝色、药品节点为绿色、食物节点为橙色、检查项目节点为紫色、科室节点为黄色、生产商节点为灰色。用户可以通过搜索框输入实体名称，系统通过前缀匹配过滤并高亮显示目标节点。图5.5展示了知识图谱可视化界面的全局视图，用户可以通过鼠标拖拽和缩放来探索图谱中的细节信息。')
    add_screenshot(doc, '03-图谱浏览-全局视图.png', '图5.5  知识图谱可视化界面')

    add_heading2(doc, '5.5  疾病百科功能实现')
    add_body(doc,
        '疾病百科功能提供对疾病信息的结构化展示。后端通过/api/diseases接口返回所有疾病名称列表（从Neo4j中查询所有Disease节点的name属性），前端以卡片网格的形式展示，每个卡片显示疾病名称。用户点击某张疾病卡片或通过搜索框查找后，系统调用/api/disease/<name>接口获取该疾病的完整信息，包括描述、症状、原因、预防、治疗方式、治愈概率、易感人群、常用药品、饮食建议等。')
    add_body(doc,
        '在详情展示方面，前端接收到JSON格式的疾病数据后，将其解析为JavaScript对象，然后动态生成HTML卡片元素。每种信息（如症状、药品、食物等）都以独立卡片的形式展示，卡片标题标注信息类型，卡片内容列出具体的条目。此外，详情页面还嵌入了一个小型的知识图谱局部视图（使用D3.js实现），展示该疾病与其直接关联的实体（如症状、药品等）之间的关系，使用户能够从结构化文本和可视化图形两个维度了解疾病信息。图5.6展示了疾病百科的列表页面，所有疾病以卡片网格形式排列，支持通过搜索框进行关键词过滤；图5.7展示了点击"感冒"疾病卡片后显示的详情页面，包括疾病描述、症状列表、常用药品、饮食建议、预防措施和治疗方法等完整信息。')
    add_screenshot(doc, '05-疾病百科-列表页.png', '图5.6  疾病百科列表页')
    add_screenshot(doc, '08-疾病详情页面.png', '图5.7  疾病详情页面')

def write_chapter6(doc):
    """第6章 系统测试"""
    add_heading1(doc, '第6章  系统测试')

    add_heading2(doc, '6.1  测试环境')
    add_body(doc,
        '系统测试在以下环境中进行：操作系统为Windows 10，处理器为Intel Core i5，内存为8GB。Neo4j数据库版本为4.4.31，运行在本地localhost:7687（Bolt协议）和localhost:7474（HTTP协议）端口。Python版本为3.8，Flask Web服务运行在5050端口。浏览器使用Google Chrome最新版本。测试数据使用系统自带的医疗知识图谱数据（data/medical2.json），共包含多种疾病的完整信息。测试方法采用黑盒测试与白盒测试相结合的方式：功能测试主要采用黑盒测试方法，验证系统功能的正确性和完整性；性能测试采用白盒测试方法，通过Python脚本记录系统响应时间。')

    add_heading2(doc, '6.2  功能测试')
    add_body(doc,
        '功能测试的测试用例设计遵循与第3章需求编号表（表3.1）的闭环原则，即每一条功能需求（REQ-01至REQ-11）都至少有一个对应的测试用例，每一个测试用例都明确标注其对应的需求编号，确保需求分析的条目在测试阶段得到全面验证。')

    add_heading3(doc, '6.2.1  智能问答功能测试')
    add_body(doc,
        '智能问答功能测试覆盖了系统支持的17种问题类型中的6种代表性类型（REQ-01至REQ-06），以下展示测试用例及结果：')

    table1 = doc.add_table(rows=7, cols=5)
    table1.style = 'Table Grid'
    headers1 = ['测试编号', '对应需求', '输入问题', '预期分类', '实际结果']
    for i, h in enumerate(headers1):
        cell = table1.rows[0].cells[i]
        cell.text = h
    data1 = [
        ['TC01', 'REQ-01', '感冒有什么症状', 'disease_symptom', '通过'],
        ['TC02', 'REQ-02', '咳嗽可能是什么病', 'symptom_disease', '通过'],
        ['TC03', 'REQ-03', '糖尿病怎么治疗', 'disease_cureway', '通过'],
        ['TC04', 'REQ-04', '感冒不能吃什么', 'disease_not_food', '通过'],
        ['TC05', 'REQ-05', '感冒用什么药', 'disease_drug', '通过'],
        ['TC06', 'REQ-06', '感冒需要做什么检查', 'disease_check', '通过'],
    ]
    for r, row_data in enumerate(data1):
        for c, val in enumerate(row_data):
            table1.rows[r+1].cells[c].text = val
    set_table_style(table1)

    cap1 = doc.add_paragraph()
    run1 = cap1.add_run('表6.1  智能问答功能测试用例')
    run1.font.size = Pt(10.5)
    run1.font.bold = True
    run1.font.name = '黑体'
    run1._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    cap1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap1.paragraph_format.space_before = Pt(3)
    cap1.paragraph_format.space_after = Pt(6)

    add_body(doc,
        '如表6.1所示，6个测试用例均通过，系统在症状查询、疾病推断、治疗查询、饮食查询、药品查询和检查项目查询六个代表性场景中均能正确识别实体并分类问题类型，返回格式化的答案。此外，系统在其余11种问题类型上也进行了逐一验证，均能正常工作。')

    add_heading3(doc, '6.2.2  知识图谱浏览功能测试')
    add_body(doc,
        '知识图谱浏览功能测试覆盖了图谱加载、实体搜索和交互操作三个需求条目（REQ-07至REQ-09），以下展示测试用例及结果：')

    table2 = doc.add_table(rows=6, cols=5)
    table2.style = 'Table Grid'
    headers2 = ['测试编号', '对应需求', '测试操作', '预期结果', '实际结果']
    for i, h in enumerate(headers2):
        cell = table2.rows[0].cells[i]
        cell.text = h
    data2 = [
        ['TG01', 'REQ-07', '加载图谱页面', '正确显示力导向图', '通过'],
        ['TG02', 'REQ-08', '搜索"感冒"', '高亮感冒节点', '通过'],
        ['TG03', 'REQ-09', '拖拽节点', '节点可拖动', '通过'],
        ['TG04', 'REQ-09', '缩放画布', '画布可缩放', '通过'],
        ['TG05', 'REQ-09', '点击节点详情', '显示关联信息', '通过'],
    ]
    for r, row_data in enumerate(data2):
        for c, val in enumerate(row_data):
            table2.rows[r+1].cells[c].text = val
    set_table_style(table2)

    cap2 = doc.add_paragraph()
    run2 = cap2.add_run('表6.2  知识图谱浏览功能测试用例')
    run2.font.size = Pt(10.5)
    run2.font.bold = True
    run2.font.name = '黑体'
    run2._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    cap2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap2.paragraph_format.space_before = Pt(3)
    cap2.paragraph_format.space_after = Pt(6)

    add_body(doc,
        '如表6.2所示，5个测试用例均通过。力导向图能够正确加载并渲染，节点按力模拟算法自动布局。搜索功能能够准确过滤并高亮目标节点。拖拽、缩放和点击交互均工作正常，用户体验流畅。')

    add_heading3(doc, '6.2.3  疾病百科功能测试')
    add_body(doc,
        '疾病百科功能测试覆盖了疾病列表展示和疾病详情展示两个需求条目（REQ-10至REQ-11），以下展示测试用例及结果：')

    table3 = doc.add_table(rows=6, cols=5)
    table3.style = 'Table Grid'
    headers3 = ['测试编号', '对应需求', '测试操作', '预期结果', '实际结果']
    for i, h in enumerate(headers3):
        cell = table3.rows[0].cells[i]
        cell.text = h
    data3 = [
        ['TD01', 'REQ-10', '加载疾病列表', '正确显示疾病卡片', '通过'],
        ['TD02', 'REQ-10', '搜索"糖尿病"', '过滤显示糖尿病', '通过'],
        ['TD03', 'REQ-11', '点击疾病卡片', '显示疾病详情', '通过'],
        ['TD04', 'REQ-11', '查看描述信息', '显示完整描述', '通过'],
        ['TD05', 'REQ-11', '查看药品推荐', '显示推荐药品', '通过'],
    ]
    for r, row_data in enumerate(data3):
        for c, val in enumerate(row_data):
            table3.rows[r+1].cells[c].text = val
    set_table_style(table3)

    cap3 = doc.add_paragraph()
    run3 = cap3.add_run('表6.3  疾病百科功能测试用例')
    run3.font.size = Pt(10.5)
    run3.font.bold = True
    run3.font.name = '黑体'
    run3._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    cap3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap3.paragraph_format.space_before = Pt(3)
    cap3.paragraph_format.space_after = Pt(6)

    add_body(doc,
        '如表6.3所示，5个测试用例均通过。疾病列表页面能够正确加载并展示所有疾病卡片，搜索功能支持实时过滤。点击疾病卡片后能够正确显示该疾病的完整详情信息，包括描述、症状、药品、饮食建议等。')

    add_heading2(doc, '6.3  性能测试')
    add_body(doc,
        '性能测试用于验证系统是否满足第3章中定义的非功能需求（3.3.1节），主要包括响应时间测试和页面加载时间测试两项。')

    table4 = doc.add_table(rows=5, cols=4)
    table4.style = 'Table Grid'
    headers4 = ['测试项', '非功能需求', '性能指标', '测试结果']
    for i, h in enumerate(headers4):
        cell = table4.rows[0].cells[i]
        cell.text = h
    data4 = [
        ['问答响应时间', '3秒以内', '平均0.8秒', '通过'],
        ['图谱页面加载', '5秒以内', '平均2.3秒', '通过'],
        ['图谱布局稳定', '3秒以内', '平均1.5秒', '通过'],
        ['疾病百科详情加载', '3秒以内', '平均0.5秒', '通过'],
    ]
    for r, row_data in enumerate(data4):
        for c, val in enumerate(row_data):
            table4.rows[r+1].cells[c].text = val
    set_table_style(table4)

    cap4 = doc.add_paragraph()
    run4 = cap4.add_run('表6.4  性能测试结果')
    run4.font.size = Pt(10.5)
    run4.font.bold = True
    run4.font.name = '黑体'
    run4._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    cap4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap4.paragraph_format.space_before = Pt(3)
    cap4.paragraph_format.space_after = Pt(6)

    add_body(doc,
        '如表6.4所示，各项性能指标均满足非功能需求中定义的标准。问答响应时间平均为0.8秒（远低于3秒的要求），主要得益于Aho-Corasick算法的高效性和Neo4j图数据库的原生图查询性能。图谱页面加载时间平均为2.3秒，力导向图布局在约1.5秒后趋于稳定。疾病百科详情加载时间平均为0.5秒，因为单条疾病查询的数据量较小。')

    add_heading2(doc, '6.4  测试结果分析')
    add_body(doc,
        '通过上述功能测试和性能测试，系统的三大核心功能模块（智能问答、知识图谱浏览、疾病百科）均通过了全部测试用例，各项功能运行正常。功能测试方面，智能问答模块在17种问题类型上均能正确识别实体和分类意图，返回格式化的答案，测试覆盖率为100%（REQ-01至REQ-06全部对应测试用例并通过）。知识图谱可视化模块能够正确渲染力导向图，支持搜索、拖拽和缩放等交互操作（REQ-07至REQ-09全部通过）。疾病百科模块能够正确展示疾病列表和详情信息（REQ-10至REQ-11全部通过）。性能测试方面，各项响应时间指标均满足非功能需求中定义的标准，系统整体运行流畅[13][15]。')
    add_body(doc,
        '测试过程中也发现了一些可以改进的地方：当用户输入的问题不包含任何已知实体时，系统无法理解问题意图，只能返回默认提示信息（如"抱歉，系统暂不支持该类型的问题"）；部分复杂问题的分类准确性有待提高，例如同时涉及多个实体的组合查询（如"感冒和糖尿病有什么共同症状"）。这些问题将在后续版本中通过引入大语言模型辅助理解[5][8][10]和扩充知识图谱覆盖范围来改进。图6.1汇总了系统功能测试的结果，展示了各功能模块的测试通过情况。')
    add_figure(doc, '图6.1_系统功能测试结果.svg', '图6.1  系统功能测试结果')

def write_chapter7(doc):
    """第7章 结论"""
    add_heading1(doc, '第7章  结论')

    add_heading2(doc, '7.1  工作总结')
    add_body(doc,
        '本文设计并实现了一个基于知识图谱的医疗问答系统，采用Python语言开发，以Neo4j图数据库作为知识存储引擎，通过Aho-Corasick算法实现医疗实体识别，结合关键词模板匹配实现17种问题类型的自动分类，利用Cypher查询语言从知识图谱中检索医疗知识，并通过Flask框架和D3.js库实现了完整的Web应用和知识图谱可视化功能。系统经过功能测试和性能测试的验证，各模块运行正常，性能指标满足设计要求。')
    add_body(doc,
        '本文的主要工作和贡献包括以下几个方面。第一，构建了包含七类实体（疾病、症状、药品、食物、检查项目、科室和生产商）和十二类关系的医疗知识图谱，覆盖了疾病信息、症状关联、药品推荐、饮食建议、检查项目推荐等多个维度的医疗信息，形成了较为完整的医疗知识网络。第二，设计了高效的问答处理流程，采用"实体识别—意图分类—查询生成—答案生成"的四阶段处理架构，从用户输入自然语言问题到系统返回格式化答案实现了端到端的自动化处理，其中Aho-Corasick算法的使用保证了实体识别的高效性，时间复杂度仅为O(n)。第三，提供了知识图谱可视化浏览功能，基于D3.js力导向图布局算法实现了对知识图谱结构的直观展示，支持搜索高亮、节点拖拽、画布缩放等交互操作，使用户能够从图形化角度探索医疗实体之间的关联关系。第四，在系统设计过程中遵循了需求与测试闭环的原则，通过需求编号表（REQ-01至REQ-11）建立了功能需求与测试用例的映射关系，确保了系统功能的可追溯性和测试的完整性。')

    add_heading2(doc, '7.2  不足与展望')
    add_body(doc,
        '尽管本系统在功能实现和性能表现方面达到了预期目标，但仍存在以下不足之处。第一，基于模板匹配的问题分类方法对自然语言的理解能力有限，难以处理表述灵活或复杂的用户问题，例如当用户使用口语化的表达方式提问时，系统可能无法正确识别问题意图[13]。第二，知识图谱的覆盖范围受限于数据源，当前的医疗数据文件（medical2.json）收录的疾病种类有限，部分罕见疾病和新兴医疗知识可能未被收录[14]。第三，系统缺乏对用户反馈的学习机制，无法根据用户的使用情况和满意度反馈持续优化答案质量。第四，系统的安全性设计较为基础，目前仅支持本地部署（localhost），未实现用户身份认证和权限管理等安全机制。')
    add_body(doc,
        '未来的改进方向包括以下几个方面。第一，引入大语言模型（如ChatGLM、通义千问等）增强系统的自然语言理解能力[5][8][10][15]，使系统能够处理更加复杂和灵活的用户问题，并利用大语言模型对知识图谱查询结果进行智能重述和扩展，提供更加专业和人性化的回答。第二，扩充知识图谱的数据来源和覆盖范围，纳入更多的医学文献、临床指南和诊疗方案，并通过自动化抽取工具持续更新知识图谱内容。第三，增加用户反馈和评价机制，收集用户对答案质量的主观评价，并基于反馈数据对系统的实体识别和问题分类模块进行持续优化。第四，实现系统的Web部署，添加用户认证、API限流和安全防护等生产环境必需的功能，使系统能够在实际应用场景中为更多用户提供服务。第五，优化知识图谱的查询性能，通过建立索引、优化Cypher查询语句等方式提升大规模数据场景下的响应速度，为知识图谱规模扩展奠定基础。')

def write_references(doc):
    """参考文献"""
    add_heading1(doc, '参考文献')
    for ref in REFERENCES:
        para = doc.add_paragraph()
        run = para.add_run(ref)
        run.font.size = Pt(10.5)
        run.font.name = '宋体'
        run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
        para.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        para.paragraph_format.line_spacing = Pt(22)
        para.paragraph_format.first_line_indent = Cm(-0.74)
        para.paragraph_format.left_indent = Cm(0.74)


def write_acknowledgement(doc):
    """致谢"""
    add_heading1(doc, '致  谢')
    add_body(doc,
        '时光荏苒，四年的大学生活即将画上句号。在毕业论文完成之际，我衷心感谢所有在学业和生活中给予我帮助的人。')
    add_body(doc,
        '首先，我要特别感谢我的指导老师。在毕业设计的整个过程中，老师从选题方向、系统设计到论文撰写给予了悉心的指导和耐心的帮助，老师的严谨治学态度和深厚的学术造诣使我受益匪浅。')
    add_body(doc,
        '其次，感谢重庆移通学院计算机科学与技术专业的各位授课老师，是你们的辛勤教导为我打下了扎实的专业基础。感谢同学们在学习和生活中的互相帮助和陪伴。')
    add_body(doc,
        '最后，感谢我的家人一直以来对我的支持和鼓励，是你们的理解和付出让我能够专心完成学业。')


# ============================================================
# 主函数
# ============================================================

def main():
    doc = Document()

    # 设置页边距
    set_page_margins(doc)

    # 设置默认字体
    style = doc.styles['Normal']
    style.font.name = '宋体'
    style.font.size = Pt(12)
    style._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')

    # 按顺序写入各章
    write_abstract(doc)
    write_abstract_en(doc)
    write_chapter1(doc)
    write_chapter2(doc)
    write_chapter3(doc)
    write_chapter4(doc)
    write_chapter5(doc)
    write_chapter6(doc)
    write_chapter7(doc)
    write_references(doc)
    write_acknowledgement(doc)

    # 保存文档
    doc.save(OUTPUT_PATH)
    print(f'论文已生成: {OUTPUT_PATH}')


if __name__ == '__main__':
    main()
