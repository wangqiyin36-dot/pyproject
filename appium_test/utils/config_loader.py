# 配置加载工具
import yaml
import os

class ConfigLoader:
    """配置加载类"""
    
    @staticmethod
    def load_config(config_path=None):
        """
        加载配置文件
        :param config_path: 配置文件路径，如果为None则使用默认路径
        :return: 配置字典
        """
        if config_path is None:
            # 默认配置文件路径
            config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config", "config.yaml")
        
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                config = yaml.safe_load(f)
            return config
        except Exception as e:
            print(f"加载配置文件失败: {e}")
            return None
