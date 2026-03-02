# 页面对象基础类
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.config_loader import ConfigLoader

class BasePage:
    """页面对象基础类"""
    
    def __init__(self, driver):
        """
        初始化页面
        :param driver: Appium驱动实例
        """
        self.driver = driver
        self.config = ConfigLoader.load_config()
        self.explicit_wait = self.config["test"]["explicit_wait"] if "explicit_wait" in self.config["test"] else 20
    
    def find_element(self, locator):
        """
        查找元素
        :param locator: 元素定位器，格式为 (by, value)
        :return: 元素对象
        """
        try:
            element = WebDriverWait(self.driver, self.explicit_wait).until(
                EC.presence_of_element_located(locator)
            )
            return element
        except Exception as e:
            print(f"查找元素失败: {e}")
            return None
    
    def click(self, locator):
        """
        点击元素
        :param locator: 元素定位器
        """
        element = self.find_element(locator)
        if element:
            element.click()
    
    def send_keys(self, locator, text):
        """
        输入文本
        :param locator: 元素定位器
        :param text: 输入的文本
        """
        element = self.find_element(locator)
        if element:
            element.clear()
            element.send_keys(text)
    
    def get_text(self, locator):
        """
        获取元素文本
        :param locator: 元素定位器
        :return: 元素文本
        """
        element = self.find_element(locator)
        if element:
            return element.text
        return None
