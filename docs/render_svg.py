"""将Mermaid图表渲染为SVG - 使用本地HTML文件 + file:// URL"""
import sys, os, glob, time, tempfile, shutil

def render_svg(mmd_content, output_path):
    from playwright.sync_api import sync_playwright

    # 读取模板
    template_dir = r'c:\Users\张阳扬\Desktop\QAMedicalKG\docs'
    template_path = os.path.join(template_dir, 'template.html')

    with open(template_path, 'r', encoding='utf-8') as f:
        html_template = f.read()

    # 替换占位符
    html = html_template.replace('%%MMD_CONTENT%%', mmd_content)

    # 创建临时HTML文件
    temp_dir = tempfile.mkdtemp()
    temp_html = os.path.join(temp_dir, 'diagram.html')

    with open(temp_html, 'w', encoding='utf-8') as f:
        f.write(html)

    print(f'  Temp HTML: {temp_html}')

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={'width': 1600, 'height': 1200})

        # 打开本地文件
        file_url = f'file:///{temp_html.replace(os.sep, "/")}'
        print(f'  Loading: {file_url}')

        page.goto(file_url, timeout=60000)

        # 等待SVG渲染完成
        try:
            page.wait_for_selector('.mermaid svg', timeout=60000)
            print('  SVG found, waiting for layout...')
            page.wait_for_timeout(3000)
        except Exception as e:
            print(f'  Warning: {e}')

        # 检查是否有错误
        errors = []
        try:
            errors = page.evaluate('window.__mermaidErrors || []')
        except:
            pass

        svg_elements = page.locator('.mermaid svg').all()
        if not svg_elements:
            print('  Error: No SVG found!')
            browser.close()
            shutil.rmtree(temp_dir, ignore_errors=True)
            return False

        svg = page.locator('.mermaid svg').first
        svg_content = svg.inner_html()
        bbox = svg.bounding_box()

        if bbox is None:
            print('  Error: SVG has no bounding box!')
            browser.close()
            shutil.rmtree(temp_dir, ignore_errors=True)
            return False

        # 构建完整SVG，白底
        width = int(bbox['width'])
        height = int(bbox['height'])

        full_svg = f'''<svg xmlns="http://www.w3.org/2000/svg"
  width="{width}" height="{height}"
  viewBox="0 0 {width} {height}">
  <rect width="100%" height="100%" fill="white"/>
{svg_content}
</svg>'''

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(full_svg)

        browser.close()

    # 清理临时文件
    shutil.rmtree(temp_dir, ignore_errors=True)

    print(f'  Done: {output_path}')
    return True


def main():
    docs_dir = r'c:\Users\张阳扬\Desktop\QAMedicalKG\docs'

    # 只处理图3.5.x的mmd文件
    mmd_files = [f for f in sorted(glob.glob(os.path.join(docs_dir, '*.mmd')))
                 if '3.5' in os.path.basename(f)]

    print(f'Found {len(mmd_files)} MMD files to process')
    print()

    for i, mmd_path in enumerate(mmd_files):
        svg_path = mmd_path.replace('.mmd', '.svg')
        print(f'[{i+1}/{len(mmd_files)}] Processing: {os.path.basename(mmd_path)}')

        with open(mmd_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # 移除%%注释行
        lines = [line for line in content.split('\n') if not line.strip().startswith('%%')]
        content = '\n'.join(lines)

        try:
            success = render_svg(content, svg_path)
            if not success:
                print(f'  FAILED: {mmd_path}')
        except Exception as e:
            print(f'  Error: {e}')

        print()

    print('All done!')


if __name__ == '__main__':
    main()
