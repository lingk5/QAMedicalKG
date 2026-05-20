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
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={'width': 1920, 'height': 1080})
        page = context.new_page()

        screenshots = [
            # ('文件名', 'URL', '描述')
            ('01-首页-问答界面', 'http://127.0.0.1:5050/', '医疗问答系统首页'),
            ('02-知识图谱可视化', 'http://127.0.0.1:5050/graph', '图谱可视化页面'),
            ('03-Neo4j数据库', 'http://localhost:7474/', 'Neo4j数据库验证'),
        ]

        for name, url, desc in screenshots:
            try:
                print(f"[SCREENSHOT] {desc} ({name})")
                page.goto(url, wait_until='networkidle', timeout=30000)
                time.sleep(1)

                filepath = os.path.join(screenshot_dir, f'{name}.png')
                page.screenshot(path=filepath, full_page=True)
                print(f"[OK] {name}.png")
            except Exception as e:
                print(f"[FAIL] {name} - {e}")

        # 交互测试 - 在首页输入问题
        try:
            print("\n[TEST] QA Function Test...")
            page.goto('http://127.0.0.1:5050/', wait_until='networkidle', timeout=30000)
            time.sleep(1)

            # 查找输入框并输入问题
            page.fill('input[name="question"], input[type="text"], textarea', '感冒有什么症状')
            page.click('button[type="submit"], .submit-btn, button:has-text("查询")')
            time.sleep(2)

            filepath = os.path.join(screenshot_dir, '04-问答结果-感冒症状.png')
            page.screenshot(path=filepath, full_page=True)
            print(f"[OK] 04-问答结果-感冒症状.png")
        except Exception as e:
            print(f"[FAIL] QA Test - {e}")

        browser.close()
        print("\n[DONE] All screenshots completed!")
        print(f"[PATH] {screenshot_dir}")

if __name__ == '__main__':
    take_screenshots()
