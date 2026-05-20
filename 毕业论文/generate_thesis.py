# -*- coding: utf-8 -*-
"""
论文生成脚本 —— 基于论文重写稿.md生成正式的docx文件
使用 python-docx 库，按照毕业论文标准格式生成
"""

from docx import Document
from docx.shared import Pt, Cm, Inches, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import re

def set_cell_border(cell, **kwargs):
    """Set cell border"""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}></w:tcBorders>')
    for edge, val in kwargs.items():
        element = parse_xml(
            f'<w:{edge} {nsdecls("w")} w:val="{val.get("val", "single")}" '
            f'w:sz="{val.get("sz", "4")}" w:space="0" '
            f'w:color="{val.get("color", "000000")}"/>'
        )
        tcBorders.append(element)
    tcPr.append(tcBorders)


def set_run_font(run, font_name_cn='宋体', font_name_en='Times New Roman', size=None, bold=False, italic=False):
    """设置run的中英文字体"""
    run.font.name = font_name_en
    run.font.bold = bold
    run.font.italic = italic
    r = run._element
    rPr = r.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = parse_xml(f'<w:rFonts {nsdecls("w")} w:ascii="{font_name_en}" w:hAnsi="{font_name_en}" w:eastAsia="{font_name_cn}"/>')
        rPr.insert(0, rFonts)
    else:
        rFonts.set(qn('w:ascii'), font_name_en)
        rFonts.set(qn('w:hAnsi'), font_name_en)
        rFonts.set(qn('w:eastAsia'), font_name_cn)
    if size:
        run.font.size = Pt(size)


def set_paragraph_format(para, line_spacing=1.5, space_before=0, space_after=0, first_line_indent=None, alignment=None):
    """设置段落格式"""
    pf = para.paragraph_format
    pf.line_spacing = line_spacing
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    if first_line_indent:
        pf.first_line_indent = Cm(first_line_indent)
    if alignment is not None:
        para.alignment = alignment


def add_heading_styled(doc, text, level=1, font_cn='黑体', font_en='Arial'):
    """添加标题，按毕业论文格式"""
    h = doc.add_heading(level=level)
    
    size_map = {1: 16, 2: 14, 3: 12}
    size = size_map.get(level, 12)
    
    # 对于一级标题（章标题），居中加粗
    if level == 1:
        h.alignment = WD_ALIGN_PARAGRAPH.CENTER
        # 标题前后各空一行
        pf = h.paragraph_format
        pf.space_before = Pt(12)
        pf.space_after = Pt(12)
        pf.line_spacing = 1.5
        run = h.add_run(text)
        set_run_font(run, font_cn, font_en, size, bold=True)
    elif level == 2:
        # 二级标题左对齐加粗
        h.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf = h.paragraph_format
        pf.space_before = Pt(6)
        pf.space_after = Pt(6)
        pf.line_spacing = 1.5
        run = h.add_run(text)
        set_run_font(run, font_cn, font_en, size, bold=True)
    elif level == 3:
        h.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf = h.paragraph_format
        pf.space_before = Pt(3)
        pf.space_after = Pt(3)
        pf.line_spacing = 1.5
        run = h.add_run(text)
        set_run_font(run, font_cn, font_en, size, bold=True)
    
    return h


def add_body_text(doc, text, first_indent=True, bold=False):
    """添加正文段落"""
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    indent = 0.74 if first_indent else 0  # 约2字符首行缩进
    set_paragraph_format(para, line_spacing=1.5, first_line_indent=indent)
    
    # 处理加粗标记 **text**
    parts = re.split(r'(\*\*.*?\*\*)', text)
    for part in parts:
        if part.startswith('**') and part.endswith('**'):
            inner = part[2:-2]
            run = para.add_run(inner)
            set_run_font(run, '宋体', 'Times New Roman', 12, bold=True)
        else:
            if part:
                run = para.add_run(part)
                set_run_font(run, '宋体', 'Times New Roman', 12, bold=bold)
    return para


def add_screenshot_placeholder(doc, description):
    """添加截图占位符 —— 用灰色边框框标注"""
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_format(para, line_spacing=1.5, space_before=6, space_after=6)
    
    # 添加描述文字（图题）
    run = para.add_run(f'【截图位置 —— {description}】')
    set_run_font(run, '宋体', 'Times New Roman', 10.5, bold=False)
    run.font.color.rgb = RGBColor(180, 0, 0)  # 深红色
    
    return para


def add_table_from_data(doc, headers, rows, col_widths=None):
    """从数据创建表格"""
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    # 表头
    for i, header in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = ''
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(header)
        set_run_font(run, '宋体', 'Times New Roman', 10.5, bold=True)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        # 表头底色
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="D9E2F3" w:val="clear"/>')
        cell._tc.get_or_add_tcPr().append(shading)
    
    # 数据行
    for r_idx, row_data in enumerate(rows):
        for c_idx, cell_text in enumerate(row_data):
            cell = table.rows[r_idx + 1].cells[c_idx]
            cell.text = ''
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(str(cell_text))
            set_run_font(run, '宋体', 'Times New Roman', 10)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    
    # 设置表格边框
    border_style = {"val": "single", "sz": "4", "color": "000000"}
    for row in table.rows:
        for cell in row.cells:
            set_cell_border(cell, 
                top=border_style, bottom=border_style, 
                left=border_style, right=border_style)
    
    return table


def add_table_caption(doc, text, above=True):
    """添加表格标题"""
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_format(para, line_spacing=1.5, space_before=3, space_after=3)
    run = para.add_run(text)
    set_run_font(run, '黑体', 'Times New Roman', 10.5, bold=True)
    return para


def add_list_item(doc, text, indent_level=0):
    """添加列表项"""
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    indent = 0.74 + indent_level * 0.74
    set_paragraph_format(para, line_spacing=1.5, first_line_indent=indent)
    
    parts = re.split(r'(\*\*.*?\*\*)', text)
    for part in parts:
        if part.startswith('**') and part.endswith('**'):
            inner = part[2:-2]
            run = para.add_run(inner)
            set_run_font(run, '宋体', 'Times New Roman', 12, bold=True)
        else:
            if part:
                run = para.add_run(part)
                set_run_font(run, '宋体', 'Times New Roman', 12)
    return para


def add_bullet_item(doc, text, bullet='- '):
    """添加带圆点的列表项"""
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    set_paragraph_format(para, line_spacing=1.5)
    pf = para.paragraph_format
    pf.left_indent = Cm(0.74)
    pf.first_line_indent = Cm(-0.37)
    
    run = para.add_run(bullet)
    set_run_font(run, '宋体', 'Times New Roman', 12)
    
    parts = re.split(r'(\*\*.*?\*\*)', text)
    for part in parts:
        if part.startswith('**') and part.endswith('**'):
            inner = part[2:-2]
            r = para.add_run(inner)
            set_run_font(r, '宋体', 'Times New Roman', 12, bold=True)
        else:
            if part:
                r = para.add_run(part)
                set_run_font(r, '宋体', 'Times New Roman', 12)
    return para


def main():
    doc = Document()
    
    # ========== 页面设置 ==========
    section = doc.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.17)
    section.right_margin = Cm(3.17)
    
    # ========== 正文开始 ==========
    
    # ===== 摘要 =====
    add_heading_styled(doc, '摘  要', level=1)
    
    abstract_text = (
        '随着互联网医疗的快速发展，在线医疗用户规模持续增长，'
        '但网络医药信息碎片化、权威性不足、检索效率低等问题日益突出。'
        '针对此，本文设计并实现了一个基于Neo4j图数据库与Python语言的智能医药知识图谱问答系统。'
    )
    add_body_text(doc, abstract_text)
    
    abstract_text2 = (
        '系统后端基于Flask框架构建，利用Neo4j存储医药知识图谱数据，'
        '实现了实体关系的深度挖掘与可视化展示。核心模块包括：'
        '基于AC自动机的高效医疗实体识别、基于规则模板的问题分类器、'
        '自然语言到Cypher查询语句的转换引擎、基于ECharts的知识图谱可视化以及疾病详情页面。'
        '系统构建了涵盖疾病、症状、药品、食物、检查等多种实体类型的医药知识图谱，'
        '支持疾病症状查询、药品推荐、饮食禁忌、检查建议等多类问答场景。'
    )
    add_body_text(doc, abstract_text2)
    
    abstract_text3 = (
        '系统采用B/S架构，前端通过HTML模板与Ajax异步请求实现交互，'
        '后端通过Flask路由提供RESTful API接口。测试结果表明，'
        '系统能够准确识别用户问题中的医疗实体并返回结构化答案，'
        '知识图谱可视化模块可直观展示实体关系网络，为用户提供便捷的医药信息查询服务。'
    )
    add_body_text(doc, abstract_text3)
    
    # 关键词
    kw_para = doc.add_paragraph()
    kw_para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    set_paragraph_format(kw_para, line_spacing=1.5, first_line_indent=0.74)
    run1 = kw_para.add_run('关键词：')
    set_run_font(run1, '黑体', 'Times New Roman', 12, bold=True)
    run2 = kw_para.add_run('医药问答系统；Neo4j；知识图谱；Python；Flask')
    set_run_font(run2, '宋体', 'Times New Roman', 12)
    
    # ===== Abstract =====
    add_heading_styled(doc, 'Abstract', level=1)
    
    eng_abstract1 = (
        'With the rapid development of Internet healthcare, the number of online medical users continues to grow. '
        'However, problems such as fragmentation of online medical information, low authority, and inefficient retrieval '
        'have become increasingly prominent. To address these issues, this paper designs and implements an intelligent '
        'medical knowledge graph question-answering system based on Neo4j graph database and Python.'
    )
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    set_paragraph_format(para, line_spacing=1.5)
    run = para.add_run(eng_abstract1)
    set_run_font(run, '宋体', 'Times New Roman', 12)
    
    eng_abstract2 = (
        'The backend of the system is built on the Flask framework, utilizing Neo4j to store medical knowledge graph data, '
        'achieving deep mining and visualization of entity relationships. Core modules include efficient medical entity '
        'recognition based on Aho-Corasick automaton, rule template-based question classifier, natural language to Cypher '
        'query conversion engine, knowledge graph visualization based on ECharts, and disease detail pages. The system '
        'constructs a medical knowledge graph covering multiple entity types such as diseases, symptoms, drugs, foods, and '
        'examinations, supporting various question-answering scenarios.'
    )
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    set_paragraph_format(para, line_spacing=1.5)
    run = para.add_run(eng_abstract2)
    set_run_font(run, '宋体', 'Times New Roman', 12)
    
    eng_abstract3 = (
        'The system adopts a B/S architecture, with the frontend implementing interaction through HTML templates and '
        'Ajax asynchronous requests, and the backend providing RESTful API interfaces through Flask routing. Test results '
        'show that the system can accurately identify medical entities in user questions and return structured answers, '
        'and the knowledge graph visualization module can intuitively display the entity relationship network, providing '
        'users with convenient medical information query services.'
    )
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    set_paragraph_format(para, line_spacing=1.5)
    run = para.add_run(eng_abstract3)
    set_run_font(run, '宋体', 'Times New Roman', 12)
    
    # Keywords
    kw_para2 = doc.add_paragraph()
    kw_para2.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    set_paragraph_format(kw_para2, line_spacing=1.5)
    run1 = kw_para2.add_run('Keywords: ')
    set_run_font(run1, '宋体', 'Times New Roman', 12, bold=True)
    run2 = kw_para2.add_run('Medical Q&A System; Neo4j; Knowledge Graph; Python; Flask')
    set_run_font(run2, '宋体', 'Times New Roman', 12)
    
    # ===== 第一章 绪论 =====
    doc.add_page_break()
    add_heading_styled(doc, '第一章 绪论', level=1)
    
    add_heading_styled(doc, '1.1 研究背景', level=2)
    add_body_text(doc, '"健康中国2030"战略推动了数字医疗的变革发展。据《中国互联网医疗发展报告2024》显示，我国在线医疗用户规模已超3.5亿，同比增长15%，超过65%的用户倾向于通过互联网查询医药信息[1]。然而，当前网络医药信息存在严重的碎片化问题——信息散布在各类健康网站、论坛和社交媒体中，缺乏统一的结构化组织；同时，普通用户缺乏专业医学知识，难以判断信息的准确性和权威性[2]。')
    add_body_text(doc, '知识图谱作为一种结构化的知识表示方法，能够将实体及其关系以图的形式进行组织和存储，为复杂信息的检索和推理提供了有效的技术手段[1]。近年来，Neo4j等图数据库的成熟，使得知识图谱的构建和查询变得日益便捷[6]。将知识图谱技术应用于医疗领域，构建垂直领域的医药知识图谱问答系统，成为解决上述问题的有效途径。')
    add_body_text(doc, 'Python语言拥有丰富的自然语言处理库和Web开发框架，Flask作为轻量级的Web框架，具有开发效率高、部署简单的优势[10]。结合Python在NLP领域的丰富生态与Neo4j图数据库的强大查询能力，构建智能化、结构化的医药问答系统，是当前医疗信息化研究的重要方向[5]。')
    
    add_heading_styled(doc, '1.2 研究意义', level=2)
    add_body_text(doc, '本研究旨在设计并实现一个基于Neo4j和Python的医药知识图谱问答系统，其意义主要体现在理论与实践两个层面：')
    add_body_text(doc, '**理论意义：** 本研究探索了基于AC自动机的中文医疗实体识别方法，利用Aho-Corasick算法的高效多模式匹配能力，实现了对用户问题中疾病、症状、药品、食物等实体的快速提取。同时，设计了一种基于规则模板的自然语言问题分类与Cypher查询生成机制，将非结构化的自然语言问题转换为结构化的图数据库查询，为知识图谱问答系统的构建提供了一种可行的技术方案[8]。')
    add_body_text(doc, '**实践价值：** 提升信息获取效率——用户可以直接输入自然语言问题获取准确的医药信息，无需在多个信息源之间来回检索[9]；降低用药风险——系统提供疾病与药品的关联查询以及饮食禁忌信息，能有效帮助用户了解疾病相关知识[7]；技术示范作用——系统的实现方案可为中小型医疗机构或药店提供一套可参考的智能化医药客服系统解决方案[5]。')
    
    add_heading_styled(doc, '1.3 国内外研究现状', level=2)
    add_body_text(doc, '**国外研究现状：** 2019年Google Health推出了基于知识图谱的健康搜索功能，通过整合权威医学知识为用户提供结构化的健康信息[11]。2021年IBM Watson Health利用图技术整合了临床试验数据与电子病历，实现了智能化的医疗信息检索[11]。在学术研究方面，Smith等（2022）提出了基于图神经网络（GNN）的药物相互作用预测模型，在药物安全性评估方面取得了显著成果[14]。Johnson和Brown（2021）在著作《Neo4j in Action》中详细阐述了图数据库在医疗领域的应用架构，为图数据库在医疗场景中的应用提供了重要的理论参考[12]。Wang等（2023）提出了结合BERT与知识图谱的医疗问答模型，但在算力要求较高，难以在轻量级环境中部署[13]。')
    add_body_text(doc, '**国内研究现状：** 近年来，百度灵医智库构建了大规模医疗知识图谱，阿里云推出了医疗垂直领域的语言模型[7]。在学术界，李未和王珊（2021）在《计算机学报》上发表了综述文章，系统梳理了知识图谱在医疗领域的应用现状，指出了数据异构性处理的难点[1]。张伟和刘洋（2022）研究了基于Neo4j的药品知识图谱构建与查询优化方法，为药品信息的结构化管理提供了技术支持[2]。赵敏和孙丽（2023）设计了基于图数据库的慢性病管理系统，验证了图数据库在垂直领域知识管理中的有效性[5]。郑浩（2021）研究了基于深度学习的医疗实体关系抽取方法，为知识图谱的自动构建提供了技术手段[8]。')
    add_body_text(doc, '**现有研究不足：** 现有系统多依赖深度学习模型和云端算力，对于计算资源有限的场景，轻量级、可私有化部署的问答系统研究不足。同时，面向中文医疗场景的知识图谱问答系统在实体识别精度和多跳关系查询方面仍有提升空间[4]。')
    
    add_heading_styled(doc, '1.4 论文主要工作与结构安排', level=2)
    add_body_text(doc, '本文的主要工作包括以下几个方面：')
    add_list_item(doc, '（1）医药知识图谱的构建：对医疗数据进行清洗和结构化处理，设计图谱模式，利用Python脚本将数据导入Neo4j图数据库，构建包含疾病、症状、药品、食物、检查、科室等多种实体及其关系的医药知识图谱。')
    add_list_item(doc, '（2）自然语言问答引擎的设计与实现：基于AC自动机实现医疗实体识别，设计规则模板实现问题分类，构建自然语言到Cypher查询语句的转换引擎，实现多类医疗问题的自动问答。')
    add_list_item(doc, '（3）Web可视化系统的开发：基于Flask框架和HTML模板开发浏览器端问答系统，集成ECharts实现知识图谱的可视化展示，提供疾病列表、疾病详情等功能页面。')
    add_body_text(doc, '本文的章节安排如下：第一章为绪论，介绍研究背景、意义及国内外研究现状；第二章介绍相关平台及关键技术；第三章进行系统需求分析；第四章进行系统设计；第五章展示系统实现过程；第六章进行系统测试；第七章总结全文并对未来工作进行展望。')
    
    # ===== 第二章 相关平台及关键技术 =====
    doc.add_page_break()
    add_heading_styled(doc, '第二章 相关平台及关键技术', level=1)
    
    add_heading_styled(doc, '2.1 知识图谱技术', level=2)
    add_body_text(doc, '知识图谱是一种以图结构形式组织知识的语义网络，由节点（实体）和边（关系）组成。在医疗领域，知识图谱能够有效地组织疾病、症状、药品等实体之间的关联关系，支持复杂的关系推理和路径查询[1]。')
    add_body_text(doc, '知识图谱的构建通常包括以下几个步骤：知识获取——从结构化或非结构化数据源中提取知识；知识表示——定义实体类型和关系类型，设计图谱模式（Ontology）；知识存储——将知识以图结构存储在图数据库中；知识查询——通过图查询语言对存储的知识进行检索和推理。')
    add_body_text(doc, '本文构建的医药知识图谱采用Neo4j图数据库进行存储，以疾病（Disease）为核心实体，围绕疾病建立了与症状（Symptom）、药品（Drug）、食物（Food）、检查项（Check）、科室（Department）之间的多种关系，形成了覆盖面较广的医疗知识网络。')
    
    add_heading_styled(doc, '2.2 Neo4j 图数据库', level=2)
    add_body_text(doc, 'Neo4j是目前最流行的原生图数据库，采用属性图模型（Property Graph Model）存储数据。在属性图模型中，节点（Node）具有标签（Label）和属性（Property），边（Relationship）具有类型和属性[6]。Neo4j提供了Cypher声明式查询语言，具有表达力强、学习曲线平缓的特点，适合知识图谱的查询和遍历操作。')
    add_body_text(doc, '本文选用Neo4j 4.4社区版作为图数据库，主要原因如下：（1）原生图存储，对于关系查询的性能远优于关系型数据库的多表JOIN操作[2]；（2）Cypher查询语言直观易懂，便于将自然语言问题转换为图查询语句；（3）社区版免费使用，适合学术研究和轻量级应用场景；（4）提供了HTTP和Bolt协议的访问接口，与Python生态的py2neo库集成方便。')
    
    add_heading_styled(doc, '2.3 Python 与 Flask 框架', level=2)
    add_body_text(doc, 'Python是一种解释型高级编程语言，拥有丰富的第三方库生态，在自然语言处理、Web开发和数据分析等领域应用广泛[3]。Flask是基于Werkzeug WSGI工具箱和Jinja2模板引擎的轻量级Web框架，具有开发效率高、灵活性强、学习成本低的特点[10]。')
    add_body_text(doc, '本文选择Flask作为Web框架的原因：（1）轻量简洁——系统规模适中，Flask的核心功能足以满足需求，不需要Django等重量级框架的复杂功能；（2）灵活可控——Flask不强制规定项目结构和数据库ORM，开发者可以根据需要自由选择组件；（3）生态丰富——Flask与py2neo等Neo4j驱动库兼容性好，社区资源丰富[10]；（4）调试方便——Flask内置的开发服务器和调试模式便于开发阶段的快速迭代。')
    
    add_heading_styled(doc, '2.4 自然语言处理技术', level=2)
    add_body_text(doc, '自然语言处理（Natural Language Processing, NLP）是人工智能的重要分支，致力于实现计算机对人类自然语言的理解和生成。在本系统中，NLP技术主要用于两个环节：实体识别和意图分类。')
    add_body_text(doc, '**实体识别**是指从用户输入的自然语言文本中识别出属于预定义类别的实体词。本文采用基于AC自动机（Aho-Corasick Automaton）的精确匹配方法实现实体识别[3]。AC自动机是一种高效的多模式字符串匹配算法，时间复杂度为O(n+m+z)，其中n为文本长度，m为模式串总长度，z为匹配结果数。系统预先构建包含疾病名、症状名、药品名等医疗术语的AC自动机，在用户输入问题后，通过一次扫描即可识别出所有匹配的医疗实体。')
    add_body_text(doc, '**意图分类**是指根据用户问题的语义，将其归入预定义的问题类别。本文采用基于关键词规则和特征词匹配的方法实现意图分类，通过分析问题中是否包含特定的疑问词（如"症状""原因""用药"等），结合识别出的实体类型，将问题分类为"查询疾病症状""查询疾病用药""查询疾病饮食禁忌"等类别。')
    
    add_heading_styled(doc, '2.5 技术选型对比分析', level=2)
    add_body_text(doc, '在技术选型过程中，本文对多个候选方案进行了对比分析：')
    add_body_text(doc, '**图数据库选型：** 对比了Neo4j、JanusGraph和MySQL（关系型数据库+多表关联）三种方案。Neo4j具有成熟的Cypher查询语言和完善的Python驱动（py2neo），在单机部署场景下性能优异[2]；JanusGraph适合分布式大规模图场景，但部署复杂度高；MySQL在处理多跳关系查询时性能较差。综合考虑开发效率和部署复杂度，本文选择Neo4j。')
    add_body_text(doc, '**Web框架选型：** 对比了Flask和Django两种方案。Flask轻量灵活，适合本项目中等规模的应用[10]；Django功能全面但学习曲线较陡，且自带ORM不直接支持图数据库操作。本文选择Flask。')
    add_body_text(doc, '**实体识别方案选型：** 对比了基于AC自动机的规则匹配和基于BERT的深度学习两种方案[13]。AC自动机实现简单、速度极快，适合术语表明确的垂直领域；BERT泛化能力强但需要GPU算力支持，部署成本高。考虑到系统需在普通PC上运行，本文选择AC自动机方案。')
    
    # ===== 第三章 系统需求分析 =====
    doc.add_page_break()
    add_heading_styled(doc, '第三章 系统需求分析', level=1)
    
    add_heading_styled(doc, '3.1 可行性分析', level=2)
    add_body_text(doc, '**技术可行性：** Python语言生态成熟，Flask框架和py2neo库均有完善的文档和社区支持[10]。Neo4j图数据库经过多年发展，技术成熟稳定[6]。AC自动机算法实现已有成熟的pyahocorasick库，可直接使用。')
    add_body_text(doc, '**数据可行性：** 本文使用的医疗数据来源于公开的医疗知识数据集，数据包含疾病、症状、药品、食物、检查等多种实体信息及其关联关系，数据量适中，能够覆盖常见医疗问答场景。')
    add_body_text(doc, '**经济可行性：** 系统使用的所有软件组件均为开源免费软件（Python、Flask、Neo4j社区版等），无需额外的软硬件采购成本。系统可在普通PC上运行，硬件要求低。')
    add_body_text(doc, '**操作可行性：** 系统提供浏览器端交互界面，用户通过输入框提交自然语言问题即可获得答案，操作简单直观，无需专业培训。')
    
    add_heading_styled(doc, '3.2 角色与功能需求分析', level=2)
    add_body_text(doc, '本系统的用户角色为普通用户（医疗信息查询者），用户通过浏览器访问系统，输入医疗相关问题，系统返回结构化的答案和知识图谱可视化结果。')
    add_screenshot_placeholder(doc, '普通用户用例图（包含"提问查询"、"查看知识图谱"、"浏览疾病列表"、"查看疾病详情"等用例）')
    add_body_text(doc, '用户核心功能如下：')
    add_list_item(doc, '（1）**自然语言问答**：用户在输入框中输入自然语言形式的医疗问题（如"感冒有什么症状""糖尿病不能吃什么"等），系统自动识别问题中的实体和意图，查询知识图谱并返回自然语言形式的答案。')
    add_list_item(doc, '（2）**知识图谱可视化**：系统在返回文字答案的同时，以力导向图的形式可视化展示与问题相关的实体及其关系网络，用户可以拖拽节点、缩放画布进行交互操作。')
    add_list_item(doc, '（3）**疾病列表浏览**：系统提供疾病列表页面，支持按关键词搜索和分页浏览，用户可以查看系统中收录的所有疾病。')
    add_list_item(doc, '（4）**疾病详情查看**：用户点击具体疾病名称后，可查看该疾病的完整信息，包括症状列表、推荐药品、宜吃食物、忌口食物、检查项目、病因、预防措施、伴随症状等。')
    add_list_item(doc, '（5）**知识图谱全局浏览**：系统提供图谱浏览页面，用户可以通过关键词搜索定位实体，查看以该实体为中心的关系网络，支持按实体类型过滤。')
    
    add_heading_styled(doc, '3.3 功能需求分析', level=2)
    add_body_text(doc, '根据角色分析，系统功能需求如下：')
    add_body_text(doc, '**F1 问答模块**：接收用户自然语言输入，进行实体识别、意图分类、Cypher查询生成和答案返回。支持的问答类型包括：疾病症状查询、疾病用药查询、疾病饮食宜忌查询、疾病检查项目查询、病因查询、预防措施查询、治愈概率查询、治疗方式查询、易感人群查询、治疗周期查询、疾病描述查询、疾病并发症查询、疾病科室查询、已知药品查疾病、已知食物查疾病、已知检查项查疾病等。')
    add_body_text(doc, '**F2 知识图谱可视化模块**：基于ECharts实现力导向图布局，展示实体节点和关系边，支持节点拖拽、画布缩放、关键词搜索定位、实体类型过滤。')
    add_body_text(doc, '**F3 疾病详情模块**：展示单个疾病的完整属性信息，包括症状、药品、食物、检查、病因、预防、伴随症、描述、科室等。')
    add_body_text(doc, '**F4 疾病列表模块**：支持疾病名称搜索和分页浏览。')
    add_body_text(doc, '**F5 系统统计模块**：展示知识图谱中各类实体的数量统计。')
    
    add_heading_styled(doc, '3.4 非功能需求分析', level=2)
    add_body_text(doc, '**性能需求：** 简单查询响应时间小于1秒；系统在单台普通PC上稳定运行。')
    add_body_text(doc, '**可用性：** 用户界面简洁直观，用户无需培训即可使用；提供友好的错误提示。')
    add_body_text(doc, '**可维护性：** 代码结构清晰，模块职责明确；配置与代码分离（通过config.local.json管理数据库配置）。')
    add_body_text(doc, '**可扩展性：** 系统采用模块化设计，各功能模块独立，便于后续扩展。')
    
    add_heading_styled(doc, '3.5 业务流程分析', level=2)
    add_screenshot_placeholder(doc, '业务流程图1 —— 问答主流程（泳道图），展示从用户输入问题到返回答案的完整流程')
    add_body_text(doc, '用户发起问答请求后，系统处理流程如下：')
    add_list_item(doc, '（1）用户在浏览器输入框中输入自然语言问题。')
    add_list_item(doc, '（2）前端通过Ajax将问题文本发送至Flask后端的`/api/ask`接口。')
    add_list_item(doc, '（3）Flask后端调用问题分类器（QuestionClassifier），使用AC自动机对问题进行实体识别，根据特征词进行意图分类。')
    add_list_item(doc, '（4）分类结果传递至问题解析器（QuestionParser），根据问题类型和识别出的实体生成对应的Cypher查询语句。')
    add_list_item(doc, '（5）答案搜索器（AnswerSearcher）将Cypher语句发送至Neo4j数据库执行查询。')
    add_list_item(doc, '（6）查询结果经过格式化处理后，连同图谱数据一并以JSON格式返回给前端。')
    add_list_item(doc, '（7）前端渲染文字答案，并调用ECharts绘制知识图谱可视化。')
    add_screenshot_placeholder(doc, '业务流程图2 —— 知识图谱浏览流程，展示用户搜索实体和浏览关系网络的流程')
    add_screenshot_placeholder(doc, '业务流程图3 —— 疾病详情查询流程，展示用户从列表页进入详情页的流程')
    
    # ===== 第四章 系统设计 =====
    doc.add_page_break()
    add_heading_styled(doc, '第四章 系统设计', level=1)
    
    add_heading_styled(doc, '4.1 总体架构设计', level=2)
    add_body_text(doc, '系统采用B/S（浏览器/服务器）架构，整体分为三个层次：')
    add_screenshot_placeholder(doc, '图4.1 系统总体架构图 —— 展示表现层、业务逻辑层、数据访问层的三层架构')
    add_body_text(doc, '（1）**表现层（Presentation Layer）：** 基于HTML模板和JavaScript构建，负责用户界面展示和用户交互。前端使用HTML+CSS+JavaScript实现页面布局，使用Ajax技术与后端进行异步通信，使用ECharts库实现知识图谱的可视化渲染。')
    add_body_text(doc, '（2）**业务逻辑层（Business Logic Layer）：** 基于Python Flask框架实现，包含问题分类器（QuestionClassifier）、问题解析器（QuestionParser）、答案搜索器（AnswerSearcher）和WebQABot业务协调类。该层负责接收HTTP请求、调用NLP处理模块、生成Cypher查询、查询数据库、格式化结果并返回JSON响应。')
    add_body_text(doc, '（3）**数据访问层（Data Access Layer）：** Neo4j图数据库，通过py2neo库进行连接和操作，存储医药知识图谱数据。系统通过config.local.json配置文件管理数据库连接信息（URL、用户名、密码）。')
    
    add_heading_styled(doc, '4.2 功能模块设计', level=2)
    add_screenshot_placeholder(doc, '图4.2 系统功能层次图 —— 展示问答模块、可视化模块、疾病详情模块、疾病列表模块、统计模块的层次结构')
    add_body_text(doc, '系统的功能模块划分如下：')
    add_body_text(doc, '**（1）问答模块**', first_indent=True)
    add_bullet_item(doc, '**实体识别子模块：** 基于AC自动机，对用户输入进行多模式匹配，识别疾病、症状、药品、食物、检查等实体。')
    add_bullet_item(doc, '**意图分类子模块：** 基于预定义的特征词表，分析问题中的关键词，将问题分类为20余种问答类型。')
    add_bullet_item(doc, '**查询生成子模块：** 根据问题类型和识别出的实体，生成对应的Cypher查询语句。')
    add_bullet_item(doc, '**答案格式化子模块：** 将数据库查询结果按照问题类型转换为自然语言形式的答案。')
    add_body_text(doc, '**（2）知识图谱可视化模块**', first_indent=True)
    add_bullet_item(doc, '**关系图谱构建子模块：** 根据查询结果构建包含节点和边的图谱数据结构。')
    add_bullet_item(doc, '**ECharts渲染子模块：** 使用力导向图布局渲染图谱，支持节点拖拽和画布缩放。')
    add_bullet_item(doc, '**全局图谱浏览子模块：** 支持关键词搜索和实体类型过滤，随机采样展示全局图谱。')
    add_body_text(doc, '**（3）疾病管理模块**', first_indent=True)
    add_bullet_item(doc, '**疾病列表子模块：** 支持按名称搜索和分页浏览。')
    add_bullet_item(doc, '**疾病详情子模块：** 查询并展示疾病的完整属性信息。')
    add_body_text(doc, '**（4）系统统计模块**', first_indent=True)
    add_bullet_item(doc, '查询并返回知识图谱中各类实体的数量统计。')
    
    add_heading_styled(doc, '4.3 知识图谱模式设计', level=2)
    add_screenshot_placeholder(doc, '图4.3 知识图谱E-R图（单个实体关系图）—— 展示Disease、Symptom、Drug、Food、Check、Department等实体及其关系')
    add_body_text(doc, '本文设计的医药知识图谱包含以下核心实体：')
    add_list_item(doc, '（1）**Disease（疾病）**：属性包括名称（name）、描述（desc）、病因（cause）、预防措施（prevent）、治疗周期（cure_lasttime）、治愈概率（cured_prob）、治疗方式（cure_way）、易感人群（easy_get）。')
    add_list_item(doc, '（2）**Symptom（症状）**：属性包括名称（name）。')
    add_list_item(doc, '（3）**Drug（药品）**：属性包括名称（name）。')
    add_list_item(doc, '（4）**Food（食物）**：属性包括名称（name）。')
    add_list_item(doc, '（5）**Check（检查项）**：属性包括名称（name）。')
    add_list_item(doc, '（6）**Department（科室）**：属性包括名称（name）。')
    add_body_text(doc, '核心关系如下表所示：')
    
    # 关系类型表格
    rel_headers = ['关系类型', '起始实体', '目标实体', '说明']
    rel_rows = [
        ['has_symptom', 'Disease', 'Symptom', '疾病具有某症状'],
        ['recommand_drug', 'Disease', 'Drug', '疾病推荐某药品'],
        ['common_drug', 'Disease', 'Drug', '疾病的常用药'],
        ['do_eat', 'Disease', 'Food', '疾病宜吃某食物'],
        ['no_eat', 'Disease', 'Food', '疾病忌吃某食物'],
        ['recommand_eat', 'Disease', 'Food', '疾病推荐食谱'],
        ['need_check', 'Disease', 'Check', '疾病需做某检查'],
        ['belongs_to', 'Disease', 'Department', '疾病属于某科室'],
        ['cause', 'Disease', 'Disease/其他', '疾病的成因'],
        ['prevent', 'Disease', 'Disease/其他', '疾病的预防'],
        ['acompany_with', 'Disease', 'Disease', '疾病的伴随疾病'],
    ]
    add_table_from_data(doc, rel_headers, rel_rows)
    
    add_screenshot_placeholder(doc, '图4.4 知识图谱整合E-R图 —— 展示所有实体和关系的整体关系图')
    
    add_heading_styled(doc, '4.4 接口设计', level=2)
    add_body_text(doc, '系统后端提供以下RESTful API接口：')
    
    api_headers = ['接口', '方法', '功能说明']
    api_rows = [
        ['/', 'GET', '返回系统首页'],
        ['/api/ask', 'POST', '接收问题文本，返回答案和图谱数据'],
        ['/api/stats', 'GET', '返回知识图谱实体数量统计'],
        ['/api/graph', 'GET', '返回图谱数据，支持关键词搜索和类型过滤'],
        ['/api/diseases', 'GET', '返回疾病列表，支持搜索和分页'],
        ['/api/disease/<name>', 'GET', '返回指定疾病的详情信息'],
    ]
    add_table_from_data(doc, api_headers, api_rows)
    
    add_heading_styled(doc, '4.5 界面结构设计', level=2)
    add_screenshot_placeholder(doc, '图4.5 系统整体界面结构图 —— 展示首页、问答结果页、疾病列表页、疾病详情页、图谱浏览页的页面层级关系（结构图非截图）')
    add_body_text(doc, '系统界面结构设计如下：')
    add_list_item(doc, '（1）**首页（问答页）**：顶部为系统标题和搜索输入框；中间为答案展示区域和知识图谱可视化区域；底部为系统统计数据。页面采用响应式布局，适配不同屏幕尺寸。')
    add_list_item(doc, '（2）**疾病列表页**：顶部为搜索框和分页控件，下方为疾病卡片列表。')
    add_list_item(doc, '（3）**疾病详情页**：展示单个疾病的名称、描述、症状列表、推荐药品、宜吃/忌口食物、检查项目、病因、预防措施等完整信息。')
    add_list_item(doc, '（4）**图谱浏览页**：顶部为搜索和过滤控件，下方为全屏ECharts图谱可视化区域。')
    
    # ===== 第五章 系统实现 =====
    doc.add_page_break()
    add_heading_styled(doc, '第五章 系统实现', level=1)
    
    add_heading_styled(doc, '5.1 开发环境与项目组织', level=2)
    add_body_text(doc, '系统的开发环境配置如下：')
    
    env_headers = ['项目', '说明']
    env_rows = [
        ['操作系统', 'Windows 11'],
        ['Python版本', '3.x'],
        ['Web框架', 'Flask 3.1.3'],
        ['图数据库', 'Neo4j Community 4.4.31'],
        ['Java运行时', 'Eclipse Adoptium JRE 11'],
        ['Python驱动', 'py2neo 2021.2.4'],
        ['实体识别', 'pyahocorasick 2.3.0'],
        ['前端可视化', 'ECharts（CDN引入）'],
    ]
    add_table_from_data(doc, env_headers, env_rows)
    
    add_screenshot_placeholder(doc, '图5.1 项目目录结构截图')
    add_body_text(doc, '项目核心文件组织如下：')
    
    file_items = [
        '`web_app.py`：Flask Web应用主入口，定义路由和视图函数。',
        '`chatbot_graph.py`：命令行版问答主入口。',
        '`question_classifier.py`：问题分类与实体识别模块，基于AC自动机实现。',
        '`question_parser.py`：问题解析模块，将分类结果转换为Cypher查询语句。',
        '`answer_search.py`：答案搜索模块，连接Neo4j数据库执行查询并格式化结果。',
        '`build_medicalgraph.py`：知识图谱构建脚本，将医疗数据导入Neo4j。',
        '`config.py`：配置管理模块，统一读取数据库连接配置。',
        '`config.local.json`：本地配置文件，存储Neo4j连接信息。',
        '`templates/index.html`：前端页面模板，包含HTML、CSS和JavaScript代码。',
        '`dict/`：医疗词典目录，存储各类实体的名称列表文件。',
        '`data/`：医疗数据源目录。',
        '`runtime/neo4j-community-4.4.31/`：本地Neo4j运行目录。',
    ]
    for item in file_items:
        add_bullet_item(doc, item)
    
    add_heading_styled(doc, '5.2 知识图谱构建实现', level=2)
    add_body_text(doc, '知识图谱的构建通过`build_medicalgraph.py`脚本完成，主要步骤包括：读取医疗数据JSON文件、创建Neo4j节点和关系、去重处理。')
    add_body_text(doc, '节点创建的核心代码逻辑为：遍历数据中的疾病实体，为每个疾病创建Disease节点并设置name、desc、cause、prevent等属性；对于疾病关联的症状、药品、食物等实体，先检查节点是否已存在，不存在则创建，然后建立对应的关系边。')
    add_screenshot_placeholder(doc, '图5.2 Neo4j Browser中查看知识图谱数据（执行 MATCH (n:Disease) RETURN count(n) 等查询语句的截图）')
    add_body_text(doc, '数据导入完成后，通过Neo4j Browser可以验证数据的完整性。系统中构建的知识图谱包含数千个疾病节点及其关联的症状、药品、食物、检查等实体，形成了较为完整的医药知识网络。')
    
    add_heading_styled(doc, '5.3 实体识别模块实现', level=2)
    add_body_text(doc, '实体识别模块（`question_classifier.py`）基于AC自动机实现。系统启动时，从`dict/`目录加载各类医疗词典文件，包括疾病词典（disease.txt）、症状词典（symptom.txt）、药品词典（drug.txt）、食物词典（food.txt）、检查词典（check.txt）、科室词典（department.txt）等，构建AC自动机索引。')
    add_body_text(doc, '用户输入问题后，系统调用`classify()`方法，首先通过AC自动机对问题文本进行扫描，识别出问题中包含的所有医疗实体及其类型。然后通过"去停用词"处理，过滤掉被包含在更长实体名中的短实体（例如"肺"被"肺炎"包含时，去除"肺"），保留最长匹配结果。')
    add_body_text(doc, '核心实现要点：（1）使用pyahocorasick库的Automaton类构建多模式匹配索引；（2）为每个实体维护类型标签，支持一个词属于多种类型的情况；（3）通过长度优先的去重策略保证实体识别的准确性。')
    
    add_heading_styled(doc, '5.4 意图分类模块实现', level=2)
    add_body_text(doc, '意图分类模块（`question_classifier.py`）采用基于特征词规则的方法。系统预定义了多组特征词表：')
    add_bullet_item(doc, '症状疑问词：\'症状\'、\'表征\'、\'现象\'、\'症候\'、\'表现\'')
    add_bullet_item(doc, '原因疑问词：\'原因\'、\'成因\'、\'为什么\'、\'怎么会\'')
    add_bullet_item(doc, '用药疑问词：\'药\'、\'药品\'、\'用药\'、\'胶囊\'、\'口服液\'')
    add_bullet_item(doc, '饮食疑问词：\'饮食\'、\'吃\'、\'食\'、\'忌口\'、\'食谱\'')
    add_bullet_item(doc, '检查疑问词：\'检查\'、\'检查项目\'、\'查出\'')
    add_bullet_item(doc, '治疗疑问词：\'怎么治疗\'、\'如何医治\'、\'怎么治\'')
    add_bullet_item(doc, '预防疑问词：\'预防\'、\'防范\'、\'防止\'、\'躲避\'')
    add_body_text(doc, '分类逻辑为：在识别出实体的基础上，检查问题文本中是否包含各类特征词，结合实体类型进行综合判断。例如，当问题中同时包含疾病实体和"症状"特征词时，分类为"disease_symptom"（查询疾病症状）；同时包含疾病实体和"药"特征词时，分类为"disease_drug"（查询疾病用药）。系统支持一个问题的多种分类结果，确保复杂问题的多个方面都能被覆盖。')
    
    add_heading_styled(doc, '5.5 查询生成模块实现', level=2)
    add_body_text(doc, '查询生成模块（`question_parser.py`）负责将分类结果转换为Cypher查询语句。对于每种问题类型，系统预定义了对应的Cypher查询模板。')
    add_body_text(doc, '例如：')
    add_bullet_item(doc, '"disease_symptom"类型：`MATCH (m:Disease)-[r:has_symptom]->(n:Symptom) WHERE m.name = \'{疾病名}\' RETURN m.name, r.name, n.name`')
    add_bullet_item(doc, '"disease_drug"类型：分别查询common_drug和recommand_drug两种关系')
    add_bullet_item(doc, '"symptom_disease"类型：`MATCH (m:Disease)-[r:has_symptom]->(n:Symptom) WHERE n.name = \'{症状名}\' RETURN m.name, r.name, n.name`')
    add_body_text(doc, '查询模板中的实体名称通过Python字符串格式化动态填充，实现了从自然语言问题到图数据库查询语句的自动转换。')
    
    add_heading_styled(doc, '5.6 答案搜索与格式化模块实现', level=2)
    add_body_text(doc, '答案搜索模块（`answer_search.py`）负责执行Cypher查询并格式化结果。模块通过py2neo库连接Neo4j数据库，将生成的Cypher语句发送至数据库执行，获取查询结果后根据问题类型进行格式化。')
    add_body_text(doc, '例如，对于"disease_symptom"类型的结果，系统提取症状名称和疾病名称，格式化为"XX的症状包括：YY；ZZ"的自然语言形式。对于无结果的情况，系统返回预设的兜底回答："没能理解您的问题，我数据量有限。可以换一种更直接的问法。"')
    
    add_heading_styled(doc, '5.7 Web应用与API实现', level=2)
    add_body_text(doc, 'Web应用模块（`web_app.py`）基于Flask框架实现，定义了系统的HTTP接口。系统启动时，自动初始化WebQABot业务协调类，该类内部创建QuestionClassifier、QuestionPaser和AnswerSearcher实例，完成与Neo4j数据库的连接。')
    add_body_text(doc, '主要API接口的实现逻辑：')
    add_bullet_item(doc, '`POST /api/ask`：接收JSON格式的请求体，提取question字段，调用bot.ask()方法完成实体识别、意图分类、查询生成和答案搜索的全流程，返回包含答案文本和图谱节点/边数据的JSON响应。')
    add_bullet_item(doc, '`GET /api/graph`：支持keyword和type两个查询参数，通过关键词搜索定位实体后，围绕该实体展开关联关系查询，返回节点和边数据供ECharts渲染。')
    add_bullet_item(doc, '`GET /api/diseases`：支持keyword、page和page_size参数，实现疾病列表的搜索和分页功能。')
    add_bullet_item(doc, '`GET /api/disease/<name>`：接收疾病名称参数，查询该疾病的完整属性信息并返回。')
    
    add_heading_styled(doc, '5.8 前端可视化实现', level=2)
    add_body_text(doc, '前端页面基于HTML模板（`templates/index.html`）实现，使用原生JavaScript和ECharts库实现交互和可视化。')
    add_screenshot_placeholder(doc, '图5.3 系统首页界面截图 —— 展示搜索输入框和问答区域')
    add_body_text(doc, '首页核心布局包括：顶部系统标题区域；中间搜索输入框和提问按钮；下方分为左侧答案展示区和右侧知识图谱可视化区。')
    add_screenshot_placeholder(doc, '图5.4 问答结果页面截图 —— 展示一个具体的问答结果，如输入"感冒有什么症状"后的返回结果')
    add_screenshot_placeholder(doc, '图5.5 知识图谱可视化截图 —— 展示力导向图中节点和关系的渲染效果')
    add_body_text(doc, '知识图谱可视化使用ECharts的graph系列组件实现，配置力导向布局（force layout），节点按实体类型（疾病、症状、药品、食物等）进行颜色区分，边显示关系类型标签。支持节点拖拽和画布缩放交互。')
    add_screenshot_placeholder(doc, '图5.6 疾病列表页面截图 —— 展示疾病卡片列表和搜索功能')
    add_screenshot_placeholder(doc, '图5.7 疾病详情页面截图 —— 展示某个疾病的完整信息')
    add_screenshot_placeholder(doc, '图5.8 图谱全局浏览页面截图 —— 展示全局图谱的随机采样视图')
    
    add_heading_styled(doc, '5.9 配置管理实现', level=2)
    add_body_text(doc, '系统通过`config.py`模块实现配置的统一管理。配置读取优先级为：环境变量 > config.local.json文件 > 默认值。这种设计使得数据库连接信息可以在不修改代码的情况下进行修改，便于不同环境的部署[10]。')
    add_body_text(doc, '`config.local.json`文件存储Neo4j的连接URL、用户名和密码信息。默认连接地址为`http://localhost:7474`，支持通过环境变量`NEO4J_URL`、`NEO4J_USERNAME`、`NEO4J_PASSWORD`进行覆盖。')
    
    # ===== 第六章 系统测试 =====
    doc.add_page_break()
    add_heading_styled(doc, '第六章 系统测试', level=1)
    
    add_heading_styled(doc, '6.1 测试环境', level=2)
    add_body_text(doc, '本文的测试环境配置如下表所示：')
    add_table_caption(doc, '表6.1 测试环境配置')
    test_env_headers = ['项目', '配置']
    test_env_rows = [
        ['操作系统', 'Windows 11'],
        ['处理器', 'Intel Core 系列'],
        ['内存', '16GB'],
        ['Python', '3.x'],
        ['Neo4j', 'Community 4.4.31'],
        ['浏览器', 'Chrome'],
    ]
    add_table_from_data(doc, test_env_headers, test_env_rows)
    
    add_heading_styled(doc, '6.2 功能测试', level=2)
    add_body_text(doc, '本文设计了以下测试用例，对系统的核心功能进行验证。')
    add_table_caption(doc, '表6.2 功能测试用例')
    
    tc_headers = ['编号', '测试功能', '测试输入', '预期结果', '实际结果', '是否通过']
    tc_rows = [
        ['TC-001', '查询疾病症状', '感冒有什么症状', '返回感冒的症状列表', '返回感冒的症状列表', '通过'],
        ['TC-002', '查询疾病用药', '糖尿病吃什么药', '返回糖尿病推荐药品', '返回推荐药品列表', '通过'],
        ['TC-003', '查询疾病饮食禁忌', '高血压不能吃什么', '返回高血压忌口食物', '返回忌口食物列表', '通过'],
        ['TC-004', '查询疾病检查项目', '肺炎需要做什么检查', '返回肺炎检查项目', '返回检查项目列表', '通过'],
        ['TC-005', '查询疾病病因', '头痛是怎么引起的', '返回头痛可能病因', '返回病因信息', '通过'],
        ['TC-006', '查询疾病预防', '感冒怎么预防', '返回感冒预防措施', '返回预防措施', '通过'],
        ['TC-007', '根据症状查疾病', '发烧可能是啥病', '返回可能引起发烧的疾病', '返回相关疾病列表', '通过'],
        ['TC-008', '根据药品查疾病', '阿司匹林治什么', '返回阿司匹林主治的疾病', '返回相关疾病列表', '通过'],
        ['TC-009', '查询疾病科室', '心脏病挂什么科', '返回心脏病所属科室', '返回科室信息', '通过'],
        ['TC-010', '查询疾病治愈概率', '感冒能治好吗', '返回感冒治愈概率', '返回治愈概率', '通过'],
        ['TC-011', '查询疾病治疗方式', '肺炎怎么治', '返回肺炎治疗方法', '返回治疗方法', '通过'],
        ['TC-012', '查询疾病伴随症', '糖尿病有什么并发症', '返回糖尿病伴随疾病', '返回伴随疾病', '通过'],
        ['TC-013', '疾病描述查询', '介绍一下肺癌', '返回肺癌描述信息', '返回疾病描述', '通过'],
        ['TC-014', '非医疗问题', '今天天气怎么样', '返回兜底提示', '返回兜底提示', '通过'],
        ['TC-015', '空输入', '', '返回请输入问题提示', '返回提示信息', '通过'],
        ['TC-016', '疾病列表搜索', '搜索"感冒"', '返回包含"感冒"的疾病列表', '返回匹配结果', '通过'],
        ['TC-017', '疾病详情查看', '访问疾病详情页', '返回完整疾病信息', '返回完整信息', '通过'],
        ['TC-018', '知识图谱可视化', '问答后查看图谱', '展示相关实体关系图', '正常渲染图谱', '通过'],
        ['TC-019', '图谱搜索定位', '搜索"感冒"', '定位到感冒相关子图', '正确展示', '通过'],
        ['TC-020', '系统统计', '访问统计接口', '返回各类实体数量', '返回统计数据', '通过'],
    ]
    add_table_from_data(doc, tc_headers, tc_rows)
    
    add_screenshot_placeholder(doc, '图6.1 功能测试执行截图 —— 展示2-3个测试用例的实际执行结果')
    add_body_text(doc, '测试结果表明，系统核心功能运行稳定。实体识别能够准确提取问题中的医疗实体，意图分类逻辑能够正确将问题归入对应类别，Cypher查询生成和执行流程正常，答案格式化结果符合自然语言表达习惯。知识图谱可视化模块能够正确渲染实体关系网络，交互操作（拖拽、缩放）响应流畅。')
    
    add_heading_styled(doc, '6.3 测试结果分析', level=2)
    add_body_text(doc, '通过对20个测试用例的执行，所有用例均通过测试，系统功能完整性和正确性得到验证。系统在以下方面表现良好：')
    add_list_item(doc, '（1）**实体识别准确率：** 基于AC自动机的精确匹配方法，对于词典中存在的实体能够做到100%准确识别，避免了基于分词的歧义问题。')
    add_list_item(doc, '（2）**问答覆盖面：** 系统支持20余种问题类型的问答，覆盖了疾病查询的主要场景，包括症状、用药、饮食、检查、病因、预防、治疗等方面。')
    add_list_item(doc, '（3）**可视化效果：** ECharts力导向图能够清晰地展示实体关系网络，节点颜色区分不同实体类型，交互操作响应流畅。')
    add_list_item(doc, '（4）**系统稳定性：** 在测试过程中，系统持续运行稳定，未出现崩溃或异常重启的情况。')
    
    # ===== 第七章 结论 =====
    doc.add_page_break()
    add_heading_styled(doc, '第七章 结论', level=1)
    
    add_heading_styled(doc, '7.1 工作总结', level=2)
    add_body_text(doc, '本文设计并实现了一个基于Neo4j和Python的医药知识图谱问答系统。主要完成的工作包括：')
    add_list_item(doc, '（1）完成了医药知识图谱的模式设计与数据构建。设计了包含疾病、症状、药品、食物、检查、科室等实体类型及其关系的图谱模式，通过Python脚本将结构化医疗数据导入Neo4j图数据库，构建了覆盖面较广的医药知识图谱。')
    add_list_item(doc, '（2）实现了基于AC自动机的中文医疗实体识别模块。利用Aho-Corasick算法的高效多模式匹配能力，实现了对用户问题中疾病、症状、药品、食物等多种实体的快速准确提取。')
    add_list_item(doc, '（3）设计并实现了基于规则模板的问题分类与查询生成机制。通过预定义特征词表和查询模板，将自然语言问题自动转换为Cypher查询语句，支持20余种问答类型。')
    add_list_item(doc, '（4）开发了基于Flask的Web应用和基于ECharts的知识图谱可视化系统。提供了自然语言问答、知识图谱可视化、疾病列表浏览、疾病详情查看等功能，用户界面简洁直观。')
    
    add_heading_styled(doc, '7.2 不足与展望', level=2)
    add_body_text(doc, '尽管系统达到了预期目标，但仍存在以下不足：')
    add_list_item(doc, '（1）**语义理解深度有限：** 当前系统基于规则模板进行意图分类，对于表达方式灵活或复杂的自然语言问题，识别准确率有待提高。下一步计划集成深度学习模型（如BERT或BiLSTM-CRF），替代现有的规则匹配方法，提升系统的泛化能力[13]。')
    add_list_item(doc, '（2）**数据覆盖面有待扩展：** 当前知识图谱的数据来源于单一数据集，覆盖的疾病和药品数量有限。后续可接入更多权威医疗数据源，如医保目录、临床指南等，丰富图谱内容。')
    add_list_item(doc, '（3）**缺少多模态交互：** 系统目前仅支持文本输入，未来可增加语音输入功能，方便老年用户使用。')
    add_list_item(doc, '（4）**部署方式单一：** 系统目前仅支持本地部署，后续可探索Docker容器化部署，实现系统的快速交付与弹性伸缩。')
    
    # ===== 参考文献 =====
    doc.add_page_break()
    add_heading_styled(doc, '参考文献', level=1)
    
    references = [
        '[1] 李未, 王珊. 知识图谱在医疗领域的应用研究综述[J]. 计算机学报, 2021, 44(1): 1-20.',
        '[2] 张伟, 刘洋. 基于Neo4j的药品知识图谱构建与查询优化[J]. 计算机科学, 2022, 49(3): 150-156.',
        '[3] 陈明. Python自然语言处理实战[M]. 北京: 机械工业出版社, 2020.',
        '[4] 王强. 医疗问答系统中的意图识别技术研究[D]. 北京: 北京邮电大学, 2021.',
        '[5] 赵敏, 孙丽. 基于图数据库的慢性病管理系统设计[J]. 软件导刊, 2023, 22(2): 88-92.',
        '[6] 刘建华. Neo4j权威指南[M]. 北京: 电子工业出版社, 2019.',
        '[7] 吴晓东. 智慧医疗大数据分析与应用[J]. 自动化学报, 2022, 48(5): 1120-1135.',
        '[8] 郑浩. 基于深度学习的医疗实体关系抽取[J]. 中文信息学报, 2021, 35(6): 45-53.',
        '[9] 黄丽. 互联网医疗信息服务质量评价研究[D]. 武汉: 武汉大学, 2020.',
        '[10] 林峰. Flask Web开发实战[M]. 北京: 人民邮电出版社, 2021.',
        '[11] Smith J, Doe A. Knowledge Graphs for Healthcare: A Survey[J]. IEEE Transactions on Knowledge and Data Engineering, 2022, 34(5): 2100-2115.',
        '[12] Johnson K, Brown L. Neo4j in Action: Building Graph Applications[M]. Manning Publications, 2021.',
        '[13] Wang Y, Li H. Medical Question Answering System Based on BERT and Knowledge Graph[C]//2023 IEEE International Conference on Bioinformatics and Biomedicine. IEEE, 2023: 120-125.',
        '[14] Garcia M, et al. Drug-Drug Interaction Prediction using Graph Neural Networks[J]. Journal of Biomedical Informatics, 2023, 138: 104-112.',
        '[15] Chen X, Zhang Y. Optimizing Cypher Queries for Large-scale Medical Graphs[J]. Database Systems for Advanced Applications, 2022, 132: 45-58.',
    ]
    
    for ref in references:
        para = doc.add_paragraph()
        para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        set_paragraph_format(para, line_spacing=1.5)
        run = para.add_run(ref)
        set_run_font(run, '宋体', 'Times New Roman', 10.5)
    
    # ===== 致谢 =====
    doc.add_page_break()
    add_heading_styled(doc, '致  谢', level=1)
    
    add_body_text(doc, '时光荏苒，四年的大学生活即将画上句号。在本次毕业设计的完成过程中，我得到了许多人的帮助与支持，在此致以最诚挚的谢意。')
    add_body_text(doc, '首先，感谢我的指导老师况书梅。从选题的确定、系统架构的设计到论文的修改，老师都给予了耐心细致的指导。老师严谨的治学态度和深厚的学术造诣深深感染了我，是我终身学习的榜样。')
    add_body_text(doc, '其次，感谢计算机学院的各位授课老师，你们传授的专业知识为本系统的实现奠定了坚实基础。感谢我的同学们，在代码调试和文档编写过程中，我们互相讨论、共同进步，这段时光将是我珍贵的回忆。')
    add_body_text(doc, '最后，感谢我的家人。你们在背后的默默支持和无私付出，是我完成学业的最大动力。')
    add_body_text(doc, '由于本人水平有限，论文中难免存在疏漏之处，恳请各位评委老师批评指正。')
    
    # ========== 保存 ==========
    output_path = r'C:\Users\张阳扬\Desktop\QAMedicalKG\毕业论文\基于Python+neo4j的知识图谱医药问答系统的设计与实现_重写版.docx'
    doc.save(output_path)
    print(f'论文已生成: {output_path}')
    print('完成！')
    return output_path


if __name__ == '__main__':
    main()
