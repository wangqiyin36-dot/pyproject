# 驱动工具
from appium import webdriver
from .config_loader import ConfigLoader

class DriverUtils:
    """驱动工具类"""
    
    @staticmethod
    def init_driver():
        """
        初始化Appium驱动
        :return: Appium驱动实例
        """
        # 加载配置
        config = ConfigLoader.load_config()
        if not config:
            return None
        
        # 构建Desired Capabilities
        desired_caps = {
            "platformName": config["device"]["platformName"],
            "platformVersion": config["device"]["platformVersion"],
            "deviceName": config["device"]["deviceName"],
            "udid": config["device"]["udid"],
            "appPackage": config["app"]["appPackage"],
            "appActivity": config["app"]["appActivity"],
            "noReset": True,  # 不重置应用状态
            "automationName": "UiAutomator2"  # 使用UiAutomator2自动化框架
        }
        
        # 如果指定了appPath，则添加到desired_caps
        if "appPath" in config["app"] and config["app"]["appPath"]:
            desired_caps["app"] = config["app"]["appPath"]
        
        try:
            # 初始化驱动
            driver = webdriver.Remote(
                command_executor=config["appium"]["server_url"],
                desired_capabilities=desired_caps
            )
            
            # 设置隐式等待
            if "implicit_wait" in config["test"]:
                driver.implicitly_wait(config["test"]["implicit_wait"])
            
            return driver
        except Exception as e:
            print(f"初始化驱动失败: {e}")
            return None
