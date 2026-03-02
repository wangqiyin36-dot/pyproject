# 登录测试
import pytest
from utils.driver_utils import DriverUtils
from page_objects.login_page import LoginPage

class TestLogin:
    """登录测试类"""
    
    @pytest.fixture(scope="class", autouse=True)
    def setup(self):
        """
        测试前置条件
        """
        # 初始化驱动
        self.driver = DriverUtils.init_driver()
        if not self.driver:
            pytest.skip("无法初始化驱动，跳过测试")
        yield
        # 测试后置条件
        if self.driver:
            self.driver.quit()
    
    def test_successful_login(self):
        """
        测试成功登录
        """
        # 初始化登录页面
        login_page = LoginPage(self.driver)
        
        # 执行登录操作
        login_page.login("testuser", "testpassword")
        
        # 这里可以添加断言，验证登录是否成功
        # 例如：验证是否跳转到主页
        # assert "主页" in self.driver.page_source
    
    def test_invalid_credentials(self):
        """
        测试无效凭证登录
        """
        # 初始化登录页面
        login_page = LoginPage(self.driver)
        
        # 执行登录操作，使用无效凭证
        login_page.login("invaliduser", "invalidpassword")
        
        # 获取错误信息
        error_message = login_page.get_error_message()
        
        # 断言错误信息是否正确
        assert error_message is not None
        # assert "用户名或密码错误" in error_message
