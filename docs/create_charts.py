# -*- coding: utf-8 -*-
"""
为论文创建所需的图表
使用 PIL 绘制简单的图表
"""
from PIL import Image, ImageDraw, ImageFont
import os

# 图表目录
chart_dir = r'C:\Users\张阳扬\Desktop\QAMedicalKG\docs\charts'
os.makedirs(chart_dir, exist_ok=True)

# 颜色配置
COLORS = {
    'header': (52, 73, 94),      # 深蓝色
    'user': (46, 204, 113),       # 绿色
    'system': (155, 89, 182),     # 紫色
    'data': (52, 152, 219),       # 蓝色
    'arrow': (127, 140, 141),     # 灰色
    'bg': (255, 255, 255),        # 白色
    'border': (41, 128, 185),     # 边框蓝
    'light_blue': (214, 234, 248),
    'light_green': (213, 245, 227),
    'light_purple': (232, 218, 239),
    'light_orange': (255, 235, 217),
}

def load_font(size=14):
    """加载中文字体"""
    try:
        return ImageFont.truetype("simsun.ttc", size)
    except:
        try:
            return ImageFont.truetype("msyh.ttc", size)
        except:
            return ImageFont.truetype("C:/Windows/Fonts/simhei.ttf", size)

def draw_rounded_rect(draw, xy, radius, fill, outline=None):
    """绘制圆角矩形"""
    x1, y1, x2, y2 = xy
    draw.rectangle([x1+radius, y1, x2-radius, y2], fill=fill, outline=outline)
    draw.rectangle([x1, y1+radius, x2, y2-radius], fill=fill, outline=outline)
    draw.pieslice([x1, y1, x1+2*radius, y1+2*radius], 180, 270, fill=fill, outline=outline)
    draw.pieslice([x2-2*radius, y1, x2, y1+2*radius], 270, 360, fill=fill, outline=outline)
    draw.pieslice([x1, y2-2*radius, x1+2*radius, y2], 90, 180, fill=fill, outline=outline)
    draw.pieslice([x2-2*radius, y2-2*radius, x2, y2], 0, 90, fill=fill, outline=outline)

def draw_arrow(draw, start, end, color):
    """绘制箭头"""
    draw.line([start, end], fill=color, width=2)
    # 箭头头部
    import math
    dx = end[0] - start[0]
    dy = end[1] - start[1]
    length = math.sqrt(dx*dx + dy*dy)
    if length == 0:
        return
    dx, dy = dx/length, dy/length
    arrow_size = 8
    # 简化的箭头
    draw.point(end, fill=color)

def create_usecase_diagram():
    """创建普通用户用例图"""
    width, height = 1000, 500
    img = Image.new('RGB', (width, height), COLORS['bg'])
    draw = ImageDraw.Draw(img)
    font = load_font(16)
    font_bold = load_font(18)
    
    # 标题
    draw.text((400, 20), "图3.1 普通用户用例图", fill=COLORS['header'], font=font_bold)
    
    # 用户（左侧）
    user_x, user_y = 100, 250
    draw.ellipse([user_x-40, user_y-50, user_x+40, user_y+50], fill=COLORS['user'], outline=(0,0,0))
    draw.text((user_x-25, user_y-8), "用户", fill=(255,255,255), font=font)
    
    # 用例（中间和右侧）
    cases = [
        ("提问查询", 400, 100),
        ("查看知识图谱", 400, 220),
        ("浏览疾病列表", 400, 340),
        ("查看疾病详情", 650, 340),
    ]
    
    for name, x, y in cases:
        draw_rounded_rect(draw, [x-80, y-25, x+80, y+25], 15, COLORS['light_blue'], COLORS['border'])
        draw.text((x-50, y-10), name, fill=COLORS['header'], font=font)
        
        # 连接线和箭头
        draw.line([user_x+40, user_y, x-80, y], fill=COLORS['arrow'], width=2)
    
    # 疾病详情的关联
    draw.line([480, 340, 570, 340], fill=COLORS['arrow'], width=2)
    
    img.save(os.path.join(chart_dir, 'usecase.png'), 'PNG')
    print("[OK] usecase.png")

def create_flowchart_1():
    """创建业务流程图1 - 问答复流程"""
    width, height = 1200, 500
    img = Image.new('RGB', (width, height), COLORS['bg'])
    draw = ImageDraw.Draw(img)
    font = load_font(14)
    font_bold = load_font(18)
    
    draw.text((450, 20), "图3.2 业务流程图1 - 问答复流程", fill=COLORS['header'], font=font_bold)
    
    # 泳道
    swimlanes = [
        ("用户层", 50, COLORS['light_green']),
        ("业务逻辑层", 450, COLORS['light_blue']),
        ("数据层", 850, COLORS['light_purple']),
    ]
    
    for name, x, color in swimlanes:
        draw.rectangle([x, 60, x+350, 450], fill=color, outline=COLORS['border'])
        draw.text((x+10, 70), name, fill=COLORS['header'], font=font)
    
    # 流程步骤
    steps = [
        # (文本, x, y, 泳道)
        ("输入问题", 200, 150, 0),
        ("提交查询", 200, 250, 0),
        ("问题分类", 600, 150, 1),
        ("实体识别", 600, 250, 1),
        ("Neo4j查询", 1000, 200, 2),
        ("返回结果", 200, 350, 0),
    ]
    
    for text, x, y, lane in steps:
        lane_x = swimlanes[lane][1]
        draw_rounded_rect(draw, [x-50, y-20, x+50, y+20], 10, (255,255,255), COLORS['border'])
        draw.text((x-35, y-10), text, fill=COLORS['header'], font=font)
        
        # 箭头
        if lane == 0 and y == 150:
            draw.line([200, 170, 200, 230], fill=COLORS['arrow'], width=2)
        elif lane == 0 and y == 250:
            draw.line([200, 270, 550, 270], fill=COLORS['arrow'], width=2)
            draw.line([550, 270, 550, 170], fill=COLORS['arrow'], width=2)
        elif lane == 1 and y == 150:
            draw.line([600, 170, 600, 230], fill=COLORS['arrow'], width=2)
        elif lane == 1 and y == 250:
            draw.line([600, 270, 950, 270], fill=COLORS['arrow'], width=2)
            draw.line([950, 270, 950, 220], fill=COLORS['arrow'], width=2)
        elif lane == 2 and y == 200:
            draw.line([1000, 220, 800, 220], fill=COLORS['arrow'], width=2)
            draw.line([800, 220, 800, 330], fill=COLORS['arrow'], width=2)
        elif lane == 0 and y == 350:
            draw.line([1000, 220, 300, 220], fill=COLORS['arrow'], width=2)
    
    img.save(os.path.join(chart_dir, 'flowchart1.png'), 'PNG')
    print("[OK] flowchart1.png")

def create_flowchart_2():
    """创建业务流程图2 - 知识图谱浏览流程"""
    width, height = 1200, 500
    img = Image.new('RGB', (width, height), COLORS['bg'])
    draw = ImageDraw.Draw(img)
    font = load_font(14)
    font_bold = load_font(18)
    
    draw.text((400, 20), "图3.3 业务流程图2 - 知识图谱浏览流程", fill=COLORS['header'], font=font_bold)
    
    # 泳道
    swimlanes = [
        ("用户层", 50, COLORS['light_green']),
        ("图谱服务", 450, COLORS['light_blue']),
        ("数据层", 850, COLORS['light_purple']),
    ]
    
    for name, x, color in swimlanes:
        draw.rectangle([x, 60, x+350, 450], fill=color, outline=COLORS['border'])
        draw.text((x+10, 70), name, fill=COLORS['header'], font=font)
    
    steps = [
        ("进入图谱页", 200, 150, 0),
        ("搜索实体", 200, 250, 0),
        ("获取节点", 600, 200, 1),
        ("查询Neo4j", 1000, 200, 2),
        ("渲染图谱", 600, 320, 1),
        ("展示结果", 200, 380, 0),
    ]
    
    for text, x, y, lane in steps:
        lane_x = swimlanes[lane][1]
        draw_rounded_rect(draw, [x-50, y-20, x+50, y+20], 10, (255,255,255), COLORS['border'])
        draw.text((x-35, y-10), text, fill=COLORS['header'], font=font)
    
    # 连接线
    draw.line([200, 170, 200, 230], fill=COLORS['arrow'], width=2)
    draw.line([200, 270, 550, 270], fill=COLORS['arrow'], width=2)
    draw.line([550, 270, 550, 220], fill=COLORS['arrow'], width=2)
    draw.line([600, 220, 600, 300], fill=COLORS['arrow'], width=2)
    draw.line([600, 340, 950, 340], fill=COLORS['arrow'], width=2)
    draw.line([950, 340, 950, 220], fill=COLORS['arrow'], width=2)
    draw.line([600, 340, 300, 340], fill=COLORS['arrow'], width=2)
    draw.line([300, 340, 300, 360], fill=COLORS['arrow'], width=2)
    
    img.save(os.path.join(chart_dir, 'flowchart2.png'), 'PNG')
    print("[OK] flowchart2.png")

def create_flowchart_3():
    """创建业务流程图3 - 疾病详情查询流程"""
    width, height = 1200, 500
    img = Image.new('RGB', (width, height), COLORS['bg'])
    draw = ImageDraw.Draw(img)
    font = load_font(14)
    font_bold = load_font(18)
    
    draw.text((400, 20), "图3.4 业务流程图3 - 疾病详情查询流程", fill=COLORS['header'], font=font_bold)
    
    swimlanes = [
        ("用户层", 50, COLORS['light_green']),
        ("疾病服务", 450, COLORS['light_blue']),
        ("数据层", 850, COLORS['light_purple']),
    ]
    
    for name, x, color in swimlanes:
        draw.rectangle([x, 60, x+350, 450], fill=color, outline=COLORS['border'])
        draw.text((x+10, 70), name, fill=COLORS['header'], font=font)
    
    steps = [
        ("进入疾病列表", 200, 150, 0),
        ("搜索/筛选", 200, 250, 0),
        ("获取列表", 600, 200, 1),
        ("查询数据库", 1000, 200, 2),
        ("点击详情", 200, 350, 0),
        ("加载详情", 600, 350, 1),
    ]
    
    for text, x, y, lane in steps:
        draw_rounded_rect(draw, [x-50, y-20, x+50, y+20], 10, (255,255,255), COLORS['border'])
        draw.text((x-35, y-10), text, fill=COLORS['header'], font=font)
    
    draw.line([200, 170, 200, 230], fill=COLORS['arrow'], width=2)
    draw.line([200, 270, 550, 270], fill=COLORS['arrow'], width=2)
    draw.line([550, 270, 550, 220], fill=COLORS['arrow'], width=2)
    draw.line([600, 220, 600, 330], fill=COLORS['arrow'], width=2)
    draw.line([600, 370, 300, 370], fill=COLORS['arrow'], width=2)
    draw.line([200, 370, 200, 330], fill=COLORS['arrow'], width=2)
    
    img.save(os.path.join(chart_dir, 'flowchart3.png'), 'PNG')
    print("[OK] flowchart3.png")

def create_architecture_diagram():
    """创建系统总体架构图"""
    width, height = 900, 550
    img = Image.new('RGB', (width, height), COLORS['bg'])
    draw = ImageDraw.Draw(img)
    font = load_font(14)
    font_bold = load_font(18)
    
    draw.text((300, 20), "图4.1 系统总体架构图", fill=COLORS['header'], font=font_bold)
    
    # 三层架构
    layers = [
        ("表现层（UI）", 50, COLORS['light_green']),
        ("业务逻辑层", 220, COLORS['light_blue']),
        ("数据访问层", 390, COLORS['light_purple']),
    ]
    
    for name, y, color in layers:
        draw_rounded_rect(draw, [50, y, 850, y+130], 15, color, COLORS['border'])
        draw.text((60, y+10), name, fill=COLORS['header'], font=font_bold)
        
        if y == 50:  # 表现层
            items = ["Web界面", "搜索组件", "可视化组件"]
        elif y == 220:  # 业务逻辑层
            items = ["问答引擎", "图谱服务", "数据服务", "实体识别"]
        else:  # 数据层
            items = ["Neo4j图数据库", "JSON数据源", "词典文件"]
        
        for i, item in enumerate(items):
            x = 150 + i * 200
            draw_rounded_rect(draw, [x, y+50, x+150, y+100], 10, (255,255,255), COLORS['border'])
            draw.text((x+10, y+65), item, fill=COLORS['header'], font=font)
    
    # 连接箭头
    for y in [180, 350]:
        draw.polygon([(425, y), (475, y), (450, y-15)], fill=COLORS['arrow'])
        draw.polygon([(425, y+20), (475, y+20), (450, y+35)], fill=COLORS['arrow'])
        draw.line([450, y, 450, y+20], fill=COLORS['arrow'], width=3)
    
    img.save(os.path.join(chart_dir, 'architecture.png'), 'PNG')
    print("[OK] architecture.png")

def create_function_hierarchy():
    """创建系统功能层次图"""
    width, height = 900, 450
    img = Image.new('RGB', (width, height), COLORS['bg'])
    draw = ImageDraw.Draw(img)
    font = load_font(14)
    font_bold = load_font(18)
    
    draw.text((320, 20), "图4.2 系统功能层次图", fill=COLORS['header'], font=font_bold)
    
    # 根节点
    draw.ellipse([350, 70, 550, 130], fill=COLORS['header'], outline=(0,0,0))
    draw.text((390, 85), "医疗知识图谱问答系统", fill=(255,255,255), font=font)
    
    # 子模块
    modules = [
        ("问答模块", 100, 200),
        ("可视化模块", 300, 200),
        ("疾病详情模块", 500, 200),
        ("统计模块", 700, 200),
    ]
    
    for name, x, y in modules:
        draw_rounded_rect(draw, [x, y, x+160, y+60], 15, COLORS['light_blue'], COLORS['border'])
        draw.text((x+10, y+20), name, fill=COLORS['header'], font=font)
        draw.line([450, 130, x+80, 200], fill=COLORS['arrow'], width=2)
    
    # 叶子节点
    leaves = [
        # 问答模块
        ("问题分类", 50, 320),
        ("实体识别", 150, 320),
        # 可视化模块
        ("图谱渲染", 270, 320),
        ("节点交互", 380, 320),
        # 疾病详情模块
        ("列表展示", 470, 320),
        ("详情查询", 580, 320),
        # 统计模块
        ("数据统计", 670, 320),
        ("结果展示", 790, 320),
    ]
    
    for name, x, y in leaves:
        draw.ellipse([x, y, x+100, y+50], fill=(255,255,255), outline=COLORS['border'])
        draw.text((x+5, y+15), name, fill=COLORS['header'], font=font)
        
        # 连接线
        parent_x = None
        if y == 320:
            if x < 200: parent_x = 180
            elif x < 300: parent_x = 280
            elif x < 400: parent_x = 380
            elif x < 500: parent_x = 480
            elif x < 600: parent_x = 580
            elif x < 700: parent_x = 680
            else: parent_x = 780
        
        if parent_x:
            draw.line([parent_x, 260, x+50, 320], fill=COLORS['arrow'], width=1)
    
    img.save(os.path.join(chart_dir, 'function_hierarchy.png'), 'PNG')
    print("[OK] function_hierarchy.png")

def create_er_diagram():
    """创建知识图谱E-R图"""
    width, height = 1000, 600
    img = Image.new('RGB', (width, height), COLORS['bg'])
    draw = ImageDraw.Draw(img)
    font = load_font(12)
    font_bold = load_font(14)
    
    draw.text((400, 20), "图4.3 知识图谱E-R图", fill=COLORS['header'], font=font_bold)
    
    # 实体
    entities = [
        ("Disease\n疾病", 100, 100, COLORS['light_blue']),
        ("Symptom\n症状", 400, 100, COLORS['light_green']),
        ("Drug\n药品", 700, 100, COLORS['light_purple']),
        ("Food\n食物", 100, 350, COLORS['light_orange']),
        ("Check\n检查", 400, 350, COLORS['light_blue']),
        ("Department\n科室", 700, 350, COLORS['light_green']),
    ]
    
    for name, x, y, color in entities:
        draw_rounded_rect(draw, [x, y, x+150, y+80], 10, color, COLORS['border'])
        lines = name.split('\n')
        for i, line in enumerate(lines):
            draw.text((x+30, y+20+i*20), line, fill=COLORS['header'], font=font)
    
    # 关系
    relations = [
        ("has_symptom", 250, 100),  # Disease -> Symptom
        ("has_drug", 550, 100),      # Disease -> Drug
        ("no_food", 100, 235),       # Disease -> Food
        ("need_check", 400, 235),    # Disease -> Check
        ("belong_dept", 700, 235),   # Disease -> Department
    ]
    
    for name, x, y in relations:
        draw.text((x, y), name, fill=COLORS['header'], font=font)
    
    # 连接线和菱形
    # Disease 到 Symptom
    draw.line([250, 140, 400, 140], fill=COLORS['arrow'], width=2)
    draw.polygon([(250, 140), (265, 130), (265, 150)], fill=COLORS['arrow'])
    
    # Disease 到 Drug
    draw.line([400, 140, 550, 140], fill=COLORS['arrow'], width=2)
    draw.polygon([(550, 140), (565, 130), (565, 150)], fill=COLORS['arrow'])
    
    # Disease 到 Food
    draw.line([150, 180, 150, 235], fill=COLORS['arrow'], width=2)
    draw.line([150, 235, 100, 235], fill=COLORS['arrow'], width=2)
    
    # Disease 到 Check
    draw.line([250, 180, 400, 235], fill=COLORS['arrow'], width=2)
    draw.line([400, 235, 400, 350], fill=COLORS['arrow'], width=2)
    
    # Disease 到 Department
    draw.line([350, 140, 700, 235], fill=COLORS['arrow'], width=2)
    draw.line([700, 235, 700, 350], fill=COLORS['arrow'], width=2)
    
    img.save(os.path.join(chart_dir, 'er_diagram.png'), 'PNG')
    print("[OK] er_diagram.png")

def create_er_diagram_full():
    """创建知识图谱整合E-R图"""
    width, height = 1100, 700
    img = Image.new('RGB', (width, height), COLORS['bg'])
    draw = ImageDraw.Draw(img)
    font = load_font(11)
    font_bold = load_font(14)
    
    draw.text((420, 20), "图4.4 知识图谱整合E-R图", fill=COLORS['header'], font=font_bold)
    
    # 核心实体
    entities = [
        ("Disease\n疾病", 450, 80, COLORS['light_blue'], "id, name, desc,预防,\n治愈方式,易发人群等"),
        ("Symptom\n症状", 150, 250, COLORS['light_green'], "id, name"),
        ("Drug\n药品", 450, 250, COLORS['light_purple'], "id, name"),
        ("Food\n食物", 750, 250, COLORS['light_orange'], "id, name"),
        ("Check\n检查项目", 150, 450, COLORS['light_blue'], "id, name"),
        ("Department\n科室", 450, 450, COLORS['light_green'], "id, name"),
        ("Producer\n生产商", 750, 450, COLORS['light_purple'], "id, name"),
    ]
    
    for name, x, y, color, attrs in entities:
        draw_rounded_rect(draw, [x, y, x+180, y+100], 10, color, COLORS['border'])
        draw.text((x+10, y+5), name, fill=COLORS['header'], font=font_bold)
        draw.text((x+10, y+35), attrs, fill=(80,80,80), font=font)
    
    # 关系线
    relations = [
        # Disease -> Symptom
        (540, 180, 330, 180, 150, 250, "has_symptom\n患有"),
        # Disease -> Drug  
        (630, 180, 630, 250, 540, 215, "has_drug\n使用"),
        # Disease -> Food
        (540, 180, 750, 250, 645, 215, "no_food\n忌口"),
        # Disease -> Check
        (330, 180, 330, 450, 240, 315, "need_check\n需要检查"),
        # Disease -> Department
        (540, 180, 540, 450, 495, 315, "belong_dept\n属于科室"),
        # Disease -> Producer
        (630, 180, 750, 450, 690, 315, "produce\n生产药品"),
    ]
    
    for rel in relations:
        if len(rel) == 7:
            x1, y1, x2, y2, tx, ty, label = rel
            draw.line([x1, y1, x2, y2], fill=COLORS['arrow'], width=2)
            # 绘制关系标签
            draw.text((tx, ty), label.replace('\n', ' '), fill=COLORS['header'], font=font)
    
    img.save(os.path.join(chart_dir, 'er_diagram_full.png'), 'PNG')
    print("[OK] er_diagram_full.png")

def create_ui_structure():
    """创建系统整体界面结构图"""
    width, height = 900, 500
    img = Image.new('RGB', (width, height), COLORS['bg'])
    draw = ImageDraw.Draw(img)
    font = load_font(14)
    font_bold = load_font(18)
    
    draw.text((320, 20), "图4.5 系统整体界面结构图", fill=COLORS['header'], font=font_bold)
    
    # 首页
    draw_rounded_rect(draw, [350, 80, 550, 140], 15, COLORS['light_blue'], COLORS['border'])
    draw.text((400, 95), "首页", fill=COLORS['header'], font=font_bold)
    draw.text((360, 120), "智能问答  疾病百科  图谱浏览", fill=(80,80,80), font=font)
    
    # 三个子页面
    pages = [
        ("问答结果页", 100, 220),
        ("疾病列表页", 350, 220),
        ("图谱浏览页", 600, 220),
    ]
    
    for name, x, y in pages:
        draw_rounded_rect(draw, [x, y, x+200, y+80], 15, COLORS['light_green'], COLORS['border'])
        draw.text((x+30, y+25), name, fill=COLORS['header'], font=font_bold)
        draw.line([450, 140, x+100, 220], fill=COLORS['arrow'], width=2)
    
    # 子页面详情
    details = [
        ("输入问题", "答案展示"),
        ("疾病列表", "搜索功能"),
        ("力导向图", "节点交互"),
    ]
    
    for i, (name1, name2) in enumerate(details):
        x = 100 + i * 250
        y = 350
        draw.text((x, y), name1, fill=COLORS['header'], font=font)
        draw.text((x, y+25), name2, fill=COLORS['header'], font=font)
        draw.line([x+100, 300, x+100, 350], fill=COLORS['arrow'], width=2)
    
    # 疾病详情页（从列表页延伸）
    draw_rounded_rect(draw, [550, 350, 750, 430], 15, COLORS['light_purple'], COLORS['border'])
    draw.text((580, 375), "疾病详情页", fill=COLORS['header'], font=font_bold)
    draw.line([450, 300, 650, 300], fill=COLORS['arrow'], width=2)
    draw.line([650, 300, 650, 350], fill=COLORS['arrow'], width=2)
    
    img.save(os.path.join(chart_dir, 'ui_structure.png'), 'PNG')
    print("[OK] ui_structure.png")

if __name__ == '__main__':
    print("Creating diagrams...")
    create_usecase_diagram()
    create_flowchart_1()
    create_flowchart_2()
    create_flowchart_3()
    create_architecture_diagram()
    create_function_hierarchy()
    create_er_diagram()
    create_er_diagram_full()
    create_ui_structure()
    print("\nAll diagrams created in:", chart_dir)
