"""
论文截图脚本 - 批量截取系统界面
"""
from playwright.sync_api import sync_playwright
import time
import os

# 创建截图目录
screenshot_dir = os.path.join(os.path.dirname(__file__), 'docs', 'screenshots')
os.makedirs(screenshot_dir, exist_ok=True)

def take_screenshots():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(viewport={'width': 1920, 'height': 1080})
        page = context.new_page()

        # 1. 首页 - 智能问答
        print("[1/7] Screenshot: Homepage - QA Interface")
        page.goto('http://127.0.0.1:5050/', wait_until='networkidle', timeout=30000)
        time.sleep(2)
        page.screenshot(path=os.path.join(screenshot_dir, '01-首页-智能问答界面.png'), full_page=True)

        # 2. 输入问题并获取答案
        print("[2/7] Test: QA - What are symptoms of cold")
        page.fill('textarea#questionInput', 'What are symptoms of cold')
        page.click('#askBtn')
        time.sleep(3)
        page.screenshot(path=os.path.join(screenshot_dir, '02-问答结果-问答演示.png'), full_page=True)

        # 3. 切换到图谱浏览页
        print("[3/7] Screenshot: Graph Browse Page")
        page.click('#navGraph')
        time.sleep(3)
        page.screenshot(path=os.path.join(screenshot_dir, '03-图谱浏览-全局视图.png'), full_page=True)

        # 4. 图谱浏览 - 点击搜索按钮
        print("[4/7] Test: Graph Search")
        page.fill('#graphSearchInput', 'diabetes')
        page.locator('.graph-toolbar .btn-ask').click()
        time.sleep(3)
        page.screenshot(path=os.path.join(screenshot_dir, '04-图谱浏览-搜索演示.png'), full_page=True)

        # 5. 切换到疾病百科页
        print("[5/7] Screenshot: Disease Encyclopedia")
        page.click('#navDisease')
        time.sleep(3)
        page.screenshot(path=os.path.join(screenshot_dir, '05-疾病百科-列表页.png'), full_page=True)

        # 6. 疾病百科 - 点击搜索
        print("[6/7] Test: Disease Search")
        page.fill('#diseaseSearchInput', 'hypertension')
        page.locator('#pageDisease .btn-ask').click()
        time.sleep(2)
        page.screenshot(path=os.path.join(screenshot_dir, '06-疾病百科-搜索结果.png'), full_page=True)

        # 7. 返回首页再次截图
        print("[7/7] Screenshot: Homepage again")
        page.click('#navAsk')
        time.sleep(2)
        page.screenshot(path=os.path.join(screenshot_dir, '07-首页-完整界面.png'), full_page=True)

        browser.close()
        print("\n" + "="*50)
        print("All screenshots completed!")
        print(f"Location: {screenshot_dir}")
        print("="*50)

if __name__ == '__main__':
    take_screenshots()
