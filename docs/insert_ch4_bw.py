"""
将白底黑字版第四章图片插入唯一版本.docx
只替换：图4.1、图4.2、图4.5
保留不动：图4.3（E-R图）、图4.4（整合E-R图）
"""
import sys
import os
import copy
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import lxml.etree as etree

DOC_PATH    = r"C:\Users\张阳扬\Desktop\QAMedicalKG\毕业论文\唯一版本.docx"
CHARTS_DIR  = r"C:\Users\张阳扬\Desktop\QAMedicalKG\docs\charts"

# 需要替换的图片 key -> (标记文字中的关键词, 图片文件, 题注, 宽度英寸)
REPLACEMENTS = {
    "arch": {
        "keyword": "图4.1",
        "img":     os.path.join(CHARTS_DIR, "architecture_bw.png"),
        "caption": "图4.1  系统总体架构图",
        "width":   5.8,
    },
    "func": {
        "keyword": "图4.2",
        "img":     os.path.join(CHARTS_DIR, "function_hierarchy_bw.png"),
        "caption": "图4.2  系统功能层次图",
        "width":   5.8,
    },
    "ui": {
        "keyword": "图4.5",
        "img":     os.path.join(CHARTS_DIR, "ui_structure_bw.png"),
        "caption": "图4.5  系统整体界面结构图",
        "width":   5.5,
    },
}


def set_para_center(para):
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER


def insert_image_after(doc, para_idx, img_path, caption_text, width_inch):
    """在指定段落索引后插入图片段落 + 题注段落，并删除原标记段落"""
    body = doc.element.body
    # 获取所有 <w:p> 元素（注意 body 中还有 <w:sectPr> 等）
    all_paras = [e for e in body if e.tag == qn('w:p')]

    target_para_elem = all_paras[para_idx]

    # ── 创建图片段落 ──
    img_para = OxmlElement('w:p')
    pPr = OxmlElement('w:pPr')
    jc = OxmlElement('w:jc')
    jc.set(qn('w:val'), 'center')
    pPr.append(jc)
    img_para.append(pPr)

    run_elem = OxmlElement('w:r')
    drawing = doc.inline_shapes._body  # 借用 body，不实际用
    # 用 python-docx 的 paragraph 机制生成图片 run
    # 先建一个临时段落，再把 run 取出
    tmp_para = doc.add_paragraph()
    run = tmp_para.add_run()
    run.add_picture(img_path, width=Inches(width_inch))
    pic_run_elem = tmp_para.runs[-1]._element
    # 从 body 末尾的临时段落取出 run，放到 img_para
    img_para.append(copy.deepcopy(pic_run_elem))
    # 删除临时段落
    tmp_para._element.getparent().remove(tmp_para._element)

    # ── 创建题注段落 ──
    cap_para = OxmlElement('w:p')
    cpPr = OxmlElement('w:pPr')
    cjc = OxmlElement('w:jc')
    cjc.set(qn('w:val'), 'center')
    cpPr.append(cjc)
    # 题注字号小5
    crPr_container = OxmlElement('w:rPr')
    sz = OxmlElement('w:sz')
    sz.set(qn('w:val'), '21')   # 小5 = 10.5pt = 21半点
    crPr_container.append(sz)
    cpPr.append(crPr_container)
    cap_para.append(cpPr)

    cap_run = OxmlElement('w:r')
    crPr2 = OxmlElement('w:rPr')
    sz2 = OxmlElement('w:sz')
    sz2.set(qn('w:val'), '21')
    crPr2.append(sz2)
    cap_run.append(crPr2)
    t = OxmlElement('w:t')
    t.text = caption_text
    cap_run.append(t)
    cap_para.append(cap_run)

    # ── 替换原标记段落 ──
    # 先在标记段落后插入题注，再插入图片（插入顺序：图片在前、题注在后）
    target_para_elem.addnext(cap_para)
    target_para_elem.addnext(img_para)
    # 清空原标记段落文字（保留段落格式）
    for child in list(target_para_elem):
        if child.tag in (qn('w:r'), qn('w:hyperlink')):
            target_para_elem.remove(child)

    print(f"  已插入: {caption_text}")


def find_para_index(doc, keyword):
    """找到包含 keyword 的段落在 body 中的下标"""
    body = doc.element.body
    all_paras = [e for e in body if e.tag == qn('w:p')]
    for i, p in enumerate(all_paras):
        text = "".join(t.text or "" for t in p.iter(qn('w:t')))
        if keyword in text and "截图位置" in text:
            return i
    return -1


def main():
    print(f"读取文档: {DOC_PATH}")
    doc = Document(DOC_PATH)

    for key, info in REPLACEMENTS.items():
        keyword = info["keyword"]
        img_path = info["img"]
        caption  = info["caption"]
        width    = info["width"]

        if not os.path.exists(img_path):
            print(f"  [SKIP] 图片不存在: {img_path}")
            continue

        idx = find_para_index(doc, keyword)
        if idx == -1:
            print(f"  [SKIP] 未找到标记段落: {keyword}")
            continue

        print(f"  找到段落 #{idx}，关键词: {keyword}")
        insert_image_after(doc, idx, img_path, caption, width)

    print("保存文档...")
    doc.save(DOC_PATH)
    print(f"完成! 已保存到: {DOC_PATH}")


if __name__ == "__main__":
    main()
