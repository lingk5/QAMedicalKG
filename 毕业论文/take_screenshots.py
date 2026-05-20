# -*- coding: utf-8 -*-
"""
系统截图脚本 —— 使用 Playwright + Edge 自动截图论文所需的所有页面
"""
import os
import time
from playwright.sync_api import sync_playwright

SCREENSHOTS_DIR = r"C:\Users\张阳扬\Desktop\QAMedicalKG\毕业论文\screenshots"
APP_URL = "http://127.0.0.1:5050"

os.makedirs(SCREENSHOTS_DIR, exist_ok=True)


def screenshot(page, filename, full_page=False, wait_ms=1000):
    """截图辅助函数"""
    time.sleep(wait_ms / 1000)
    path = os.path.join(SCREENSHOTS_DIR, filename)
    page.screenshot(path=path, full_page=full_page)
    print(f"  [OK] {filename}")
    return path


def ask_question(page, question, wait_ms=3000):
    """在问答页输入问题并提交"""
    # 确保在问答页
    page.evaluate("switchPage('ask')")
    time.sleep(0.5)
    
    # 清空并输入问题
    textarea = page.locator("#questionInput")
    textarea.fill("")
    textarea.type(question, delay=50)
    time.sleep(0.3)
    
    # 点击提问按钮
    page.locator("#askBtn").click()
    time.sleep(wait_ms / 1000)


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='msedge', headless=True)
        context = browser.new_context(
            viewport={"width": 1920, "height": 1080},
            locale="zh-CN"
        )
        page = context.new_page()

        # ============================================================
        # 1. 系统首页
        # ============================================================
        print("\n[1/9] 截图：系统首页界面...")
        page.goto(APP_URL, wait_until="networkidle")
        time.sleep(2)
        screenshot(page, "5.3_系统首页界面.png")

        # ============================================================
        # 2. 问答结果页 - 感冒有什么症状
        # ============================================================
        print("[2/9] 截图：问答结果页（感冒有什么症状）...")
        ask_question(page, "感冒有什么症状")
        # 等待图谱渲染
        page.wait_for_selector("#graphContainer svg", timeout=10000).is_visible()
        time.sleep(2)
        screenshot(page, "5.4_问答结果页_感冒症状.png")

        # ============================================================
        # 3. 知识图谱可视化
        # ============================================================
        print("[3/9] 截图：知识图谱可视化...")
        # 图谱已经在右侧显示了，直接截当前页面
        screenshot(page, "5.5_知识图谱可视化.png")

        # ============================================================
        # 4. 疾病列表页面
        # ============================================================
        print("[4/9] 截图：疾病列表页面...")
        page.evaluate("switchPage('disease')")
        time.sleep(1.5)
        screenshot(page, "5.6_疾病列表页面.png")

        # ============================================================
        # 5. 疾病详情页面
        # ============================================================
        print("[5/9] 截图：疾病详情页面...")
        # 点击第一个疾病卡片
        first_card = page.locator(".disease-card").first
        if first_card.count() > 0:
            first_card.click()
            time.sleep(2)
            screenshot(page, "5.7_疾病详情页面.png")
        else:
            # 通过JS触发详情
            page.evaluate("showDiseaseDetail('感冒')")
            time.sleep(2)
            screenshot(page, "5.7_疾病详情页面.png")

        # ============================================================
        # 6. 图谱全局浏览页面
        # ============================================================
        print("[6/9] 截图：图谱全局浏览页面...")
        page.evaluate("switchPage('graph')")
        time.sleep(1)
        # 尝试搜索一个词来展示图谱
        graph_input = page.locator("#graphSearchInput")
        if graph_input.count() > 0:
            graph_input.fill("感冒")
            time.sleep(0.5)
            page.evaluate("searchGraph()")
            time.sleep(3)
        screenshot(page, "5.8_图谱全局浏览页面.png")

        # ============================================================
        # 7-9. 功能测试截图
        # ============================================================
        print("[7/9] 截图：功能测试（糖尿病吃什么药）...")
        ask_question(page, "糖尿病吃什么药")
        page.wait_for_selector("#graphContainer svg", timeout=10000)
        time.sleep(2)
        screenshot(page, "6.1a_测试_糖尿病吃什么药.png")

        print("[8/9] 截图：功能测试（高血压不能吃什么）...")
        ask_question(page, "高血压不能吃什么")
        page.wait_for_selector("#graphContainer svg", timeout=10000)
        time.sleep(2)
        screenshot(page, "6.1b_测试_高血压不能吃什么.png")

        print("[9/9] 截图：功能测试（肺炎需要做什么检查）...")
        ask_question(page, "肺炎需要做什么检查")
        page.wait_for_selector("#graphContainer svg", timeout=10000)
        time.sleep(2)
        screenshot(page, "6.1c_测试_肺炎需要做什么检查.png")

        browser.close()

    print(f"\n===== 全部截图完成！=====")
    print(f"保存目录: {SCREENSHOTS_DIR}")
    # 列出所有截图文件
    files = sorted(os.listdir(SCREENSHOTS_DIR))
    for f in files:
        fpath = os.path.join(SCREENSHOTS_DIR, f)
        size_kb = os.path.getsize(fpath) / 1024
        print(f"  {f} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
