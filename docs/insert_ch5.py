# -*- coding: utf-8 -*-
"""
将系统实现（第五章）截图插入到唯一版本.docx
"""
from docx import Document
from docx.shared import Inches, Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os, copy

# ======== 路径配置 ========
SS = r'C:\Users\张阳扬\Desktop\QAMedicalKG\docs\screenshots'
thesis_path = r'C:\Users\张阳扬\Desktop\QAMedicalKG\毕业论文\唯一版本.docx'
output_path = r'C:\Users\张阳扬\Desktop\QAMedicalKG\毕业论文\唯一版本.docx'

# ======== 截图映射 ========
# 段落索引 -> (图片路径, 题注文字)
insertions = [
    (140, os.path.join(SS, '07-首页-完整界面.png'),          '图5.1 项目目录结构截图'),
    (157, os.path.join(SS, '03-Neo4j数据库.png'),             '图5.2 Neo4j Browser中查看知识图谱数据'),
    (192, os.path.join(SS, '01-首页-智能问答界面.png'),       '图5.3 系统首页界面截图'),
    (194, os.path.join(SS, '02-问答结果-问答演示.png'),       '图5.4 问答结果页面截图'),
    (195, os.path.join(SS, '03-图谱浏览-全局视图.png'),       '图5.5 知识图谱可视化截图'),
    (197, os.path.join(SS, '05-疾病百科-列表页.png'),         '图5.6 疾病列表页面截图'),
    (198, os.path.join(SS, '08-疾病详情页面.png'),            '图5.7 疾病详情页面截图'),
    (199, os.path.join(SS, '03-图谱浏览-全局视图.png'),       '图5.8 图谱全局浏览页面截图'),
]

def set_para_center(para):
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER

def insert_image_block(doc, placeholder_idx, img_path, caption_text):
    """
    将段落 placeholder_idx 的文本替换为：
      [图片居中]
      [题注居中，小五号]
    """
    para = doc.paragraphs[placeholder_idx]

    # 1. 清除标记文字，改成图片段落
    for run in para.runs:
        run.text = ''
    para.clear()          # 清除所有 runs
    set_para_center(para)
    run = para.add_run()
    run.add_picture(img_path, width=Inches(5.5))

    # 2. 在图片下方插入题注
    #    需要在 para 之后插入新段落
    #    python-docx 没有原生 insert_after，需要操作 XML
    new_p = OxmlElement('w:p')

    # 对齐：居中
    pPr = OxmlElement('w:pPr')
    jc = OxmlElement('w:jc')
    jc.set(qn('w:val'), 'center')
    pPr.append(jc)
    new_p.append(pPr)

    # 文字 run
    r = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    sz = OxmlElement('w:sz')
    sz.set(qn('w:val'), '18')   # 9pt = 18 half-points (小五号)
    rPr.append(sz)
    r.append(rPr)

    t = OxmlElement('w:t')
    t.text = caption_text
    r.append(t)
    new_p.append(r)

    # 插到当前段落后面
    para._element.addnext(new_p)

def main():
    print("="*60)
    print("唯一版本.docx - 第五章截图插入")
    print("="*60)

    doc = Document(thesis_path)
    print(f"段落总数: {len(doc.paragraphs)}")

    # 倒序插入，避免索引偏移
    for idx, img_path, caption in sorted(insertions, key=lambda x: x[0], reverse=True):
        if not os.path.exists(img_path):
            print(f"[SKIP] 图片不存在: {img_path}")
            continue
        para_text = doc.paragraphs[idx].text.strip()[:60]
        insert_image_block(doc, idx, img_path, caption)
        print(f"[OK] 段落{idx} -> {caption}")

    doc.save(output_path)
    print(f"\n保存完成: {output_path}")
    print("="*60)

if __name__ == '__main__':
    main()
