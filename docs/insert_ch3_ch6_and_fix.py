"""
步骤：
1. 用 PIL 绘制白底黑字用例图，保存到 docs/charts/usecase_bw.png
2. 将用例图插入第三章（段落60）
3. 将功能测试截图拼合后插入第六章（段落225）
4. 统一修正全文所有图片的题注格式（字号、居中、统一格式"图X.X  说明文字"）
"""
import os
import copy
from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ─────────────────────────────────────
CHARTS_DIR  = r"C:\Users\张阳扬\Desktop\QAMedicalKG\docs\charts"
SHOTS_DIR   = r"C:\Users\张阳扬\Desktop\QAMedicalKG\docs\screenshots"
DOC_PATH    = r"C:\Users\张阳扬\Desktop\QAMedicalKG\毕业论文\唯一版本.docx"
BG = (255,255,255); FG = (0,0,0); GRAY = (80,80,80)
BORDER = (0,0,0); LINE_W = 2

def get_font(size):
    for p in [r"C:\Windows\Fonts\msyh.ttc",
              r"C:\Windows\Fonts\simhei.ttf",
              r"C:\Windows\Fonts\simsun.ttc"]:
        if os.path.exists(p):
            try: return ImageFont.truetype(p, size)
            except: pass
    return ImageFont.load_default()

def text_wh(draw, text, font):
    try:
        bb = font.getbbox(text)
        return bb[2]-bb[0], bb[3]-bb[1]
    except:
        return draw.textsize(text, font=font)

def draw_rect(draw, x1,y1,x2,y2, text, font, fill=BG, border=BORDER, lw=LINE_W):
    draw.rectangle([x1,y1,x2,y2], fill=fill, outline=border, width=lw)
    tw, th = text_wh(draw, text, font)
    draw.text((x1+(x2-x1-tw)/2, y1+(y2-y1-th)/2), text, fill=FG, font=font)

def draw_ellipse(draw, cx, cy, rx, ry, text, font):
    draw.ellipse([cx-rx, cy-ry, cx+rx, cy+ry], fill=BG, outline=BORDER, width=LINE_W)
    tw, th = text_wh(draw, text, font)
    draw.text((cx-tw/2, cy-th/2), text, fill=FG, font=font)

def draw_stick_figure(draw, cx, cy, font, label):
    """画小人（用例图 actor）"""
    r = 14
    draw.ellipse([cx-r, cy-r, cx+r, cy+r], outline=BORDER, width=2)
    draw.line([(cx, cy+r), (cx, cy+r+28)], fill=BORDER, width=2)
    draw.line([(cx-20, cy+r+10), (cx+20, cy+r+10)], fill=BORDER, width=2)
    draw.line([(cx, cy+r+28), (cx-15, cy+r+48)], fill=BORDER, width=2)
    draw.line([(cx, cy+r+28), (cx+15, cy+r+48)], fill=BORDER, width=2)
    tw, th = text_wh(draw, label, font)
    draw.text((cx-tw/2, cy+r+52), label, fill=FG, font=font)

# ═══════════════════════════════════════════════
# 步骤1：绘制用例图
# ═══════════════════════════════════════════════
def create_usecase():
    W, H = 860, 560
    img = Image.new("RGB", (W,H), BG)
    draw = ImageDraw.Draw(img)
    f_title = get_font(22); f_sys = get_font(16)
    f_uc = get_font(14); f_act = get_font(13)

    # 标题
    title = "系统用例图"
    tw, _ = text_wh(draw, title, f_title)
    draw.text(((W-tw)/2, 14), title, fill=FG, font=f_title)

    # 系统边界框
    SX1, SY1, SX2, SY2 = 160, 60, 750, 510
    draw.rectangle([SX1,SY1,SX2,SY2], outline=BORDER, width=2)
    sys_label = "医疗知识图谱问答系统"
    tw2, _ = text_wh(draw, sys_label, f_sys)
    draw.text(((SX1+SX2-tw2)/2, SY1+8), sys_label, fill=FG, font=f_sys)

    # 用例椭圆（4个主功能 + 子功能扩展）
    use_cases = [
        (420, 135, 110, 26, "提问查询"),
        (420, 210, 110, 26, "查看知识图谱"),
        (420, 285, 110, 26, "浏览疾病列表"),
        (420, 360, 110, 26, "查看疾病详情"),
        (560, 145, 90, 22, "意图识别"),
        (560, 195, 90, 22, "Cypher查询"),
        (560, 310, 90, 22, "关键词搜索"),
        (560, 355, 90, 22, "字母索引"),
        (560, 410, 90, 22, "属性详情展示"),
        (280, 210, 90, 22, "图谱节点搜索"),
        (280, 260, 90, 22, "关系路径浏览"),
    ]
    for (cx,cy,rx,ry,label) in use_cases:
        draw_ellipse(draw, cx, cy, rx, ry, label, f_uc)

    # 关联线：actor -> 主用例
    actor_x = 80
    main_ucs = [135, 210, 285, 360]
    for uc_y in main_ucs:
        draw.line([(actor_x+20, 230), (SX1, uc_y)], fill=BORDER, width=1)

    # 包含关系（虚线+箭头）
    includes = [
        (530, 135, 470, 145),   # 提问查询 -> 意图识别
        (530, 145, 470, 195),   # 提问查询 -> Cypher查询
        (530, 285, 470, 310),   # 浏览疾病列表 -> 关键词搜索
        (530, 295, 470, 355),   # 浏览疾病列表 -> 字母索引
        (530, 360, 470, 410),   # 查看疾病详情 -> 属性展示
        (310, 210, 330, 210),   # 查看图谱 -> 节点搜索
        (310, 225, 330, 260),   # 查看图谱 -> 路径浏览
    ]
    for (x1,y1,x2,y2) in includes:
        # 虚线
        dx, dy = x2-x1, y2-y1
        length = (dx**2+dy**2)**0.5
        if length < 1: continue
        steps = int(length/8)
        for s in range(steps):
            t0 = s/steps; t1 = min((s+0.5)/steps, 1)
            px0 = int(x1+dx*t0); py0 = int(y1+dy*t0)
            px1 = int(x1+dx*t1); py1 = int(y1+dy*t1)
            draw.line([(px0,py0),(px1,py1)], fill=GRAY, width=1)
        # 箭头
        draw.polygon([(x2-8,y2-4),(x2-8,y2+4),(x2,y2)], fill=BORDER)
        # <<include>> 标签
        mx, my = (x1+x2)//2-10, (y1+y2)//2-12
        draw.text((mx, my), "<<include>>", fill=GRAY, font=get_font(10))

    # 绘制 actor（普通用户）
    draw_stick_figure(draw, actor_x, 185, f_act, "普通用户")

    path = os.path.join(CHARTS_DIR, "usecase_bw.png")
    img.save(path, dpi=(150,150))
    print(f"[1] usecase_bw.png 已生成")
    return path

# ═══════════════════════════════════════════════
# 步骤2：拼合功能测试截图
# ═══════════════════════════════════════════════
def create_test_composite():
    imgs_paths = [
        os.path.join(SHOTS_DIR, "09-功能测试-图谱模块.png"),
        os.path.join(SHOTS_DIR, "10-功能测试-问答测试2.png"),
    ]
    imgs = []
    for p in imgs_paths:
        if os.path.exists(p):
            imgs.append(Image.open(p).convert("RGB"))
    if not imgs:
        # 用问答截图代替
        fallback = os.path.join(SHOTS_DIR, "02-问答结果-问答演示.png")
        imgs.append(Image.open(fallback).convert("RGB"))

    if len(imgs) == 1:
        path = os.path.join(CHARTS_DIR, "test_composite.png")
        imgs[0].save(path)
        print(f"[2] test_composite.png (单图) 已生成")
        return path

    # 横向拼合，加黑色分割线
    TARGET_H = 400
    resized = []
    for im in imgs:
        ratio = TARGET_H / im.height
        resized.append(im.resize((int(im.width*ratio), TARGET_H), Image.LANCZOS))

    total_w = sum(r.width for r in resized) + 10*(len(resized)-1)
    composite = Image.new("RGB", (total_w, TARGET_H+50), BG)
    draw = ImageDraw.Draw(composite)
    x = 0
    for i, r in enumerate(resized):
        composite.paste(r, (x, 25))
        if i < len(resized)-1:
            x += r.width
            draw.line([(x+4,0),(x+4,TARGET_H+50)], fill=(180,180,180), width=2)
            x += 10

    # 加小标注 (a) (b)
    f = get_font(14)
    x = 0
    labels = ["(a) 问答功能测试", "(b) 图谱功能测试"]
    for i, r in enumerate(resized):
        lbl = labels[i] if i < len(labels) else f"({chr(97+i)})"
        draw.text((x+10, 5), lbl, fill=FG, font=f)
        x += r.width + 10

    path = os.path.join(CHARTS_DIR, "test_composite.png")
    composite.save(path, dpi=(150,150))
    print(f"[2] test_composite.png 已生成")
    return path

# ═══════════════════════════════════════════════
# 步骤3：插入图片到文档
# ═══════════════════════════════════════════════
def find_para_idx_by_keyword(doc, keyword, need_screenshot_mark=True):
    body = doc.element.body
    all_paras = [e for e in body if e.tag == qn('w:p')]
    for i, p in enumerate(all_paras):
        text = "".join(t.text or "" for t in p.iter(qn('w:t')))
        if keyword in text:
            if not need_screenshot_mark or "截图位置" in text:
                return i
    return -1

def insert_image_replace(doc, para_idx, img_path, caption_text, width_inch=5.5):
    body = doc.element.body
    all_paras = [e for e in body if e.tag == qn('w:p')]
    target = all_paras[para_idx]

    # 图片段落
    img_para = OxmlElement('w:p')
    pPr = OxmlElement('w:pPr')
    jc = OxmlElement('w:jc'); jc.set(qn('w:val'), 'center')
    pPr.append(jc)
    img_para.append(pPr)

    tmp_para = doc.add_paragraph()
    run = tmp_para.add_run()
    run.add_picture(img_path, width=Inches(width_inch))
    pic_run_elem = tmp_para.runs[-1]._element
    img_para.append(copy.deepcopy(pic_run_elem))
    tmp_para._element.getparent().remove(tmp_para._element)

    # 题注段落
    cap_para = OxmlElement('w:p')
    cpPr = OxmlElement('w:pPr')
    cjc = OxmlElement('w:jc'); cjc.set(qn('w:val'), 'center')
    cpPr.append(cjc)
    cap_para.append(cpPr)
    cap_run = OxmlElement('w:r')
    crPr = OxmlElement('w:rPr')
    sz = OxmlElement('w:sz'); sz.set(qn('w:val'), '21')
    crPr.append(sz)
    cap_run.append(crPr)
    t = OxmlElement('w:t'); t.text = caption_text
    cap_run.append(t)
    cap_para.append(cap_run)

    target.addnext(cap_para)
    target.addnext(img_para)
    # 清空原标记段落
    for child in list(target):
        if child.tag in (qn('w:r'), qn('w:hyperlink')):
            target.remove(child)
    print(f"  [OK] 插入: {caption_text}")

# ═══════════════════════════════════════════════
# 步骤4：统一修正全文题注格式
# ═══════════════════════════════════════════════
# 正确的图片题注映射（图号 -> 规范化描述）
CAPTION_MAP = {
    "图3.1": "图3.1  系统用例图",
    "图4.1": "图4.1  系统总体架构图",
    "图4.2": "图4.2  系统功能层次图",
    "图4.3": "图4.3  知识图谱E-R图",
    "图4.4": "图4.4  知识图谱整合E-R图",
    "图4.5": "图4.5  系统整体界面结构图",
    "图5.1": "图5.1  项目目录结构",
    "图5.2": "图5.2  Neo4j Browser知识图谱数据",
    "图5.3": "图5.3  系统首页界面",
    "图5.4": "图5.4  问答结果页面",
    "图5.5": "图5.5  知识图谱可视化",
    "图5.6": "图5.6  疾病列表页面",
    "图5.7": "图5.7  疾病详情页面",
    "图5.8": "图5.8  图谱全局浏览页面",
    "图6.1": "图6.1  系统功能测试结果",
}

def fix_all_captions(doc):
    """扫描全文图片的下一段，统一题注格式"""
    fixed = 0
    for i, para in enumerate(doc.paragraphs):
        has_img = any(run._element.xpath('.//a:blip') for run in para.runs)
        if not has_img:
            continue
        if i+1 >= len(doc.paragraphs):
            continue
        cap_para = doc.paragraphs[i+1]
        cap_text = cap_para.text.strip()
        # 匹配图号
        matched_key = None
        for key in CAPTION_MAP:
            if key in cap_text:
                matched_key = key
                break
        if matched_key is None:
            continue
        correct = CAPTION_MAP[matched_key]
        if cap_text == correct:
            continue  # 已经正确，跳过
        # 修正：清空该段所有 run，重写
        for run in list(cap_para.runs):
            run._element.getparent().remove(run._element)
        new_run = cap_para.add_run(correct)
        new_run.font.size = Pt(10.5)
        cap_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        print(f"  [修正] '{cap_text}' -> '{correct}'")
        fixed += 1
    print(f"  共修正 {fixed} 处题注")


def main():
    # 1. 生成用例图
    usecase_path = create_usecase()
    # 2. 生成测试截图
    test_path = create_test_composite()

    # 3. 插入文档
    print("\n读取文档...")
    doc = Document(DOC_PATH)

    # 插入用例图到第三章
    idx_uc = find_para_idx_by_keyword(doc, "用例图")
    if idx_uc != -1:
        insert_image_replace(doc, idx_uc, usecase_path, "图3.1  系统用例图", width_inch=5.0)
    else:
        print("  [WARN] 未找到用例图标记")

    # 插入功能测试截图到第六章
    idx_test = find_para_idx_by_keyword(doc, "图6.1")
    if idx_test != -1:
        insert_image_replace(doc, idx_test, test_path, "图6.1  系统功能测试结果", width_inch=5.5)
    else:
        print("  [WARN] 未找到图6.1标记")

    # 4. 统一修正题注
    print("\n统一修正全文题注...")
    fix_all_captions(doc)

    print("\n保存文档...")
    doc.save(DOC_PATH)
    print(f"完成! {DOC_PATH}")


if __name__ == "__main__":
    main()
