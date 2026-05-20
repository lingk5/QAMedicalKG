# -*- coding: utf-8 -*-
"""
将缺失的图片插入到论文中
"""
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

# 目录配置
screenshot_dir = r'C:\Users\张阳扬\Desktop\QAMedicalKG\docs\screenshots'
chart_dir = r'C:\Users\张阳扬\Desktop\QAMedicalKG\docs\charts'
thesis_path = r'C:\Users\张阳扬\Desktop\QAMedicalKG\毕业论文\基于Python+neo4j的知识图谱医药问答系统的设计与实现_插图版.docx'

def main():
    print("=" * 60)
    print("补充插入缺失图片")
    print("=" * 60)
    
    doc = Document(thesis_path)
    
    # 需要插入的图片映射：段落索引 -> (图片路径, 图号)
    insertions = [
        # 段落80：问答复流程图
        (80, os.path.join(chart_dir, 'flowchart1.png'), '图3.2 问答复流程图'),
        # 段落89：知识图谱浏览流程
        (89, os.path.join(chart_dir, 'flowchart2.png'), '图3.3 知识图谱浏览流程图'),
        # 段落90：疾病详情查询流程
        (90, os.path.join(chart_dir, 'flowchart3.png'), '图3.4 疾病详情查询流程图'),
        # 段落117：E-R图
        (117, os.path.join(chart_dir, 'er_diagram.png'), '图4.3 知识图谱E-R图'),
        # 段落130：界面结构图
        (130, os.path.join(chart_dir, 'ui_structure.png'), '图4.5 系统整体界面结构图'),
        # 段落195：知识图谱可视化
        (195, os.path.join(screenshot_dir, '03-图谱浏览-全局视图.png'), '图5.5 知识图谱可视化截图'),
        # 段落198：疾病详情页面
        (198, os.path.join(screenshot_dir, '08-疾病详情页面.png'), '图5.7 疾病详情页面截图'),
        # 段落199：图谱全局浏览
        (199, os.path.join(screenshot_dir, '03-图谱浏览-全局视图.png'), '图5.8 图谱全局浏览页面截图'),
    ]
    
    for para_idx, img_path, caption in insertions:
        if os.path.exists(img_path):
            # 找到段落
            para = doc.paragraphs[para_idx]
            
            # 清空段落文本
            para.text = caption
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = para.runs[0] if para.runs else para.add_run()
            run.font.size = Pt(10)
            
            # 在下一个段落插入图片
            if para_idx + 1 < len(doc.paragraphs):
                img_para = doc.paragraphs[para_idx + 1]
                run = img_para.add_run()
                run.add_picture(img_path, width=Inches(5.5))
                img_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                print(f"OK: {caption}")
            else:
                print(f"FAIL: 段落{para_idx}后无位置")
        else:
            print(f"MISSING: {img_path}")
    
    # 保存
    doc.save(thesis_path)
    print(f"\n完成！已保存到: {thesis_path}")
    print("=" * 60)

if __name__ == '__main__':
    main()
