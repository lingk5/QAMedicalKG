# -*- coding: utf-8 -*-
"""
将截图和图表插入到论文中
"""
from docx import Document
from docx.shared import Inches, Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
import os

# 目录配置
screenshot_dir = r'C:\Users\张阳扬\Desktop\QAMedicalKG\docs\screenshots'
chart_dir = r'C:\Users\张阳扬\Desktop\QAMedicalKG\docs\charts'
thesis_dir = r'C:\Users\张阳扬\Desktop\QAMedicalKG\毕业论文'
output_dir = r'C:\Users\张阳扬\Desktop\QAMedicalKG\毕业论文'

# 图片映射：论文图号 -> 图片文件
image_mapping = {
    # 第三章 - 系统需求分析
    '普通用户用例图': 'usecase.png',
    '业务流程图1': 'flowchart1.png',
    '业务流程图2': 'flowchart2.png',
    '业务流程图3': 'flowchart3.png',
    
    # 第四章 - 系统设计
    '图4.1': 'architecture.png',
    '图4.2': 'function_hierarchy.png',
    '图4.3': 'er_diagram.png',
    '图4.4': 'er_diagram_full.png',
    '图4.5': 'ui_structure.png',
    
    # 第五章 - 系统实现
    '图5.1': '02-知识图谱可视化.png',  # 项目目录结构
    '图5.2': '03-Neo4j数据库.png',
    '图5.3': '01-首页-智能问答界面.png',
    '图5.4': '02-问答结果-问答演示.png',
    '图5.5': '03-图谱浏览-全局视图.png',
    '图5.6': '05-疾病百科-列表页.png',
    '图5.7': '08-疾病详情页面.png',
    '图5.8': '03-图谱浏览-全局视图.png',
    
    # 第六章 - 系统测试
    '图6.1': '09-功能测试-图谱模块.png',
}

def get_image_path(key):
    """获取图片路径"""
    filename = image_mapping.get(key)
    if not filename:
        return None
    
    # 先在charts目录查找
    path = os.path.join(chart_dir, filename)
    if os.path.exists(path):
        return path
    
    # 再在screenshots目录查找
    path = os.path.join(screenshot_dir, filename)
    if os.path.exists(path):
        return path
    
    return None

def insert_image_after_paragraph(doc, target_text, image_path, caption=None):
    """在包含目标文本的段落后面插入图片"""
    for i, para in enumerate(doc.paragraphs):
        if target_text in para.text:
            # 找到段落后的位置
            insert_pos = i + 1
            
            # 添加图片
            if image_path and os.path.exists(image_path):
                # 创建新的段落并添加图片
                new_para = doc.paragraphs[insert_pos] if insert_pos < len(doc.paragraphs) else doc.add_paragraph()
                
                # 在段落中添加图片
                run = new_para.add_run()
                run.add_picture(image_path, width=Inches(5.5))  # 宽度6英寸
                new_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                
                # 添加图题
                if caption:
                    caption_para = doc.paragraphs[insert_pos + 1]
                    caption_para.text = caption
                    caption_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    run = caption_para.runs[0]
                    run.font.size = Pt(10)
                
                return True
    return False

def find_and_replace(doc):
    """查找所有截图位置并插入图片"""
    changes = []
    
    # 定义论文中需要的图片和对应的段落文本
    replacements = [
        # 第三章
        ('普通用户用例图（包含"提问查询"、"查看知识图谱"、"浏览疾病列表"、"查看疾病详情"等用例）', 
         '普通用户用例图', 'charts/usecase.png'),
        ('业务流程图1 —— 问答复流程（泳道图），展示从用户输入问题到返回答案的完整流程',
         '问答复流程图', 'charts/flowchart1.png'),
        ('业务流程图2 —— 知识图谱浏览流程，展示用户搜索实体和浏览关系网络的流程',
         '知识图谱浏览流程图', 'charts/flowchart2.png'),
        ('业务流程图3 —— 疾病详情查询流程，展示用户从列表页进入详情页的流程',
         '疾病详情查询流程图', 'charts/flowchart3.png'),
        
        # 第四章
        ('图4.1 系统总体架构图 —— 展示表现层、业务逻辑层、数据访问层的三层架构',
         '系统总体架构图', 'charts/architecture.png'),
        ('图4.2 系统功能层次图 —— 展示问答模块、可视化模块、疾病详情模块、疾病列表模块、统计模块的层次结构',
         '系统功能层次图', 'charts/function_hierarchy.png'),
        ('图4.3 知识图谱E-R图（单个实体关系图） —— 展示Disease、Symptom、Drug、Food、Check、Department等实体及其关系',
         '知识图谱E-R图', 'charts/er_diagram.png'),
        ('图4.4 知识图谱整合E-R图 —— 展示所有实体和关系的整体关系图',
         '知识图谱整合E-R图', 'charts/er_diagram_full.png'),
        
        # 第五章
        ('图5.1 项目目录结构截图', '项目目录结构', 'screenshots/02-知识图谱可视化.png'),
        ('图5.2 Neo4j Browser中查看知识图谱数据（执行 MATCH (n:Disease) RETURN count(n) 等查询语句的截图）',
         'Neo4j数据库查询', 'screenshots/03-Neo4j数据库.png'),
        ('图5.3 系统首页界面截图 —— 展示搜索输入框和问答区域',
         '系统首页界面', 'screenshots/01-首页-智能问答界面.png'),
        ('图5.4 问答结果页面截图 —— 展示一个具体的问答结果，如输入"感冒有什么症状"后的返回结果',
         '问答结果页面', 'screenshots/02-问答结果-问答演示.png'),
        ('图5.5 知识图谱可视化截图 —— 展示力导向图中节点和关系的渲染效果',
         '知识图谱可视化', 'screenshots/03-图谱浏览-全局视图.png'),
        ('图5.6 疾病列表页面截图 —— 展示疾病卡片列表和搜索功能',
         '疾病列表页面', 'screenshots/05-疾病百科-列表页.png'),
        ('图5.7 疾病详情页面截图 —— 展示某个疾病的完整信息',
         '疾病详情页面', 'screenshots/08-疾病详情页面.png'),
        ('图5.8 图谱全局浏览页面截图 —— 展示全局图谱的随机采样视图',
         '图谱全局浏览', 'screenshots/03-图谱浏览-全局视图.png'),
        
        # 第六章
        ('图6.1 功能测试执行截图 —— 展示2-3个测试用例的实际执行结果',
         '功能测试截图', 'screenshots/09-功能测试-图谱模块.png'),
    ]
    
    for old_text, title, img_rel_path in replacements:
        img_path = os.path.join(r'C:\Users\张阳扬\Desktop\QAMedicalKG\docs', img_rel_path)
        
        if os.path.exists(img_path):
            for i, para in enumerate(doc.paragraphs):
                if old_text in para.text:
                    # 替换标记文本为空
                    para.text = para.text.replace(old_text, '')
                    
                    # 在下一个段落插入图片
                    insert_idx = i + 1
                    
                    # 如果下一段是非空段落，先清空它作为图题
                    if insert_idx < len(doc.paragraphs):
                        next_para = doc.paragraphs[insert_idx]
                        if next_para.text.strip() == '' or '截图位置' in next_para.text:
                            # 添加图题
                            next_para.text = f'图{title}'
                            next_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                            run = next_para.runs[0]
                            run.font.size = Pt(10)
                            insert_idx += 1
                    
                    # 添加图片
                    img_para = doc.paragraphs[insert_idx] if insert_idx < len(doc.paragraphs) else doc.add_paragraph()
                    run = img_para.add_run()
                    run.add_picture(img_path, width=Inches(5.5))
                    img_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    
                    changes.append(f"OK: {title}")
                    break
        else:
            changes.append(f"MISSING: {img_rel_path}")
    
    return changes

def main():
    print("=" * 60)
    print("论文图片插入工具")
    print("=" * 60)
    
    # 加载论文
    thesis_path = os.path.join(thesis_dir, '基于Python+neo4j的知识图谱医药问答系统的设计与实现_重写版.docx')
    doc = Document(thesis_path)
    
    print(f"\n加载论文: {thesis_path}")
    print(f"段落数: {len(doc.paragraphs)}")
    
    # 执行替换
    print("\n开始插入图片...")
    changes = find_and_replace(doc)
    
    for change in changes:
        print(f"  {change}")
    
    # 保存
    output_path = os.path.join(output_dir, '基于Python+neo4j的知识图谱医药问答系统的设计与实现_插图版.docx')
    doc.save(output_path)
    
    print(f"\n完成！保存到: {output_path}")
    print("=" * 60)

if __name__ == '__main__':
    main()
