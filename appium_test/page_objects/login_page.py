# 登录页面类
from appium.webdriver.common.appiumby import AppiumBy
from .base_page import BasePage

class LoginPage(BasePage):
    """登录页面类"""
    
    # 元素定位器
    USERNAME_INPUT = (AppiumBy.ID, "com.example.app:id/username")
    PASSWORD_INPUT = (AppiumBy.ID, "com.example.app:id/password")
    LOGIN_BUTTON = (AppiumBy.ID, "com.example.app:id/login_button")
    ERROR_MESSAGE = (AppiumBy.ID, "com.example.app:id/error_message")
    
    def enter_username(self, username):
        """
        输入用户名
        :param username: 用户名
        """
        self.send_keys(self.USERNAME_INPUT, username)
    
    def enter_password(self, password):
        """
        输入密码
        :param password: 密码
        """
        self.send_keys(self.PASSWORD_INPUT, password)
    
    def click_login(self):
        """
        点击登录按钮
        """
        self.click(self.LOGIN_BUTTON)
    
    def get_error_message(self):
        """
        获取错误信息
        :return: 错误信息文本
        """
        return self.get_text(self.ERROR_MESSAGE)
    
    def login(self, username, password):
        """
        登录流程
        :param username: 用户名
        :param password: 密码
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
