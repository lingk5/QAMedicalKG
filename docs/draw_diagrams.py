"""
用 matplotlib 绘制 UML 活动图，纯白底黑框黑字
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.patheffects as pe
import os

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'WenQuanYi Micro Hei']
plt.rcParams['axes.unicode_minus'] = False

# ========== 基础配置 ==========
BOX_W = 2.2       # 矩形宽度
BOX_H = 0.55      # 矩形高度
GAP = 0.35        # 元素间距
ARROW_COLOR = '#000000'
TEXT_COLOR = '#000000'
BOX_EDGE = '#000000'
BOX_FACE = '#FFFFFF'

def draw_arrow(ax, x1, y1, x2, y2, label='', label_offset=(0, -0.3)):
    """画箭头线"""
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle='->', color=ARROW_COLOR, lw=1.2))
    if label:
        mx, my = (x1 + x2) / 2 + label_offset[0], (y1 + y2) / 2 + label_offset[1]
        ax.text(mx, my, label, ha='center', va='top', fontsize=8, color=TEXT_COLOR)

def draw_diamond(ax, cx, cy, text):
    """画菱形决策框"""
    dx, dy = BOX_W * 0.6, BOX_H * 0.9
    diamond = patches.Polygon(
        [[cx, cy+dy], [cx+dx, cy], [cx, cy-dy], [cx-dx, cy]],
        closed=True, facecolor=BOX_FACE, edgecolor=BOX_EDGE, linewidth=1.5
    )
    ax.add_patch(diamond)
    ax.text(cx, cy, text, ha='center', va='center', fontsize=8, color=TEXT_COLOR, wrap=True)

def draw_box(ax, cx, cy, text, is_action=True, fontsize=8):
    """画圆角矩形活动框"""
    x, y = cx - BOX_W/2, cy - BOX_H/2
    box = FancyBboxPatch(
        (x, y), BOX_W, BOX_H,
        boxstyle='round,pad=0.05',
        facecolor=BOX_FACE, edgecolor=BOX_EDGE, linewidth=1.5
    )
    ax.add_patch(box)
    ax.text(cx, cy, text, ha='center', va='center', fontsize=fontsize,
            color=TEXT_COLOR, multialignment='center')

def draw_start_end(ax, cx, cy, is_start=True):
    """画起始/终止圆点"""
    r = 0.18
    circle = plt.Circle((cx, cy), r, facecolor=BOX_EDGE, edgecolor=BOX_EDGE, lw=1.5)
    ax.add_patch(circle)

def figure_layout(n_items, extra_diamond=False):
    """计算画布大小"""
    rows = n_items + (1 if extra_diamond else 0)
    fig_h = rows * (BOX_H + GAP) + 1.0
    fig_w = BOX_W + 3.0
    return fig_w, fig_h

# ========== 图3.5.1 问答应流程 ==========
def draw_351():
    nodes = [
        "输入问题",
        "Ajax发送请求\nPOST /api/ask",
        "AC自动机实体识别\n[问题分类器]",
        "特征词意图分类\n[问题分类器]",
        "生成Cypher查询\n[问题解析器]",
        "Neo4j图数据库执行\n[答案搜索器]",
        "返回JSON结果",
        "前端渲染答案\n文本 + ECharts图谱",
    ]
    n = len(nodes)
    fig_h = n * (BOX_H + GAP) + 1.2
    fig_w = BOX_W + 3.5

    fig, ax = plt.subplots(figsize=(fig_w, fig_h))
    ax.set_xlim(-1, BOX_W + 2.5)
    ax.set_ylim(-0.5, fig_h - 0.3)
    ax.axis('off')
    ax.set_facecolor('white')
    fig.patch.set_facecolor('white')

    start_x = 0.5
    for i in range(n):
        y = fig_h - 0.7 - i * (BOX_H + GAP)
        if i == 0:
            draw_start_end(ax, start_x, y + BOX_H/2)
            draw_arrow(ax, start_x, y + BOX_H/2 - 0.18, start_x, y + BOX_H/2)
        else:
            prev_y = fig_h - 0.7 - (i-1) * (BOX_H + GAP)
            draw_arrow(ax, start_x, prev_y - BOX_H/2, start_x, y + BOX_H/2)

        draw_box(ax, start_x + BOX_W/2 + 0.3, y, nodes[i])

        # 到终点的箭头
        if i == n - 1:
            draw_arrow(ax, start_x + BOX_W/2 + 0.3, y - BOX_H/2,
                       start_x + BOX_W/2 + 0.3, y - BOX_H/2 - 0.25)
            draw_start_end(ax, start_x + BOX_W/2 + 0.3, y - BOX_H/2 - 0.45)

    plt.tight_layout(pad=0.1)
    out_path = r'c:\Users\张阳扬\Desktop\QAMedicalKG\docs\图3.5.1_问答应流程活动图.svg'
    fig.savefig(out_path, format='svg', bbox_inches='tight', facecolor='white')
    plt.close()
    print(f'Done: {out_path}')
    return out_path

# ========== 图3.5.2 知识图谱浏览 ==========
def draw_352():
    fig_w = BOX_W * 2.8 + 1.0
    fig_h = 6.5
    fig, ax = plt.subplots(figsize=(fig_w, fig_h))
    ax.set_xlim(-1.5, fig_w + 0.5)
    ax.set_ylim(-0.5, fig_h - 0.3)
    ax.axis('off')
    ax.set_facecolor('white')
    fig.patch.set_facecolor('white')

    cx = fig_w / 2   # 中心x

    # 开始
    sy = fig_h - 0.6
    draw_start_end(ax, cx, sy)
    # 初始加载
    box_y1 = sy - (BOX_H + GAP)
    draw_box(ax, cx, box_y1, "初始化图谱加载")
    draw_arrow(ax, cx, sy - 0.18, cx, box_y1 + BOX_H/2)

    # 决策：是否搜索
    dec_y = box_y1 - (BOX_H + GAP)
    draw_diamond(ax, cx, dec_y, "是否输入\n关键词搜索?")

    # 左分支：搜索
    left_x = cx - BOX_W * 1.2
    right_x = cx + BOX_W * 1.2

    # 左侧 - 搜索分支
    l1_y = dec_y - (BOX_H + GAP + 0.1)
    draw_arrow(ax, cx - BOX_W * 0.55, dec_y, left_x + BOX_W * 0.55, l1_y + BOX_H/2, "是")
    draw_box(ax, left_x, l1_y, "关键词Cypher查询")
    l2_y = l1_y - (BOX_H + GAP)
    draw_arrow(ax, left_x, l1_y - BOX_H/2, left_x, l2_y + BOX_H/2)
    draw_box(ax, left_x, l2_y, "显示相关实体网络")
    l3_y = l2_y - (BOX_H + GAP)
    draw_arrow(ax, left_x, l2_y - BOX_H/2, left_x, l3_y + BOX_H/2)
    draw_box(ax, left_x, l3_y, "点击查看节点详情")

    # 右侧 - 浏览分支
    r1_y = dec_y - (BOX_H + GAP + 0.1)
    draw_arrow(ax, cx + BOX_W * 0.55, dec_y, right_x + BOX_W * 0.55, r1_y + BOX_H/2, "否")
    draw_box(ax, right_x, r1_y, "直接浏览图谱\n拖拽/缩放操作")
    r2_y = r1_y - (BOX_H + GAP)
    draw_arrow(ax, right_x, r1_y - BOX_H/2, right_x, r2_y + BOX_H/2)
    draw_box(ax, right_x, r2_y, "显示全量图谱网络")
    r3_y = r2_y - (BOX_H + GAP)
    draw_arrow(ax, right_x, r2_y - BOX_H/2, right_x, r3_y + BOX_H/2)
    draw_box(ax, right_x, r3_y, "点击查看节点详情")

    # 合并到详情页
    mid_y = l3_y - (BOX_H + GAP + 0.15)
    draw_arrow(ax, left_x, l3_y - BOX_H/2, left_x, mid_y + BOX_H/2)
    draw_arrow(ax, right_x, r3_y - BOX_H/2, right_x, mid_y + BOX_H/2)
    # 水平合并线
    ax.plot([left_x, right_x], [mid_y + BOX_H/2, mid_y + BOX_H/2], color=ARROW_COLOR, lw=1.2)
    ax.plot([left_x, left_x], [mid_y + BOX_H/2, mid_y], color=ARROW_COLOR, lw=1.2)
    ax.plot([right_x, right_x], [mid_y + BOX_H/2, mid_y], color=ARROW_COLOR, lw=1.2)
    ax.annotate('', xy=(right_x, mid_y), xytext=(left_x, mid_y),
                arrowprops=dict(arrowstyle='-', color=ARROW_COLOR, lw=1.2))
    # 中心向下箭头
    ax.annotate('', xy=(cx, mid_y - BOX_H/2), xytext=(cx, mid_y + BOX_H/2 - 0.05),
                arrowprops=dict(arrowstyle='->', color=ARROW_COLOR, lw=1.2))
    draw_box(ax, cx, mid_y - BOX_H - GAP/2, "查看节点详情页")

    # 最终决策：继续？
    end_y = mid_y - BOX_H - GAP/2 - BOX_H - GAP
    ax.annotate('', xy=(cx, end_y + BOX_H/2), xytext=(cx, mid_y - BOX_H - GAP/2 - BOX_H/2),
                arrowprops=dict(arrowstyle='->', color=ARROW_COLOR, lw=1.2))
    draw_diamond(ax, cx, end_y, "继续浏览\n图谱?")

    # 循环回决策
    loop_top_y = dec_y + (BOX_H + GAP + 0.1) + BOX_H/2
    ax.annotate('', xy=(cx + BOX_W * 0.55 + 0.1, loop_top_y),
                xytext=(cx + BOX_W * 0.8, end_y - BOX_H * 0.9),
                arrowprops=dict(arrowstyle='->', color=ARROW_COLOR, lw=1.2,
                                connectionstyle='arc3,rad=-0.3'))

    # 否 - 结束
    ax.text(cx + BOX_W * 0.55 + 0.15, end_y - BOX_H * 0.3, "否", fontsize=8, color=TEXT_COLOR)
    end_circle_y = end_y - (BOX_H + GAP + 0.1)
    ax.annotate('', xy=(cx + BOX_W * 0.9, end_circle_y + 0.18),
                xytext=(cx + BOX_W * 0.9, end_y - BOX_H * 0.9),
                arrowprops=dict(arrowstyle='->', color=ARROW_COLOR, lw=1.2,
                                connectionstyle='arc3,rad=0.3'))
    draw_start_end(ax, cx + BOX_W * 0.9, end_circle_y)

    plt.tight_layout(pad=0.1)
    out_path = r'c:\Users\张阳扬\Desktop\QAMedicalKG\docs\图3.5.2_知识图谱浏览活动图.svg'
    fig.savefig(out_path, format='svg', bbox_inches='tight', facecolor='white')
    plt.close()
    print(f'Done: {out_path}')
    return out_path

# ========== 图3.5.3 疾病详情查询 ==========
def draw_353():
    fig_w = BOX_W * 3.2 + 1.0
    fig_h = 7.5
    fig, ax = plt.subplots(figsize=(fig_w, fig_h))
    ax.set_xlim(-1.0, fig_w + 0.5)
    ax.set_ylim(-0.5, fig_h - 0.3)
    ax.axis('off')
    ax.set_facecolor('white')
    fig.patch.set_facecolor('white')

    cx = fig_w / 2

    # 开始
    sy = fig_h - 0.6
    draw_start_end(ax, cx, sy)
    box_y1 = sy - (BOX_H + GAP)
    draw_box(ax, cx, box_y1, "选择搜索方式")
    draw_arrow(ax, cx, sy - 0.18, cx, box_y1 + BOX_H/2)

    # 两个搜索分支
    left_x = cx - BOX_W * 1.3
    right_x = cx + BOX_W * 1.3

    # 左：字母索引
    l1_y = box_y1 - (BOX_H + GAP + 0.1)
    ax.annotate('', xy=(left_x, l1_y + BOX_H/2), xytext=(cx - BOX_W/2, box_y1 - BOX_H/2),
                arrowprops=dict(arrowstyle='->', color=ARROW_COLOR, lw=1.2))
    ax.text(cx - BOX_W * 0.6, (box_y1 + l1_y)/2 + 0.1, "字母索引", fontsize=8, color=TEXT_COLOR)
    draw_box(ax, left_x, l1_y, "点击字母导航")
    l2_y = l1_y - (BOX_H + GAP)
    draw_arrow(ax, left_x, l1_y - BOX_H/2, left_x, l2_y + BOX_H/2)
    draw_box(ax, left_x, l2_y, "展示该字母疾病列表")

    # 右：关键词搜索
    r1_y = box_y1 - (BOX_H + GAP + 0.1)
    ax.annotate('', xy=(right_x, r1_y + BOX_H/2), xytext=(cx + BOX_W/2, box_y1 - BOX_H/2),
                arrowprops=dict(arrowstyle='->', color=ARROW_COLOR, lw=1.2))
    ax.text(cx + BOX_W * 0.4, (box_y1 + r1_y)/2 + 0.1, "关键词搜索", fontsize=8, color=TEXT_COLOR)
    draw_box(ax, right_x, r1_y, "输入疾病名称\nCypher模糊查询")
    r2_y = r1_y - (BOX_H + GAP)
    draw_arrow(ax, right_x, r1_y - BOX_H/2, right_x, r2_y + BOX_H/2)
    draw_diamond(ax, right_x, r2_y, "查询结果?")
    r3_y = r2_y - (BOX_H + GAP)
    draw_arrow(ax, right_x, r2_y - BOX_H * 0.9, right_x, r3_y + BOX_H/2, "找到")
    draw_box(ax, right_x, r3_y, "展示疾病卡片")

    # 左分支：选疾病 -> 展示卡片
    l3_y = l2_y - (BOX_H + GAP)
    ax.annotate('', xy=(left_x, l3_y + BOX_H/2), xytext=(left_x, l2_y - BOX_H/2),
                arrowprops=dict(arrowstyle='->', color=ARROW_COLOR, lw=1.2))
    draw_box(ax, left_x, l3_y, "选择目标疾病")
    l4_y = l3_y - (BOX_H + GAP)
    ax.annotate('', xy=(left_x, l4_y + BOX_H/2), xytext=(left_x, l3_y - BOX_H/2),
                arrowprops=dict(arrowstyle='->', color=ARROW_COLOR, lw=1.2))
    draw_box(ax, left_x, l4_y, "展示疾病卡片")

    # 未找到提示（右侧）
    notfound_x = right_x + BOX_W * 1.1
    notfound_y = r2_y
    ax.annotate('', xy=(notfound_x, notfound_y), xytext=(right_x + BOX_W * 0.55, r2_y),
                arrowprops=dict(arrowstyle='->', color=ARROW_COLOR, lw=1.2))
    ax.text(right_x + BOX_W * 0.7, r2_y + 0.1, "未找到", fontsize=8, color=TEXT_COLOR)
    draw_box(ax, notfound_x, notfound_y, "提示：未找到\n该疾病")
    # 返回线
    return_y = (notfound_y + box_y1) / 2
    ax.plot([notfound_x, notfound_x], [notfound_y - BOX_H/2, return_y],
            color=ARROW_COLOR, lw=1.2)
    ax.plot([notfound_x, cx - BOX_W/2], [return_y, return_y],
            color=ARROW_COLOR, lw=1.2)
    ax.plot([cx - BOX_W/2, cx - BOX_W/2], [return_y, box_y1 - BOX_H/2],
            color=ARROW_COLOR, lw=1.2)
    ax.annotate('', xy=(cx - BOX_W/2, box_y1 - BOX_H/2),
                xytext=(cx - BOX_W/2 + 0.05, box_y1 - BOX_H/2),
                arrowprops=dict(arrowstyle='->', color=ARROW_COLOR, lw=1.2))

    # 合并到点击卡片
    merge_y = l4_y - (BOX_H + GAP + 0.1)
    # 左卡片向下
    ax.annotate('', xy=(left_x, merge_y + BOX_H/2), xytext=(left_x, l4_y - BOX_H/2),
                arrowprops=dict(arrowstyle='->', color=ARROW_COLOR, lw=1.2))
    # 右卡片向下（水平线连接）
    ax.plot([right_x, left_x], [merge_y + BOX_H/2, merge_y + BOX_H/2],
            color=ARROW_COLOR, lw=1.2)
    ax.plot([right_x, right_x], [merge_y + BOX_H/2, r3_y - BOX_H/2],
            color=ARROW_COLOR, lw=1.2)
    ax.annotate('', xy=(left_x, merge_y + BOX_H/2), xytext=(left_x + 0.05, merge_y + BOX_H/2),
                arrowprops=dict(arrowstyle='->', color=ARROW_COLOR, lw=1.2))
    # 中心向下
    ax.annotate('', xy=(cx, merge_y - BOX_H/2 - GAP/2), xytext=(cx, merge_y + BOX_H/2),
                arrowprops=dict(arrowstyle='->', color=ARROW_COLOR, lw=1.2))
    draw_box(ax, cx, merge_y - BOX_H - GAP/2, "点击疾病卡片\n查询完整属性\n[Neo4j]")

    # 详情页
    detail_y = merge_y - BOX_H - GAP/2 - BOX_H - GAP
    ax.annotate('', xy=(cx, detail_y + BOX_H/2), xytext=(cx, merge_y - BOX_H - GAP/2 - BOX_H/2),
                arrowprops=dict(arrowstyle='->', color=ARROW_COLOR, lw=1.2))
    draw_box(ax, cx, detail_y, "渲染疾病详情页")

    # 最终决策：返回列表？
    final_y = detail_y - (BOX_H + GAP + 0.1)
    draw_diamond(ax, cx, final_y, "返回列表?")
    ax.annotate('', xy=(cx, final_y + BOX_H * 0.9), xytext=(cx, detail_y - BOX_H/2),
                arrowprops=dict(arrowstyle='->', color=ARROW_COLOR, lw=1.2))

    # 循环回选择搜索方式
    loop_start_y = box_y1 + BOX_H/2
    ax.annotate('', xy=(cx - BOX_W * 0.55, loop_start_y),
                xytext=(cx - BOX_W * 1.1, final_y - BOX_H * 0.9),
                arrowprops=dict(arrowstyle='->', color=ARROW_COLOR, lw=1.2,
                                connectionstyle='arc3,rad=0.3'))
    ax.text(cx - BOX_W * 0.9, (final_y - BOX_H * 0.9 + loop_start_y)/2 - 0.15, "是", fontsize=8, color=TEXT_COLOR)

    # 否 - 结束
    end_x = cx + BOX_W * 1.2
    end_y = final_y
    ax.annotate('', xy=(end_x, end_y - 0.45),
                xytext=(cx + BOX_W * 0.55, final_y),
                arrowprops=dict(arrowstyle='->', color=ARROW_COLOR, lw=1.2,
                                connectionstyle='arc3,rad=-0.3'))
    ax.text(cx + BOX_W * 0.7, final_y - 0.2, "否", fontsize=8, color=TEXT_COLOR)
    draw_start_end(ax, end_x, end_y - 0.45)

    plt.tight_layout(pad=0.1)
    out_path = r'c:\Users\张阳扬\Desktop\QAMedicalKG\docs\图3.5.3_疾病详情查询活动图.svg'
    fig.savefig(out_path, format='svg', bbox_inches='tight', facecolor='white')
    plt.close()
    print(f'Done: {out_path}')
    return out_path

# ========== 主程序 ==========
if __name__ == '__main__':
    print('开始绘制 UML 活动图...')
    print()
    draw_351()
    draw_352()
    draw_353()
    print()
    print('全部完成！SVG 文件已保存到 docs/ 目录。')
