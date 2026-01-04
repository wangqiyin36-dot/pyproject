# -*- coding: utf-8 -*-
"""
Selenium Web自动化测试示例

此示例展示了如何使用Selenium进行Web自动化测试，包括：
1. 浏览器初始化
2. 页面访问
3. 元素定位与交互
4. 结果验证
5. 资源清理
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
import time


def selenium_baidu_example():
    """百度搜索自动化测试示例"""
    # 1. 初始化浏览器驱动
    # 使用Chrome浏览器的headless模式（无界面）
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # 无界面模式
    chrome_options.add_argument("--no-sandbox")  # 解决DevToolsActivePort文件不存在的报错
    chrome_options.add_argument("--disable-dev-shm-usage")  # 克服资源限制
    chrome_options.add_argument("--window-size=1920,1080")  # 设置浏览器窗口大小
    
    driver = webdriver.Chrome(options=chrome_options)
    
    try:
        # 2. 访问百度首页
        driver.get("https://www.baidu.com")
        print("已访问百度首页")
        driver.maximize_window()# 最大化浏览器窗口
        # 3. 设置隐式等待（最多等待10秒）
        driver.implicitly_wait(10)
        
        # 4. 定位搜索输入框并输入内容

        search_input = driver.find_element(By.ID, "kw")
        search_input.clear()# 清空输入框
        search_input.send_keys("Selenium Web自动化测试")
        print("已输入搜索关键词")
        
        # 5. 定位搜索按钮并点击（或使用回车键）
        # search_button = driver.find_element(By.ID, "su")
        # search_button.click()
        search_input.send_keys(Keys.RETURN)
        print("已执行搜索")
        
        # 6. 等待搜索结果加载
        time.sleep(2)  # 简单等待，实际项目中建议使用显式等待
        
        # 7. 验证搜索结果
        # 检查页面标题是否包含搜索关键词
        assert "Selenium Web自动化测试" in driver.title, "搜索结果页面标题不符合预期"
        print(f"页面标题验证通过：{driver.title}")
        
        # 8. 获取搜索结果数量
        results = driver.find_elements(By.CSS_SELECTOR, ".result.c-container")
        print(f"找到{len(results)}个搜索结果")
        
        # 9. 点击第一个搜索结果
        if results:
            first_result = results[0].find_element(By.TAG_NAME, "a")
            print(f"第一个搜索结果：{first_result.text}")
            # first_result.click()
            # print("已点击第一个搜索结果")
        
        # 10. 截图保存
        driver.save_screenshot("baidu_search_result.png")
        print("已保存搜索结果截图")
        
        return "Selenium百度搜索自动化测试执行成功！"
        
    except Exception as e:
        print(f"测试过程中发生错误：{str(e)}")
        raise
    finally:
        # 11. 关闭浏览器
        time.sleep(3)  # 等待查看结果
        driver.quit()
        print("已关闭浏览器")


if __name__ == "__main__":
    """主函数"""
    try:
        result = selenium_baidu_example()
        print(f"\n{result}")
    except Exception as e:
        print(f"\n测试失败：{str(e)}")
