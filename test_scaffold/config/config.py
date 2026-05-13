"""
Scaffold测试配置文件
"""
import os
import configparser


def get_config_value(section, key, fallback_env, fallback_default):
    """获取配置值，优先级：环境变量 > 配置文件 > 默认值"""
    # 首先检查环境变量
    env_value = os.getenv(fallback_env)
    if env_value is not None:
        return env_value
    
    # 然后检查配置文件
    config_file = os.path.join(os.path.dirname(__file__), 'test_config.ini')
    if os.path.exists(config_file):
        config_parser = configparser.ConfigParser()
        config_parser.read(config_file)
        try:
            return config_parser.get(section, key)
        except (configparser.NoSectionError, configparser.NoOptionError):
            pass
    
    # 最后使用默认值
    return fallback_default


class Config:
    # 基础URL配置
    BASE_URL = get_config_value('DEFAULT', 'BASE_URL', 'BASE_URL', 'http://ccb.aoinatsu.com')
    
    # 浏览器配置
    BROWSER_NAME = get_config_value('DEFAULT', 'BROWSER_NAME', 'BROWSER_NAME', 'chrome')
    HEADLESS = get_config_value('DEFAULT', 'HEADLESS', 'HEADLESS', 'true').lower() == 'true'
    
    # 显式等待时间配置
    DEFAULT_TIMEOUT = int(get_config_value('DEFAULT', 'DEFAULT_TIMEOUT', 'DEFAULT_TIMEOUT', '10'))
    
    # 用户凭证 (临时配置，实际使用中应更加安全地管理)
    TEST_USER_CREDENTIALS = {
        'valid_email': get_config_value('TEST_DATA', 'TEST_EMAIL', 'TEST_EMAIL', 'test@example.com'),
        'valid_username': get_config_value('TEST_DATA', 'TEST_USERNAME', 'TEST_USERNAME', 'testuser'),
        'valid_password': get_config_value('TEST_DATA', 'TEST_PASSWORD', 'TEST_PASSWORD', 'TestPassword123!')
    }
    
    # 应用相关配置
    API_BASE_URL = os.getenv('API_BASE_URL', 'http://ccb.aoinatsu.com/api')
    
    # 文件上传相关配置
    UPLOAD_FILE_PATH = os.path.join(os.path.dirname(__file__), '../uploads')
    MAX_UPLOAD_SIZE = 10 * 1024 * 1024  # 10MB