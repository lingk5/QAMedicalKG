"""
将重构后的第五章内容插入Word文档，并插入SVG图片
"""
import os
import zipfile
import shutil
from PIL import Image

# 路径配置
DOCS_DIR = r'C:\Users\张阳扬\Desktop\QAMedicalKG\docs'
IMG_DIR = os.path.join(DOCS_DIR, 'chapter5_images')

def svg_to_png(svg_path, png_path, width=900):
    """将SVG转换为PNG"""
    try:
        img = Image.open(svg_path)
        # 保持宽高比
        ratio = width / img.width
        new_height = int(img.height * ratio)
        img = img.resize((width, new_height), Image.Resampling.LANCZOS)
        img.save(png_path, 'PNG')
        print(f"已转换: {png_path}")
        return True
    except Exception as e:
        print(f"转换失败: {e}")
        return False

def get_image_list():
    """获取需要插入的图片列表"""
    images = {
        '图5.1': os.path.join(DOCS_DIR, '图5.1_项目目录结构.svg'),
        '图5.2': os.path.join(DOCS_DIR, '图5.2_Neo4j知识图谱.svg'),
        '图5.3': os.path.join(DOCS_DIR, 'screenshots', '01-首页-智能问答界面.png'),
        '图5.4': os.path.join(DOCS_DIR, 'screenshots', '02-问答结果-感冒症状.png'),
        '图5.5': os.path.join(DOCS_DIR, 'screenshots', '02-知识图谱可视化.png'),
        '图5.6': os.path.join(DOCS_DIR, 'screenshots', '05-疾病百科-列表页.png'),
        '图5.7': os.path.join(DOCS_DIR, 'screenshots', '08-疾病详情页面.png'),
        '图5.8': os.path.join(DOCS_DIR, 'screenshots', '03-图谱浏览-全局视图.png'),
    }
    return images

def main():
    print("=" * 60)
    print("第五章系统实现重构 - 图片准备")
    print("=" * 60)

    # 创建图片输出目录
    if not os.path.exists(IMG_DIR):
        os.makedirs(IMG_DIR)

    # 转换SVG图片为PNG
    images = get_image_list()
    png_images = {}

    for fig_name, src_path in images.items():
        if not os.path.exists(src_path):
            print(f"文件不存在: {src_path}")
            continue

        png_path = os.path.join(IMG_DIR, f'{fig_name}.png')
        if src_path.endswith('.svg'):
            # SVG转PNG
            svg_to_png(src_path, png_path)
        else:
            # 直接复制PNG
            shutil.copy(src_path, png_path)
            print(f"已复制: {png_path}")

        png_images[fig_name] = png_path

    print("\n" + "=" * 60)
    print("图片准备完成！")
    print("=" * 60)
    print(f"\n图片保存在: {IMG_DIR}")
    print("\n生成的图片:")
    for fig_name, img_path in png_images.items():
        if os.path.exists(img_path):
            img = Image.open(img_path)
            print(f"  {fig_name}: {img.size[0]}x{img.size[1]}")

    print("\n" + "=" * 60)
    print("下一步操作指南")
    print("=" * 60)
    print("""
请打开Word文档，将以下图片按顺序插入到第五章中：

1. 打开: 毕业论文/唯一版本.docx
2. 定位到第五章"系统实现"
3. 删除现有的空占位符段落
4. 按以下结构重新撰写内容并插入图片:

=== 第五章 系统实现 ===

5.1 开发环境与项目组织
[插入 图5.1_项目目录结构.png]
[描述项目结构和主要文件]

5.2 知识图谱构建实现
[插入 图5.2_Neo4j知识图谱.png]
[描述知识图谱构建流程]

5.3 智能问答模块实现
[5.3.1-5.3.4 描述四个子模块]

5.4 系统首页实现
[插入 图5.3_首页界面.png]

5.5 问答结果与图谱可视化实现
[插入 图5.4_问答结果.png]
[插入 图5.5_知识图谱可视化.png]

5.6 疾病百科模块实现
[插入 图5.6_疾病列表.png]
[插入 图5.7_疾病详情.png]

5.7 图谱全局浏览模块实现
[插入 图5.8_图谱浏览.png]

5.8 Web应用与API实现
5.9 配置管理实现

详细的内容请参考: docs/第5章_系统实现_重构内容.md
""")

if __name__ == '__main__':
    main()
