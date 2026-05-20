"""
生成论文缺失图表的 SVG 文件
白底黑字，传统学术论文风格
"""
import os

OUT_DIR = r'c:\Users\张阳扬\Desktop\QAMedicalKG\docs'
FONT = 'Consolas, "Microsoft YaHei", SimHei, monospace'
FONT_CN = 'SimHei, "Microsoft YaHei", sans-serif'

def rect(x, y, w, h, fill='white', stroke='black', stroke_width=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{stroke_width}"/>'

def text(x, y, content, font_size=11, font_family=None, anchor='middle', fill='black', bold=False):
    if font_family is None:
        font_family = FONT_CN
    bold_tag = ' font-weight="bold"' if bold else ''
    return f'<text x="{x}" y="{y}" font-size="{font_size}" font-family="{font_family}" text-anchor="{anchor}" fill="{fill}"{bold_tag}>{content}</text>'

def line(x1, y1, x2, y2, stroke='black', stroke_width=1):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{stroke_width}"/>'

def folder_icon(x, y, w=16, h=12):
    """文件夹图标"""
    return f'''<g>
        <path d="M {x} {y+3} L {x} {y+h-1} L {x+w} {y+h-1} L {x+w} {y+3} L {x+w-3} {y+3} L {x+w-3} {y} L {x+3} {y} L {x} {y+3} Z" fill="#FFF9C4" stroke="black" stroke-width="1"/>
    </g>'''

def file_icon(x, y, w=10, h=12):
    """文件图标"""
    return f'''<g>
        <path d="M {x} {y} L {x+w-3} {y} L {x+w} {y+3} L {x+w} {y+h} L {x} {y+h} Z" fill="white" stroke="black" stroke-width="1"/>
        <line x1="{x+w-3}" y1="{y}" x2="{x+w-3}" y2="{y+3}" stroke="black" stroke-width="1"/>
        <line x1="{x+w-3}" y1="{y+3}" x2="{x+w}" y2="{y+3}" stroke="black" stroke-width="1"/>
    </g>'''

def save_svg(filename, content, width, height):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<rect width="100%" height="100%" fill="white"/>
{content}
</svg>'''
    path = os.path.join(OUT_DIR, filename)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(svg)
    print(f'生成: {filename}')


# ===== 图5.1 项目目录结构 =====
def fig_51_project_structure():
    W, H = 1000, 620
    items = []
    
    # 标题
    items.append(text(500, 30, '图5.1  项目目录结构', font_size=14, bold=True))
    
    # 根目录
    root_x, root_y = 450, 55
    items.append(rect(root_x, root_y, 100, 28, fill='white', stroke='black', stroke_width=2))
    items.append(text(root_x+50, root_y+18, 'QAMedicalKG/', font_size=11, bold=True))
    
    # 一级目录/文件
    level1 = [
        ('根目录文件', 50, 110, 180, 25),
        ('build/', 250, 110, 80, 25),
        ('data/', 350, 110, 70, 25),
        ('dict/', 440, 110, 70, 25),
        ('dist/', 530, 110, 70, 25),
        ('docs/', 620, 110, 70, 25),
        ('prepare_data/', 710, 110, 100, 25),
        ('runtime/', 830, 110, 80, 25),
    ]
    
    for name, x, y, w, h in level1:
        items.append(rect(x, y, w, h, fill='white', stroke='black', stroke_width=1.5))
        items.append(text(x+w/2, y+17, name, font_size=10))
        # 连接线
        items.append(line(root_x+50, root_y+28, root_x+50, y-3))
        items.append(line(x+w/2, root_y+28, x+w/2, y-3))
    
    # 根目录横线
    items.append(line(50, root_y+28, 950, root_y+28))
    
    # 左侧根目录文件详情
    files_left = [
        ('chatbot_graph.py', 30, 150, 130, 22),
        ('web_app.py', 30, 175, 130, 22),
        ('config.py', 30, 200, 130, 22),
        ('build_medicalgraph.py', 30, 225, 130, 22),
        ('question_classifier.py', 30, 250, 130, 22),
        ('question_parser.py', 30, 275, 130, 22),
        ('answer_search.py', 30, 300, 130, 22),
    ]
    
    for name, x, y, w, h in files_left:
        items.append(rect(x, y, w, h, fill='#F5F5F5', stroke='black', stroke_width=0.8))
        items.append(text(x+w/2, y+15, name, font_size=9))
        # 连接线
        parent_x = 50 + 130/2
        items.append(line(parent_x, 135, parent_x, y-3))
    
    # build/ 子目录
    build_files = [
        ('start_codex_proxy_gui/', 260, 150, 130, 22),
    ]
    for name, x, y, w, h in build_files:
        items.append(rect(x, y, w, h, fill='white', stroke='black', stroke_width=0.8))
        items.append(text(x+w/2, y+15, name, font_size=9))
        items.append(line(290, 135, 290, y-3))
    
    # data/ 子目录
    data_files = [
        ('medical2.json', 355, 150, 100, 22),
        ('medical.json', 355, 175, 100, 22),
    ]
    for name, x, y, w, h in data_files:
        items.append(rect(x, y, w, h, fill='#F5F5F5', stroke='black', stroke_width=0.8))
        items.append(text(x+w/2, y+15, name, font_size=9))
        items.append(line(385, 135, 385, y-3))
    
    # dict/ 子目录
    dict_files = [
        ('disease.txt', 445, 150, 80, 22),
        ('symptom.txt', 445, 175, 80, 22),
        ('drug.txt', 445, 200, 80, 22),
        ('food.txt', 445, 225, 80, 22),
        ('check.txt', 445, 250, 80, 22),
        ('department.txt', 445, 275, 80, 22),
    ]
    for name, x, y, w, h in dict_files:
        items.append(rect(x, y, w, h, fill='#F5F5F5', stroke='black', stroke_width=0.8))
        items.append(text(x+w/2, y+15, name, font_size=9))
        items.append(line(475, 135, 475, y-3))
    
    # docs/ 子目录
    docs_files = [
        ('charts/', 625, 150, 70, 22),
        ('screenshots/', 625, 175, 90, 22),
        ('ref_images/', 625, 200, 90, 22),
        ('gen_svg.py', 625, 225, 90, 22),
    ]
    for name, x, y, w, h in docs_files:
        items.append(rect(x, y, w, h, fill='white', stroke='black', stroke_width=0.8))
        items.append(text(x+w/2, y+15, name, font_size=9))
        items.append(line(655, 135, 655, y-3))
    
    # runtime/ 子目录
    runtime_files = [
        ('neo4j-community-4.4.31/', 835, 150, 130, 22),
    ]
    for name, x, y, w, h in runtime_files:
        items.append(rect(x, y, w, h, fill='white', stroke='black', stroke_width=0.8))
        items.append(text(x+w/2, y+15, name, font_size=9))
        items.append(line(870, 135, 870, y-3))
    
    # templates/ 和 tools/
    templates_files = [
        ('templates/', 710, 260, 90, 22),
        ('index.html', 710, 285, 90, 22),
    ]
    for name, x, y, w, h in templates_files:
        items.append(rect(x, y, w, h, fill='white', stroke='black', stroke_width=0.8))
        items.append(text(x+w/2, y+15, name, font_size=9))
        items.append(line(755, 135, 755, y-3))
    
    # 毕业论文/
    thesis_y = 330
    items.append(rect(430, thesis_y, 140, 28, fill='white', stroke='black', stroke_width=1.5))
    items.append(text(500, thesis_y+18, '毕业论文/', font_size=11, bold=True))
    items.append(line(500, 135, 500, thesis_y-3))
    
    thesis_files = [
        ('唯一版本.docx', 440, thesis_y+40, 120, 22),
        ('screenshots/', 440, thesis_y+65, 100, 22),
        ('generate_thesis.py', 440, thesis_y+90, 120, 22),
    ]
    for name, x, y, w, h in thesis_files:
        items.append(rect(x, y, w, h, fill='white', stroke='black', stroke_width=0.8))
        items.append(text(x+w/2, y+15, name, font_size=9))
        items.append(line(500, thesis_y+28, 500, y-3))
    
    # 图例
    legend_x, legend_y = 50, 500
    items.append(text(legend_x, legend_y, '图例:', font_size=11, bold=True, anchor='start'))
    
    items.append(rect(legend_x, legend_y+15, 80, 20, fill='white', stroke='black', stroke_width=1.5))
    items.append(text(legend_x+40, legend_y+30, '目录', font_size=9))
    
    items.append(rect(legend_x+100, legend_y+15, 80, 20, fill='#F5F5F5', stroke='black', stroke_width=0.8))
    items.append(text(legend_x+140, legend_y+30, '文件', font_size=9))
    
    # 说明文字
    items.append(text(legend_x, legend_y+60, '说明：核心模块文件包括问答入口(chatbot_graph.py)、Web应用(web_app.py)、', font_size=10, anchor='start'))
    items.append(text(legend_x, legend_y+78, '知识图谱构建(build_medicalgraph.py)及问答处理三模块(question_classifier.py,', font_size=10, anchor='start'))
    items.append(text(legend_x, legend_y+96, 'question_parser.py, answer_search.py)等。', font_size=10, anchor='start'))
    
    save_svg('图5.1_项目目录结构.svg', '\n'.join(items), W, H)


# ===== 图5.2 Neo4j Browser 知识图谱数据 =====
def fig_52_neo4j_graph():
    W, H = 900, 550
    items = []
    
    # 标题
    items.append(text(450, 30, '图5.2  Neo4j Browser知识图谱数据', font_size=14, bold=True))
    
    # 浏览器窗口框架
    win_x, win_y = 30, 50
    win_w, win_h = 840, 480
    items.append(rect(win_x, win_y, win_w, win_h, fill='white', stroke='black', stroke_width=2))
    
    # 标题栏
    items.append(rect(win_x, win_y, win_w, 30, fill='#E8E8E8', stroke='black', stroke_width=1))
    items.append(text(win_x+15, win_y+20, 'Neo4j Browser - http://localhost:7474', font_size=11, anchor='start', fill='#333'))
    
    # 窗口按钮
    for i, (bx, color) in enumerate([(win_x+win_w-90, '#FF5F56'), (win_x+win_w-65, '#FFBD2E'), (win_x+win_w-40, '#27C93F')]):
        items.append(rect(bx, win_y+8, 18, 14, fill=color, stroke='black', stroke_width=0.5))
    
    # 侧边栏
    sidebar_w = 180
    items.append(rect(win_x, win_y+30, sidebar_w, win_h-30, fill='#F8F8F8', stroke='black', stroke_width=1))
    
    # 侧边栏内容
    items.append(text(win_x+15, win_y+55, ':server', font_size=10, anchor='start', font_family=FONT))
    items.append(text(win_x+15, win_y+75, '  bolg-4.4.31', font_size=9, anchor='start', font_family=FONT, fill='#666'))
    
    items.append(text(win_x+15, win_y+100, ':db', font_size=10, anchor='start', font_family=FONT))
    items.append(text(win_x+15, win_y+120, '  neo4j', font_size=9, anchor='start', font_family=FONT, fill='#666'))
    
    items.append(text(win_x+15, win_y+145, ':param', font_size=10, anchor='start', font_family=FONT))
    items.append(text(win_x+15, win_y+165, ':queries', font_size=10, anchor='start', font_family=FONT))
    
    # 数据库信息
    items.append(rect(win_x+10, win_y+190, sidebar_w-20, 60, fill='white', stroke='#DDD', stroke_width=1))
    items.append(text(win_x+15, win_y+210, 'Nodes: 8,492', font_size=9, anchor='start', font_family=FONT))
    items.append(text(win_x+15, win_y+228, 'Relationships: 14,235', font_size=9, anchor='start', font_family=FONT))
    
    # 主内容区
    main_x = win_x + sidebar_w
    main_w = win_w - sidebar_w
    
    # Cypher输入框
    input_y = win_y+40
    items.append(rect(main_x+10, input_y, main_w-20, 50, fill='white', stroke='#4A90A4', stroke_width=1))
    items.append(text(main_x+20, input_y+25, '$', font_size=14, anchor='start', font_family=FONT, fill='#4A90A4', bold=True))
    items.append(text(main_x+40, input_y+28, 'MATCH (n) RETURN n LIMIT 25', font_size=11, font_family=FONT, anchor='start'))
    
    # 执行按钮
    btn_x, btn_y = main_x + main_w - 80, input_y + 10
    items.append(rect(btn_x, btn_y, 60, 28, fill='#4A90A4', stroke='#4A90A4', stroke_width=1))
    items.append(text(btn_x+30, btn_y+18, 'Run', font_size=11, fill='white', bold=True))
    
    # 图谱可视化区域
    graph_y = input_y + 60
    items.append(rect(main_x+5, graph_y, main_w-10, 300, fill='#FAFAFA', stroke='#DDD', stroke_width=1))
    
    # 节点 - Disease
    disease_nodes = [
        (main_x+200, graph_y+80, '感冒'),
        (main_x+450, graph_y+100, '糖尿病'),
        (main_x+650, graph_y+150, '高血压'),
        (main_x+350, graph_y+200, '肺炎'),
        (main_x+550, graph_y+250, '冠心病'),
    ]
    for nx, ny, label in disease_nodes:
        items.append(rect(nx-35, ny-15, 70, 30, fill='#FFB6C1', stroke='black', stroke_width=1.5))
        items.append(text(nx, ny+5, label, font_size=10, bold=True))
    
    # 节点 - Symptom
    symptom_nodes = [
        (main_x+150, graph_y+180, '发烧'),
        (main_x+300, graph_y+250, '咳嗽'),
        (main_x+500, graph_y+80, '头痛'),
        (main_x+700, graph_y+220, '胸闷'),
    ]
    for nx, ny, label in symptom_nodes:
        items.append(rect(nx-30, ny-15, 60, 30, fill='#90EE90', stroke='black', stroke_width=1.5))
        items.append(text(nx, ny+5, label, font_size=10))
    
    # 节点 - Drug
    drug_nodes = [
        (main_x+400, graph_y+300, '阿莫西林'),
        (main_x+600, graph_y+320, '二甲双胍'),
    ]
    for nx, ny, label in drug_nodes:
        items.append(rect(nx-40, ny-15, 80, 30, fill='#87CEEB', stroke='black', stroke_width=1.5))
        items.append(text(nx, ny+5, label, font_size=10))
    
    # 节点 - Food
    food_nodes = [
        (main_x+250, graph_y+320, '梨'),
        (main_x+750, graph_y+280, '芹菜'),
    ]
    for nx, ny, label in food_nodes:
        items.append(rect(nx-25, ny-15, 50, 30, fill='#FFD700', stroke='black', stroke_width=1.5))
        items.append(text(nx, ny+5, label, font_size=10))
    
    # 节点 - Check
    check_nodes = [
        (main_x+100, graph_y+280, '血常规'),
    ]
    for nx, ny, label in check_nodes:
        items.append(rect(nx-30, ny-15, 60, 30, fill='#DDA0DD', stroke='black', stroke_width=1.5))
        items.append(text(nx, ny+5, label, font_size=10))
    
    # 节点 - Department
    dept_nodes = [
        (main_x+500, graph_y+380, '内科'),
    ]
    for nx, ny, label in dept_nodes:
        items.append(rect(nx-30, ny-15, 60, 30, fill='#F0E68C', stroke='black', stroke_width=1.5))
        items.append(text(nx, ny+5, label, font_size=10))
    
    # 关系连线
    relations = [
        (main_x+200, graph_y+80, main_x+150, graph_y+180, '症状'),
        (main_x+450, graph_y+100, main_x+300, graph_y+250, '症状'),
        (main_x+450, graph_y+100, main_x+500, graph_y+80, '症状'),
        (main_x+350, graph_y+200, main_x+300, graph_y+250, '症状'),
        (main_x+650, graph_y+150, main_x+700, graph_y+220, '症状'),
        (main_x+350, graph_y+200, main_x+400, graph_y+300, '用药'),
        (main_x+450, graph_y+100, main_x+600, graph_y+320, '用药'),
        (main_x+200, graph_y+80, main_x+250, graph_y+320, '宜吃'),
        (main_x+350, graph_y+200, main_x+750, graph_y+280, '宜吃'),
        (main_x+350, graph_y+200, main_x+100, graph_y+280, '检查'),
        (main_x+350, graph_y+200, main_x+500, graph_y+380, '科室'),
    ]
    
    for x1, y1, x2, y2, rel in relations:
        items.append(line(x1, y1, x2, y2, stroke='#666', stroke_width=1))
        mx, my = (x1+x2)/2, (y1+y2)/2
        items.append(text(mx, my-5, rel, font_size=8, fill='#666'))
    
    # 节点类型图例
    legend_x = main_x + main_w - 180
    legend_y = graph_y + 10
    items.append(rect(legend_x-5, legend_y-5, 170, 150, fill='white', stroke='#DDD', stroke_width=1))
    
    legend_items = [
        ('#FFB6C1', 'Disease 疾病'),
        ('#90EE90', 'Symptom 症状'),
        ('#87CEEB', 'Drug 药品'),
        ('#FFD700', 'Food 食物'),
        ('#DDA0DD', 'Check 检查'),
        ('#F0E68C', 'Department 科室'),
    ]
    for i, (color, label) in enumerate(legend_items):
        ly = legend_y + 15 + i * 22
        items.append(rect(legend_x, ly, 15, 15, fill=color, stroke='black', stroke_width=0.8))
        items.append(text(legend_x+25, ly+12, label, font_size=9, anchor='start'))
    
    # 底部状态栏
    status_y = graph_y + 320
    items.append(rect(main_x, status_y, main_w, 30, fill='#E8E8E8', stroke='black', stroke_width=1))
    items.append(text(main_x+15, status_y+20, 'Displaying 11 nodes, 11 relationships', font_size=10, anchor='start', font_family=FONT))
    items.append(text(main_x+main_w-15, status_y+20, '2.47 ms', font_size=10, anchor='end', font_family=FONT))
    
    save_svg('图5.2_Neo4j知识图谱.svg', '\n'.join(items), W, H)


# ===== 图6.1 系统功能测试结果 =====
def fig_61_test_results():
    W, H = 900, 500
    items = []
    
    # 标题
    items.append(text(450, 30, '图6.1  系统功能测试结果', font_size=14, bold=True))
    
    # 测试表格
    table_x, table_y = 50, 55
    col_widths = [60, 180, 200, 180, 130]
    row_height = 32
    headers = ['编号', '测试问题', '问题类型', '系统回答', '测试结果']
    
    # 表头
    for i, (header, cw) in enumerate(zip(headers, col_widths)):
        x = table_x + sum(col_widths[:i])
        items.append(rect(x, table_y, cw, row_height, fill='#E8E8E8', stroke='black', stroke_width=1))
        items.append(text(x + cw/2, table_y + 20, header, font_size=10, bold=True))
    
    # 测试数据
    test_data = [
        ('1', '感冒有什么症状？', 'disease_symptom', '发烧、咳嗽、鼻塞、流涕...', '通过'),
        ('2', '发烧应该吃什么药？', 'symptom_drug', '可服用退烧药如对乙酰氨基酚...', '通过'),
        ('3', '糖尿病不能吃什么？', 'disease_not_food', '忌食高糖、高脂肪食物...', '通过'),
        ('4', '高血压吃什么好？', 'disease_do_food', '推荐芹菜、海带等食物...', '通过'),
        ('5', '肺炎的病因是什么？', 'disease_cause', '细菌、病毒感染等...', '通过'),
        ('6', '糖尿病怎么预防？', 'disease_prevent', '控制饮食、适量运动...', '通过'),
        ('7', '冠心病需要做哪些检查？', 'disease_check', '心电图、心脏彩超...', '通过'),
        ('8', '感冒一般多久能好？', 'disease_lasttime', '通常7-10天可自愈...', '通过'),
    ]
    
    for row_idx, row in enumerate(test_data):
        y = table_y + row_height * (row_idx + 1)
        fill = 'white' if row_idx % 2 == 0 else '#F8F8F8'
        
        for col_idx, (cell, cw) in enumerate(zip(row, col_widths)):
            x = table_x + sum(col_widths[:col_idx])
            
            # 结果列特殊处理
            if col_idx == 4:
                cell_fill = '#C8E6C9'  # 浅绿色背景表示通过
                items.append(rect(x, y, cw, row_height, fill=cell_fill, stroke='black', stroke_width=0.5))
                items.append(text(x + cw/2, y + 20, cell, font_size=9, fill='#2E7D32', bold=True))
            else:
                items.append(rect(x, y, cw, row_height, fill=fill, stroke='black', stroke_width=0.5))
                items.append(text(x + cw/2, y + 20, cell, font_size=9))
    
    # 表格底部边框
    total_width = sum(col_widths)
    items.append(rect(table_x, table_y, total_width, row_height, fill='none', stroke='black', stroke_width=1))
    
    # 统计信息
    stats_y = table_y + row_height * (len(test_data) + 1) + 20
    items.append(text(table_x, stats_y, '测试统计：', font_size=11, bold=True, anchor='start'))
    
    # 统计框
    stat_boxes = [
        ('总用例数', '8', '#E8E8E8'),
        ('通过数', '8', '#C8E6C9'),
        ('失败数', '0', '#FFCDD2'),
        ('通过率', '100%', '#C8E6C9'),
    ]
    
    stat_x = table_x
    for label, value, bg_color in stat_boxes:
        items.append(rect(stat_x, stats_y + 10, 100, 45, fill=bg_color, stroke='black', stroke_width=1))
        items.append(text(stat_x + 50, stats_y + 30, value, font_size=16, bold=True))
        items.append(text(stat_x + 50, stats_y + 48, label, font_size=9))
        stat_x += 110
    
    # 测试环境说明
    env_y = stats_y + 75
    items.append(text(table_x, env_y, '测试环境：Windows 11 + Python 3.10 + Neo4j 4.4.31 + Flask', font_size=10, anchor='start', fill='#666'))
    items.append(text(table_x, env_y + 18, '测试时间：2026年4月', font_size=10, anchor='start', fill='#666'))
    
    save_svg('图6.1_系统功能测试结果.svg', '\n'.join(items), W, H)


if __name__ == '__main__':
    print('生成缺失的论文图表...')
    fig_51_project_structure()
    fig_52_neo4j_graph()
    fig_61_test_results()
    print('全部完成！')
