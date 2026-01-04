# -*- coding: utf-8 -*-
"""
Selenium 简单示例（无浏览器驱动依赖）

此示例展示了如何使用Selenium进行基本操作，包括：
1. 使用HTML字符串创建本地页面
2. 元素定位与内容提取
3. 基本的交互操作
4. 无需真实浏览器环境的简单测试
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By


# 简单的HTML测试页面
TEST_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Selenium测试页面</title>
</head>
<body>
    <h1>欢迎使用Selenium</h1>
    <div id="content">
        <p class="description">这是一个用于Selenium测试的简单页面。</p>
        <ul class="items">
            <li>Web自动化测试</li>
            <li>元素定位</li>
            <li>页面交互</li>
        </ul>
        <input type="text" id="test-input" value="初始值">
        <button id="test-button">点击我</button>
        <div id="result" style="display:none;">按钮已点击！</div>
    </div>
    
    <script>
        // 添加简单的交互
        document.getElementById('test-button').onclick = function() {
            var resultDiv = document.getElementById('result');
            resultDiv.style.display = 'block';
        };
    </script>
</body>
</html>
"""


def selenium_simple_example():
    """Selenium简单示例"""
    try:
        # 1. 配置Chrome浏览器选项
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # 无头模式
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        
        # 2. 初始化浏览器驱动
        driver = webdriver.Chrome(options=chrome_options)
        print("浏览器驱动初始化成功")
        
        # 3. 使用HTML字符串创建本地页面
        driver.get("data:text/html;charset=utf-8," + TEST_HTML)
        print("已加载测试页面")
        
        # 4. 设置隐式等待
        driver.implicitly_wait(5)
        
        # 5. 元素定位与内容提取
        # 获取页面标题
        title = driver.title
        print(f"页面标题：{title}")
        
        # 获取h1标签内容
        h1_element = driver.find_element(By.TAG_NAME, "h1")
        print(f"H1标题：{h1_element.text}")
        
        # 获取描述文本
        description = driver.find_element(By.CLASS_NAME, "description")
        print(f"描述：{description.text}")
        
        # 获取列表项
        items = driver.find_elements(By.CSS_SELECTOR, ".items li")
        print("列表项：")
        for i, item in enumerate(items, 1):
            print(f"  {i}. {item.text}")
        
        # 获取输入框的值
        input_element = driver.find_element(By.ID, "test-input")
        input_value = input_element.get_attribute("value")
        print(f"输入框初始值：{input_value}")
        
        # 6. 元素交互
        # 清空输入框并输入新值
        input_element.clear()
        input_element.send_keys("新的测试值")
        new_value = input_element.get_attribute("value")
        print(f"输入框新值：{new_value}")
        
        # 点击按钮
        button = driver.find_element(By.ID, "test-button")
        button.click()
        print("已点击测试按钮")
        
        # 验证结果
        result_div = driver.find_element(By.ID, "result")
        result_display = result_div.value_of_css_property("display")
        if result_display == "block":
            print(f"交互成功：{result_div.text}")
        else:
            print("交互失败：结果元素未显示")
        
        # 7. 截图保存
        driver.save_screenshot("selenium_simple_test.png")
        print("已保存测试页面截图")
        
        return "Selenium简单测试执行成功！"
        
    except Exception as e:
        print(f"测试过程中发生错误：{str(e)}")
        raise
    finally:
        # 8. 关闭浏览器
        try:
            driver.quit()
            print("浏览器已关闭")
        except:
            pass


if __name__ == "__main__":
    """主函数"""
    try:
        result = selenium_simple_example()
        print(f"\n{result}")
    except Exception as e:
        print(f"\n测试失败：{str(e)}")
