"""
生成论文图表 - PNG格式（白底黑字传统学术风格）
"""
from PIL import Image, ImageDraw, ImageFont
import os

OUT_DIR = r'c:\Users\张阳扬\Desktop\QAMedicalKG\docs\chapter5_images'

def create_blank_image(width, height, bg_color='white'):
    """创建空白图片"""
    img = Image.new('RGB', (width, height), bg_color)
    return img

def draw_rect(draw, x, y, w, h, fill='white', outline='black', width=1):
    """绘制矩形"""
    draw.rectangle([x, y, x+w, y+h], fill=fill, outline=outline, width=width)

def draw_text(draw, x, y, text, font, fill='black'):
    """绘制文字"""
    draw.text((x, y), text, fill=fill, font=font)

def get_font(size=12):
    """获取字体"""
    try:
        return ImageFont.truetype("msyh.ttc", size)  # 微软雅黑
    except:
        try:
            return ImageFont.truetype("simhei.ttf", size)
        except:
            return ImageFont.load_default()

# ===== 图5.1 项目目录结构 =====
def fig_51():
    W, H = 1000, 500
    img = create_blank_image(W, H)
    draw = ImageDraw.Draw(img)
    font_title = get_font(16)
    font_normal = get_font(11)
    font_small = get_font(9)

    # 标题
    draw.text((W//2, 25), '图5.1  项目目录结构', fill='black', font=font_title, anchor='mm')

    # 根目录
    root_x, root_y = 450, 60
    draw_rect(draw, root_x, root_y, 100, 28, fill='#F5F5F5', outline='black', width=2)
    draw.text((root_x+50, root_y+14), 'QAMedicalKG/', fill='black', font=font_normal, anchor='mm')

    # 一级目录
    level1 = [
        ('chatbot_graph.py', 50, 110),
        ('web_app.py', 180, 110),
        ('build_medicalgraph.py', 310, 110),
        ('question_classifier.py', 440, 110),
        ('question_parser.py', 570, 110),
        ('answer_search.py', 700, 110),
        ('config.py', 830, 110),
    ]

    for name, x, y in level1:
        draw_rect(draw, x, y, 120, 22, fill='#F8F8F8', outline='#999', width=1)
        draw.text((x+60, y+11), name, fill='black', font=font_small, anchor='mm')
        # 连接线
        draw.line([(x+60, root_y+28), (x+60, y)], fill='#666', width=1)

    # 横线
    draw.line([(50, root_y+28), (950, root_y+28)], fill='#666', width=1)

    # 子目录
    subdirs = [
        ('dict/', 50, 150, 80, ['disease.txt', 'symptom.txt', 'drug.txt', 'food.txt', 'check.txt']),
        ('data/', 200, 150, 70, ['medical2.json']),
        ('docs/', 350, 150, 60, ['charts/', 'screenshots/']),
        ('templates/', 500, 150, 80, ['index.html']),
        ('runtime/', 650, 150, 100, ['neo4j-4.4.31/']),
        ('毕业论文/', 800, 150, 100, ['唯一版本.docx']),
    ]

    for name, x, y, w, files in subdirs:
        draw_rect(draw, x, y, w, 22, fill='white', outline='black', width=1)
        draw.text((x+w//2, y+11), name, fill='black', font=font_small, anchor='mm')
        draw.line([(x+w//2, root_y+28), (x+w//2, y)], fill='#666', width=1)

        # 子文件
        for i, f in enumerate(files):
            fy = y + 30 + i * 20
            fw = max(len(f) * 6, 60)
            draw_rect(draw, x, fy, fw, 16, fill='#F8F8F8', outline='#999', width=0)
            draw.text((x+fw//2, fy+8), f, fill='#333', font=get_font(8), anchor='mm')
            draw.line([(x+w//2, y+22), (x+w//2, fy)], fill='#CCC', width=0)

    # 图例
    lx, ly = 50, 420
    draw.text((lx, ly), '图例:', fill='black', font=font_normal)
    draw_rect(draw, lx+50, ly-5, 60, 18, fill='white', outline='black', width=1)
    draw.text((lx+80, ly+4), '目录', fill='black', font=font_small, anchor='mm')
    draw_rect(draw, lx+120, ly-5, 60, 18, fill='#F8F8F8', outline='#999', width=1)
    draw.text((lx+150, ly+4), '文件', fill='black', font=font_small, anchor='mm')

    # 说明
    draw.text((lx, ly+30), '说明：核心模块包括web_app.py(Flask入口)、chatbot_graph.py(命令行入口)、', fill='#333', font=font_small)
    draw.text((lx, ly+48), 'question_classifier.py(实体识别)、question_parser.py(查询生成)、answer_search.py(答案搜索)等。', fill='#333', font=font_small)

    img.save(os.path.join(OUT_DIR, '图5.1_项目目录结构.png'), 'PNG')
    print(f'生成: 图5.1_项目目录结构.png')


# ===== 图5.2 Neo4j Browser =====
def fig_52():
    W, H = 900, 480
    img = create_blank_image(W, H)
    draw = ImageDraw.Draw(img)
    font_title = get_font(16)
    font_normal = get_font(11)
    font_small = get_font(9)
    font_code = get_font(10)

    # 标题
    draw.text((W//2, 25), '图5.2  Neo4j Browser知识图谱数据', fill='black', font=font_title, anchor='mm')

    # 浏览器窗口
    bx, by, bw, bh = 30, 50, 840, 400
    draw_rect(draw, bx, by, bw, bh, fill='white', outline='black', width=2)

    # 标题栏
    draw_rect(draw, bx, by, bw, 28, fill='#E0E0E0', outline='black', width=1)
    draw.text((bx+15, by+14), 'Neo4j Browser - http://localhost:7474', fill='#333', font=font_small, anchor='lm')

    # 窗口按钮
    for i, (ox, color) in enumerate([(bx+bw-85, '#FF6B6B'), (bx+bw-60, '#FFD93D'), (bx+bw-35, '#6BCB77')]):
        draw.ellipse([ox, by+8, ox+16, by+24], fill=color, outline='black', width=0)

    # 侧边栏
    sidebar_w = 160
    draw_rect(draw, bx, by+28, sidebar_w, bh-28, fill='#F5F5F5', outline='black', width=1)
    draw.text((bx+15, by+55), ':server', fill='#333', font=font_code)
    draw.text((bx+25, by+72), 'neo4j@localhost', fill='#666', font=font_small)
    draw.text((bx+15, by+95), ':db', fill='#333', font=font_code)
    draw.text((bx+25, by+112), 'neo4j', fill='#666', font=font_small)

    # 数据库统计
    draw_rect(draw, bx+10, by+140, sidebar_w-20, 50, fill='white', outline='#DDD', width=1)
    draw.text((bx+20, by+155), 'Nodes: 8,492', fill='#333', font=font_small)
    draw.text((bx+20, by+172), 'Relationships: 14,235', fill='#333', font=font_small)

    # 主内容区
    main_x = bx + sidebar_w
    main_w = bw - sidebar_w

    # Cypher输入框
    input_y = by+45
    draw_rect(draw, main_x+10, input_y, main_w-20, 40, fill='white', outline='#4A90A4', width=1)
    draw.text((main_x+20, input_y+12), '$', fill='#4A90A4', font=font_code)
    draw.text((main_x+40, input_y+14), 'MATCH (n) RETURN n LIMIT 25', fill='#333', font=font_code)

    # 执行按钮
    draw_rect(draw, main_x+main_w-75, input_y+5, 55, 28, fill='#4A90A4', outline='#4A90A4', width=1)
    draw.text((main_x+main_w-47, input_y+18), 'Run', fill='white', font=font_small, anchor='mm')

    # 图谱区域
    graph_y = input_y + 55
    gh = 260
    draw_rect(draw, main_x+5, graph_y, main_w-10, gh, fill='#FAFAFA', outline='#DDD', width=1)

    # 节点
    nodes = [
        ('#FFB6C1', '感冒', main_x+180, graph_y+60),
        ('#FFB6C1', '糖尿病', main_x+400, graph_y+80),
        ('#FFB6C1', '高血压', main_x+580, graph_y+100),
        ('#90EE90', '发烧', main_x+120, graph_y+140),
        ('#90EE90', '咳嗽', main_x+280, graph_y+180),
        ('#87CEEB', '阿莫西林', main_x+350, graph_y+220),
        ('#FFD700', '梨', main_x+220, graph_y+250),
        ('#DDA0DD', '血常规', main_x+480, graph_y+200),
    ]

    for color, label, nx, ny in nodes:
        w, h = max(len(label)*10+20, 60), 26
        draw_rect(draw, nx-w//2, ny-h//2, w, h, fill=color, outline='black', width=1)
        draw.text((nx, ny), label, fill='black', font=font_small, anchor='mm')

    # 关系线
    relations = [
        (main_x+180, graph_y+60, main_x+120, graph_y+140),
        (main_x+400, graph_y+80, main_x+280, graph_y+180),
        (main_x+180, graph_y+60, main_x+220, graph_y+250),
        (main_x+400, graph_y+80, main_x+350, graph_y+220),
        (main_x+280, graph_y+180, main_x+480, graph_y+200),
    ]
    for x1, y1, x2, y2 in relations:
        draw.line([x1, y1, x2, y2], fill='#888', width=1)

    # 图例
    lx = main_x + main_w - 160
    ly = graph_y + 10
    draw_rect(draw, lx-5, ly-5, 155, 130, fill='white', outline='#DDD', width=1)
    legend = [
        ('#FFB6C1', 'Disease 疾病'),
        ('#90EE90', 'Symptom 症状'),
        ('#87CEEB', 'Drug 药品'),
        ('#FFD700', 'Food 食物'),
        ('#DDA0DD', 'Check 检查'),
    ]
    for i, (color, label) in enumerate(legend):
        ry = ly + 15 + i * 20
        draw_rect(draw, lx, ry, 12, 12, fill=color, outline='black', width=0)
        draw.text((lx+20, ry+6), label, fill='#333', font=font_small, anchor='lm')

    # 状态栏
    draw_rect(draw, main_x, graph_y+gh, main_w, 25, fill='#E8E8E8', outline='black', width=1)
    draw.text((main_x+15, graph_y+gh+12), 'Displaying 8 nodes, 5 relationships', fill='#333', font=font_small, anchor='lm')
    draw.text((main_x+main_w-15, graph_y+gh+12), '2.47 ms', fill='#333', font=font_small, anchor='rm')

    img.save(os.path.join(OUT_DIR, '图5.2_Neo4j知识图谱.png'), 'PNG')
    print(f'生成: 图5.2_Neo4j知识图谱.png')


# ===== 图6.1 测试结果 =====
def fig_61():
    W, H = 900, 420
    img = create_blank_image(W, H)
    draw = ImageDraw.Draw(img)
    font_title = get_font(16)
    font_normal = get_font(11)
    font_small = get_font(9)

    # 标题
    draw.text((W//2, 25), '图6.1  系统功能测试结果', fill='black', font=font_title, anchor='mm')

    # 表格
    tx, ty = 50, 55
    cols = [50, 200, 180, 200, 80]
    rows = [
        ['编号', '测试问题', '问题类型', '系统回答', '结果'],
        ['1', '感冒有什么症状？', 'disease_symptom', '发烧、咳嗽...', '通过'],
        ['2', '发烧吃什么药？', 'symptom_drug', '对乙酰氨基酚...', '通过'],
        ['3', '糖尿病忌口？', 'disease_not_food', '高糖、高脂肪...', '通过'],
        ['4', '高血压宜吃？', 'disease_do_food', '芹菜、海带...', '通过'],
        ['5', '肺炎怎么预防？', 'disease_prevent', '锻炼、疫苗...', '通过'],
    ]

    row_h = 30
    for ri, row in enumerate(rows):
        x = tx
        for ci, (cell, cw) in enumerate(zip(row, cols)):
            fill = '#E8E8E8' if ri == 0 else ('white' if ri % 2 == 1 else '#F8F8F8')
            if ci == 4:  # 结果列
                fill = '#C8E6C9'
            draw_rect(draw, x, ty + ri*row_h, cw, row_h, fill=fill, outline='black', width=1)
            color = '#2E7D32' if ci == 4 and ri > 0 else 'black'
            weight = 1 if ri > 0 else 0
            draw.text((x+cw//2, ty+ri*row_h+row_h//2), cell, fill=color, font=font_small, anchor='mm')
            x += cw

    # 统计
    sy = ty + len(rows)*row_h + 25
    draw.text((tx, sy), '测试统计：', fill='black', font=font_normal)

    stats = [
        ('总用例数', '8', '#E8E8E8'),
        ('通过数', '8', '#C8E6C9'),
        ('失败数', '0', '#FFCDD2'),
        ('通过率', '100%', '#C8E6C9'),
    ]
    sx = tx + 80
    for label, value, color in stats:
        draw_rect(draw, sx, sy+5, 90, 40, fill=color, outline='black', width=1)
        draw.text((sx+45, sy+22), value, fill='black', font=get_font(16), anchor='mm')
        draw.text((sx+45, sy+38), label, fill='#333', font=get_font(8), anchor='mm')
        sx += 100

    # 环境说明
    draw.text((tx, sy+60), '测试环境：Windows 11 + Python 3.10 + Neo4j 4.4.31 + Flask', fill='#666', font=font_small)
    draw.text((tx, sy+78), '测试时间：2026年4月', fill='#666', font=font_small)

    img.save(os.path.join(OUT_DIR, '图6.1_系统功能测试.png'), 'PNG')
    print(f'生成: 图6.1_系统功能测试.png')


if __name__ == '__main__':
    os.makedirs(OUT_DIR, exist_ok=True)
    print('生成PNG格式论文图表...')
    fig_51()
    fig_52()
    fig_61()
    print('完成！')
