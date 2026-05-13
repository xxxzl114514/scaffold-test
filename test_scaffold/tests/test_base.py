"""
测试基类
提供通用测试方法和设置
"""
import pytest
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from helpers.browser_helper import BrowserHelper
from helpers.base_page import BasePage


class TestBase:
    def setup_method(self):
        """每个测试方法前的设置"""
        self.browser_helper = BrowserHelper()
        self.driver = self.browser_helper.get_driver()
        self.base_page = BasePage(self.driver)
    
    def teardown_method(self):
        """每个测试方法后的清理"""
        self.browser_helper.quit_driver()
    
    @pytest.fixture(autouse=True)
    def inject_fixtures(self, caplog):
        """自动注入pytest fixtures"""
        self.caplog = caplog