"""生成3张论文图片的SVG（高清矢量，白底黑字，无英文）"""
import os

OUT_SVG = os.path.join(os.path.dirname(__file__), 'generated_figures_svg')
OUT_PNG = os.path.join(os.path.dirname(__file__), 'generated_figures')
os.makedirs(OUT_SVG, exist_ok=True)
os.makedirs(OUT_PNG, exist_ok=True)

# ============================================================
# 图3.2 管理员用例图（SVG）
# ============================================================
fig32_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="800" height="520" viewBox="0 0 800 520">
<rect width="100%" height="100%" fill="white"/>
<text x="400" y="28" text-anchor="middle" font-size="16" font-family="SimHei, SimSun, serif" font-weight="bold" fill="black">图3.2  管理员用例图</text>

<!-- 系统边界 -->
<rect x="180" y="55" width="600" height="455" fill="white" stroke="black" stroke-width="2"/>
<text x="480" y="45" text-anchor="middle" font-size="14" font-family="SimHei, SimSun, serif" font-weight="bold" fill="black">医药问答管理系统</text>

<!-- 管理员小人 -->
<line x1="100" y1="200" x2="100" y2="272" stroke="black" stroke-width="2"/>
<line x1="100" y1="218" x2="80"  y2="206" stroke="black" stroke-width="2"/>
<line x1="100" y1="218" x2="120" y2="206" stroke="black" stroke-width="2"/>
<line x1="100" y1="272" x2="84"  y2="296" stroke="black" stroke-width="2"/>
<line x1="100" y1="272" x2="116" y2="296" stroke="black" stroke-width="2"/>
<circle cx="100" cy="189" r="11" fill="white" stroke="black" stroke-width="2"/>
<text x="100" y="320" text-anchor="middle" font-size="14" font-family="SimHei, SimSun, serif" font-weight="bold" fill="black">管理员</text>

<!-- 用例框 -->
<!-- 行1 -->
<rect x="260" y="85"  width="150" height="38" fill="white" stroke="black" stroke-width="1.5" rx="3"/>
<text x="335" y="109" text-anchor="middle" font-size="13" font-family="SimHei, SimSun, serif" fill="black">数据批量导入</text>
<rect x="440" y="85"  width="150" height="38" fill="white" stroke="black" stroke-width="1.5" rx="3"/>
<text x="515" y="109" text-anchor="middle" font-size="13" font-family="SimHei, SimSun, serif" fill="black">数据导出</text>

<!-- 行2 -->
<rect x="260" y="155" width="150" height="38" fill="white" stroke="black" stroke-width="1.5" rx="3"/>
<text x="335" y="179" text-anchor="middle" font-size="13" font-family="SimHei, SimSun, serif" fill="black">知识图谱维护</text>
<rect x="440" y="155" width="150" height="38" fill="white" stroke="black" stroke-width="1.5" rx="3"/>
<text x="515" y="179" text-anchor="middle" font-size="13" font-family="SimHei, SimSun, serif" fill="black">节点关系编辑</text>

<!-- 行3 -->
<rect x="260" y="225" width="150" height="38" fill="white" stroke="black" stroke-width="1.5" rx="3"/>
<text x="335" y="249" text-anchor="middle" font-size="13" font-family="SimHei, SimSun, serif" fill="black">用户账号管理</text>
<rect x="440" y="225" width="150" height="38" fill="white" stroke="black" stroke-width="1.5" rx="3"/>
<text x="515" y="249" text-anchor="middle" font-size="13" font-family="SimHei, SimSun, serif" fill="black">权限管理</text>

<!-- 行4 -->
<rect x="260" y="310" width="150" height="38" fill="white" stroke="black" stroke-width="1.5" rx="3"/>
<text x="335" y="334" text-anchor="middle" font-size="13" font-family="SimHei, SimSun, serif" fill="black">系统日志查看</text>
<rect x="440" y="310" width="150" height="38" fill="white" stroke="black" stroke-width="1.5" rx="3"/>
<text x="515" y="334" text-anchor="middle" font-size="13" font-family="SimHei, SimSun, serif" fill="black">数据备份恢复</text>

<!-- 连线：管理员 → 各用例 -->
<line x1="111" y1="283" x2="260" y2="104" stroke="black" stroke-width="1.2"/>
<line x1="111" y1="283" x2="440" y2="104" stroke="black" stroke-width="1.2"/>
<line x1="111" y1="283" x2="260" y2="174" stroke="black" stroke-width="1.2"/>
<line x1="111" y1="283" x2="440" y2="174" stroke="black" stroke-width="1.2"/>
<line x1="111" y1="283" x2="260" y2="244" stroke="black" stroke-width="1.2"/>
<line x1="111" y1="283" x2="440" y2="244" stroke="black" stroke-width="1.2"/>
<line x1="111" y1="283" x2="260" y2="329" stroke="black" stroke-width="1.2"/>
<line x1="111" y1="283" x2="440" y2="329" stroke="black" stroke-width="1.2"/>
</svg>'''

with open(os.path.join(OUT_SVG, '图3.2_管理员用例图.svg'), 'w', encoding='utf-8') as f:
    f.write(fig32_svg)

# ============================================================
# 图5.1 项目目录结构图（SVG，正交连线版，无英文）
# 用Python程序化生成，确保精确布局、无重叠、无穿越
# ============================================================

def gen_fig51():
    """生成图5.1 项目目录结构图"""
    W, H = 1200, 660
    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    lines.append('<rect width="100%" height="100%" fill="white"/>')
    lines.append('<text x="600" y="30" text-anchor="middle" font-size="16" font-family="SimHei, SimSun, serif" font-weight="bold" fill="black">图5.1  项目目录结构图</text>')

    # --- 工具函数 ---
    def rect(x, y, w, h, fill="white", stroke="black", sw=1.5, rx=3):
        lines.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" rx="{rx}"/>')

    def text(cx, y, txt, size=13, bold=False, color="black", anchor="middle"):
        weight = ' font-weight="bold"' if bold else ''
        lines.append(f'<text x="{cx}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-family="SimHei, SimSun, serif"{weight} fill="{color}">{txt}</text>')

    def vline(x, y1, y2, sw=1.5):
        lines.append(f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="black" stroke-width="{sw}"/>')

    def hline(x1, x2, y, sw=1.5):
        lines.append(f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="black" stroke-width="{sw}"/>')

    # --- 第1层：根节点 ---
    root_x, root_y = 600, 48
    root_w, root_h = 220, 38
    rect(root_x - root_w//2, root_y, root_w, root_h, fill="#f0f0f0", sw=2, rx=4)
    text(root_x, root_y + 25, "QAMedicalKG", size=15, bold=True)

    # 根底部 → 垂直线 → 水平分配线
    root_bottom = root_y + root_h  # 86
    hline_y = 108
    vline(root_x, root_bottom, hline_y, sw=1.5)

    # --- 第2层布局 ---
    # 7个一级节点，均匀分布
    # data/, dict/, chatbot_graph.py, question_classifier.py, question_parser.py, answer_search.py, web_app.py
    L2 = [
        ("data/",                    75,  100, "#e8e8e8", 14, True,  [
            ("medical.json", None),
            ("medical2.json", None),
        ]),
        ("dict/",                    195, 100, "#e8e8e8", 14, True,  [
            ("疾病", None), ("症状", None), ("药品", None), ("食物", None),
            ("科室", None), ("检查", None), ("生产商", None), ("禁忌", None),
        ]),
        ("chatbot_graph.py",         340, 170, "white",   13, True,  [
            ("命令行问答主入口", "#555555"),
        ]),
        ("question_classifier.py",   535, 200, "white",   13, True,  [
            ("实体识别", None), ("问题分类", None),
        ]),
        ("question_parser.py",       720, 160, "white",   13, True,  [
            ("查询语句解析生成", "#555555"),
        ]),
        ("answer_search.py",         885, 140, "white",   13, True,  [
            ("知识图谱查询与答案组装", "#555555"),
        ]),
        ("web_app.py",              1040, 110, "white",   13, True,  []),
    ]

    l2_top = 135
    l2_h = 32

    # 收集所有一级节点x坐标
    l2_xs = [n[1] for n in L2]
    hline(min(l2_xs), max(l2_xs), hline_y, sw=1.5)

    for name, cx, w, fill, fsize, bold, children in L2:
        # 垂直分支线
        vline(cx, hline_y, l2_top, sw=1.5)
        # 矩形
        rect(cx - w//2, l2_top, w, l2_h, fill=fill, sw=1.5)
        text(cx, l2_top + 21, name, size=fsize, bold=bold)

    # --- 第3层：子内容 ---
    child_y_start = l2_top + l2_h + 18  # 185
    child_h = 24
    child_gap = 6

    # data/ 子文件：竖排
    _, data_cx, _, _, _, _, data_children = L2[0]
    y = child_y_start
    vline(data_cx, l2_top + l2_h, child_y_start - 4, sw=1.2)
    for cname, ccolor in data_children:
        color = ccolor if ccolor else "black"
        text(data_cx, y + 16, cname, size=11, color=color)
        # 小圆点代替框，更紧凑
        lines.append(f'<circle cx="{data_cx - 35}" cy="{y + 12}" r="3" fill="black"/>')
        y += child_h + child_gap

    # dict/ 子文件：2列4行，每对一行
    _, dict_cx, _, _, _, _, dict_children = L2[1]
    vline(dict_cx, l2_top + l2_h, child_y_start - 4, sw=1.2)
    col_w = 45
    left_cx = dict_cx - col_w
    right_cx = dict_cx + col_w
    y = child_y_start
    for i in range(0, len(dict_children), 2):
        if i < len(dict_children):
            text(left_cx, y + 16, dict_children[i][0], size=11)
            lines.append(f'<circle cx="{left_cx - 20}" cy="{y + 12}" r="2.5" fill="black"/>')
        if i + 1 < len(dict_children):
            text(right_cx, y + 16, dict_children[i+1][0], size=11)
            lines.append(f'<circle cx="{right_cx - 20}" cy="{y + 12}" r="2.5" fill="black"/>')
        y += child_h + child_gap

    # chatbot_graph.py 子项
    _, qg_cx, _, _, _, _, qg_children = L2[2]
    y = child_y_start
    vline(qg_cx, l2_top + l2_h, child_y_start - 4, sw=1.2)
    for cname, ccolor in qg_children:
        color = ccolor if ccolor else "black"
        lines.append(f'<circle cx="{qg_cx - 65}" cy="{y + 12}" r="3" fill="black"/>')
        text(qg_cx, y + 16, cname, size=11, color=color)
        y += child_h + child_gap

    # question_classifier.py 子项：T型分支
    _, qc_cx, _, _, _, _, qc_children = L2[3]
    vline(qc_cx, l2_top + l2_h, child_y_start - 4, sw=1.2)
    branch_y = child_y_start - 4
    branch_half = 45
    hline(qc_cx - branch_half, qc_cx + branch_half, branch_y, sw=1.2)
    vline(qc_cx - branch_half, branch_y, child_y_start, sw=1.2)
    vline(qc_cx + branch_half, branch_y, child_y_start, sw=1.2)
    text(qc_cx - branch_half, child_y_start + 16, qc_children[0][0], size=11)
    text(qc_cx + branch_half, child_y_start + 16, qc_children[1][0], size=11)

    # question_parser.py 子项
    _, qp_cx, _, _, _, _, qp_children = L2[4]
    vline(qp_cx, l2_top + l2_h, child_y_start - 4, sw=1.2)
    text(qp_cx, child_y_start + 16, qp_children[0][0], size=11, color="#555555")

    # answer_search.py 子项
    _, as_cx, _, _, _, _, as_children = L2[5]
    vline(as_cx, l2_top + l2_h, child_y_start - 4, sw=1.2)
    text(as_cx, child_y_start + 16, as_children[0][0], size=11, color="#555555")

    # web_app.py 子项：templates/ 和 config.py
    _, wa_cx, _, _, _, _, _ = L2[6]
    vline(wa_cx, l2_top + l2_h, child_y_start - 4, sw=1.2)
    # T型分支
    tmpl_cx = wa_cx - 65
    conf_cx = wa_cx + 65
    hline(tmpl_cx, conf_cx, child_y_start - 4, sw=1.2)
    vline(tmpl_cx, child_y_start - 4, child_y_start, sw=1.2)
    vline(conf_cx, child_y_start - 4, child_y_start, sw=1.2)
    rect(tmpl_cx - 55, child_y_start, 110, 28, fill="#e8e8e8", sw=1.5)
    text(tmpl_cx, child_y_start + 19, "templates/", size=13, bold=True)
    rect(conf_cx - 45, child_y_start, 90, 28, fill="#e8e8e8", sw=1.5)
    text(conf_cx, child_y_start + 19, "config.py", size=13, bold=True)

    # templates/ → index.html
    sub_y = child_y_start + 28 + 14
    vline(tmpl_cx, child_y_start + 28, sub_y, sw=1.2)
    text(tmpl_cx, sub_y + 14, "index.html", size=11)

    # config.py → 配置文件
    vline(conf_cx, child_y_start + 28, sub_y, sw=1.2)
    hline(conf_cx - 30, conf_cx + 30, sub_y, sw=1.2)
    vline(conf_cx - 30, sub_y, sub_y + 12, sw=1.2)
    vline(conf_cx + 30, sub_y, sub_y + 12, sw=1.2)
    text(conf_cx - 30, sub_y + 26, "本地配置", size=10)
    text(conf_cx + 30, sub_y + 26, "示例配置", size=10)

    # --- 底部功能说明 ---
    desc_y = 430
    desc_h = 210
    rect(30, desc_y, 1140, desc_h, fill="none", stroke="#bbbbbb", sw=1, rx=5)
    lines.append(f'<line x1="30" y1="{desc_y}" x2="1170" y2="{desc_y}" stroke="#bbbbbb" stroke-width="1" stroke-dasharray="6,3"/>')
    text(600, desc_y + 25, "各模块功能说明", size=14, bold=True, color="#333333")

    descriptions = [
        ("chatbot_graph.py",         "命令行问答主入口，组合各功能模块实现完整对话流程"),
        ("question_classifier.py",   "医疗实体识别与问题类型分类（支持17种问题类型）"),
        ("question_parser.py",       "将分类结果转为数据库查询语句"),
        ("answer_search.py",         "执行知识图谱查询并组装自然语言答案"),
        ("web_app.py",               "网页端服务入口，提供图谱可视化与在线问答"),
        ("build_medicalgraph.py",    "知识图谱构建脚本，将数据导入数据库"),
        ("data/",                    "原始医疗数据文件"),
        ("dict/",                    "医疗实体词典（疾病、症状、药品等8类）"),
        ("templates/",               "网页模板文件"),
        ("config.py",                "统一配置管理（数据库连接等）"),
    ]

    dy = desc_y + 50
    for i, (fname, desc) in enumerate(descriptions):
        col = 0 if i < 5 else 1
        row = i if i < 5 else i - 5
        x_base = 60 if col == 0 else 610
        lines.append(f'<circle cx="{x_base - 10}" cy="{dy + row * 28}" r="4" fill="#e8e8e8" stroke="black" stroke-width="1"/>')
        text(x_base, dy + row * 28 + 5, fname, size=12, bold=True, anchor="start")
        text(x_base + (len(fname) * 7 + 15), dy + row * 28 + 5, f"— {desc}", size=12, color="#555555", anchor="start")

    lines.append('</svg>')
    return '\n'.join(lines)

fig51_svg = gen_fig51()

with open(os.path.join(OUT_SVG, '图5.1_项目目录结构.svg'), 'w', encoding='utf-8') as f:
    f.write(fig51_svg)

# ============================================================
# 图5.2 Neo4j知识图谱可视化（SVG，关系名全中文，无英文）
# ============================================================
fig52_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="780" height="540" viewBox="0 0 780 540">
<rect width="100%" height="100%" fill="white"/>
<text x="390" y="28" text-anchor="middle" font-size="15" font-family="SimHei, SimSun, serif" font-weight="bold" fill="black">图5.2  知识图谱可视化示意</text>

<!-- 中心节点：感冒（疾病） -->
<circle cx="390" cy="275" r="44" fill="#e8f4fd" stroke="#2196F3" stroke-width="2.5"/>
<text x="390" y="282" text-anchor="middle" font-size="15" font-family="SimHei, SimSun, serif" font-weight="bold" fill="#1565C0">感冒</text>

<!-- 症状节点（8个，橙色） -->
<circle cx="150" cy="130" r="36" fill="#fff3e0" stroke="#FF9800" stroke-width="2"/>
<text x="150" y="135" text-anchor="middle" font-size="13" font-family="SimHei, SimSun, serif" fill="#E65100">流鼻涕</text>

<circle cx="300" cy="90"  r="36" fill="#fff3e0" stroke="#FF9800" stroke-width="2"/>
<text x="300" y="95"  text-anchor="middle" font-size="13" font-family="SimHei, SimSun, serif" fill="#E65100">头痛</text>

<circle cx="510" cy="90"  r="36" fill="#fff3e0" stroke="#FF9800" stroke-width="2"/>
<text x="510" y="95"  text-anchor="middle" font-size="13" font-family="SimHei, SimSun, serif" fill="#E65100">咳嗽</text>

<circle cx="650" cy="150" r="36" fill="#fff3e0" stroke="#FF9800" stroke-width="2"/>
<text x="650" y="155" text-anchor="middle" font-size="13" font-family="SimHei, SimSun, serif" fill="#E65100">发烧</text>

<!-- 药品节点（绿色） -->
<circle cx="130" cy="420" r="36" fill="#e8f5e9" stroke="#4CAF50" stroke-width="2"/>
<text x="130" y="425" text-anchor="middle" font-size="13" font-family="SimHei, SimSun, serif" fill="#2E7D32">感冒灵</text>

<circle cx="300" cy="470" r="36" fill="#e8f5e9" stroke="#4CAF50" stroke-width="2"/>
<text x="300" y="475" text-anchor="middle" font-size="13" font-family="SimHei, SimSun, serif" fill="#2E7D32">板蓝根</text>

<!-- 食物节点（粉色） -->
<circle cx="520" cy="470" r="36" fill="#fce4ec" stroke="#E91E63" stroke-width="2"/>
<text x="520" y="475" text-anchor="middle" font-size="13" font-family="SimHei, SimSun, serif" fill="#C2185B">姜汤</text>

<circle cx="670" cy="410" r="36" fill="#fce4ec" stroke="#E91E63" stroke-width="2"/>
<text x="670" y="415" text-anchor="middle" font-size="13" font-family="SimHei, SimSun, serif" fill="#C2185B">稀饭</text>

<!-- 科室节点（紫色） -->
<circle cx="165" cy="275" r="32" fill="#f3e5f5" stroke="#9C27B0" stroke-width="2"/>
<text x="165" y="280" text-anchor="middle" font-size="12" font-family="SimHei, SimSun, serif" fill="#6A1B9A">呼吸内科</text>

<!-- 检查节点（青色） -->
<circle cx="630" cy="275" r="32" fill="#e0f2f1" stroke="#009688" stroke-width="2"/>
<text x="630" y="280" text-anchor="middle" font-size="12" font-family="SimHei, SimSun, serif" fill="#00695C">血常规</text>

<!-- 关系边（全部用中文标注） -->
<!-- 症状关联 -->
<line x1="358" y1="250" x2="180" y2="150" stroke="#FF9800" stroke-width="1.5"/>
<text x="280" y="195" text-anchor="middle" font-size="11" font-family="SimHei, SimSun, serif" fill="#888888">症状关联</text>

<line x1="370" y1="242" x2="318" y2="120" stroke="#FF9800" stroke-width="1.5"/>
<text x="330" y="172" text-anchor="middle" font-size="11" font-family="SimHei, SimSun, serif" fill="#888888">症状关联</text>

<line x1="418" y1="242" x2="490" y2="120" stroke="#FF9800" stroke-width="1.5"/>
<text x="455" y="172" text-anchor="middle" font-size="11" font-family="SimHei, SimSun, serif" fill="#888888">症状关联</text>

<line x1="430" y1="250" x2="620" y2="168" stroke="#FF9800" stroke-width="1.5"/>
<text x="530" y="195" text-anchor="middle" font-size="11" font-family="SimHei, SimSun, serif" fill="#888888">症状关联</text>

<!-- 推荐药品 -->
<line x1="362" y1="300" x2="162" y2="396" stroke="#4CAF50" stroke-width="1.5"/>
<text x="280" y="345" text-anchor="middle" font-size="11" font-family="SimHei, SimSun, serif" fill="#888888">推荐药品</text>

<line x1="378" y1="310" x2="318" y2="446" stroke="#4CAF50" stroke-width="1.5"/>
<text x="340" y="372" text-anchor="middle" font-size="11" font-family="SimHei, SimSun, serif" fill="#888888">推荐药品</text>

<!-- 推荐食物 -->
<line x1="418" y1="310" x2="495" y2="446" stroke="#E91E63" stroke-width="1.5"/>
<text x="460" y="372" text-anchor="middle" font-size="11" font-family="SimHei, SimSun, serif" fill="#888888">推荐食物</text>

<line x1="432" y1="302" x2="640" y2="386" stroke="#E91E63" stroke-width="1.5"/>
<text x="540" y="345" text-anchor="middle" font-size="11" font-family="SimHei, SimSun, serif" fill="#888888">推荐食物</text>

<!-- 所属科室 -->
<line x1="346" y1="275" x2="197" y2="275" stroke="#9C27B0" stroke-width="1.5"/>
<text x="270" y="268" text-anchor="middle" font-size="11" font-family="SimHei, SimSun, serif" fill="#888888">所属科室</text>

<!-- 需要检查 -->
<line x1="434" y1="275" x2="598" y2="275" stroke="#009688" stroke-width="1.5"/>
<text x="520" y="268" text-anchor="middle" font-size="11" font-family="SimHei, SimSun, serif" fill="#888888">需要检查</text>

<!-- 图例 -->
<rect x="20" y="495" width="740" height="38" fill="#fafafa" stroke="#dddddd" stroke-width="0.8" rx="3"/>
<!-- 疾病 -->
<circle cx="55"  cy="514" r="7" fill="#e8f4fd" stroke="#2196F3" stroke-width="1.5"/>
<text x="72"  y="520" font-size="12" font-family="SimHei, SimSun, serif" fill="#333333">疾病</text>
<!-- 症状 -->
<circle cx="150" cy="514" r="7" fill="#fff3e0" stroke="#FF9800" stroke-width="1.5"/>
<text x="167" y="520" font-size="12" font-family="SimHei, SimSun, serif" fill="#333333">症状</text>
<!-- 药品 -->
<circle cx="235" cy="514" r="7" fill="#e8f5e9" stroke="#4CAF50" stroke-width="1.5"/>
<text x="252" y="520" font-size="12" font-family="SimHei, SimSun, serif" fill="#333333">药品</text>
<!-- 食物 -->
<circle cx="320" cy="514" r="7" fill="#fce4ec" stroke="#E91E63" stroke-width="1.5"/>
<text x="337" y="520" font-size="12" font-family="SimHei, SimSun, serif" fill="#333333">食物</text>
<!-- 科室 -->
<circle cx="405" cy="514" r="7" fill="#f3e5f5" stroke="#9C27B0" stroke-width="1.5"/>
<text x="422" y="520" font-size="12" font-family="SimHei, SimSun, serif" fill="#333333">科室</text>
<!-- 检查 -->
<circle cx="490" cy="514" r="7" fill="#e0f2f1" stroke="#009688" stroke-width="1.5"/>
<text x="507" y="520" font-size="12" font-family="SimHei, SimSun, serif" fill="#333333">检查</text>
</svg>'''

with open(os.path.join(OUT_SVG, '图5.2_Neo4j知识图谱.svg'), 'w', encoding='utf-8') as f:
    f.write(fig52_svg)

print("SVG生成完毕：")
print(f"  {os.path.join(OUT_SVG, '图3.2_管理员用例图.svg')}")
print(f"  {os.path.join(OUT_SVG, '图5.1_项目目录结构.svg')}")
print(f"  {os.path.join(OUT_SVG, '图5.2_Neo4j知识图谱.svg')}")
