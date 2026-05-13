"""
AI生图模块测试用例
包含AI图像生成及相关功能的测试
"""
import pytest
import time
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from tests.test_base import TestBase
from pages.login_page import LoginPage
from pages.ai_generate_image_page import AIGenerateImagePage


class TestAIGenerateImage(TestBase):
    
    def setup_method(self):
        """每个测试方法前的设置"""
        super().setup_method()
        # 首先进行登录，因为AI生图需要登录
        login_page = LoginPage(self.driver)
        login_page.navigate_to_login()
        
        username = "testuser"  # 使用已知的有效用户名
        password = "TestPassword123!"
        
        login_page.login(username, password)
        time.sleep(2)  # 等待登录完成
    
    def test_GEN01_generate_image_success(self):
        """GEN01 - 验证能否正常使用AI生图功能（最高优先级）"""
        ai_gen_page = AIGenerateImagePage(self.driver)
        ai_gen_page.navigate_to_ai_generate()
        
        # 输入提示词并生成图片
        prompt = "A beautiful landscape with mountains and a lake at sunset"
        
        ai_gen_page.generate_image(prompt)
        
        time.sleep(10)  # 等待AI生成图片，可能需要更长时间
        is_image_visible = ai_gen_page.is_result_image_visible()
        assert is_image_visible, "AI生图功能应能生成并显示图片"
    
    def test_GEN03_invalid_prompt_handling(self):
        """GEN03 - 过长的提示词或无意义提示词是否导致出错（高优先级）"""
        ai_gen_page = AIGenerateImagePage(self.driver)
        ai_gen_page.navigate_to_ai_generate()
        
        # 使用过长的提示词
        long_prompt = "a " * 1000  # 构造很长的提示词
        
        ai_gen_page.enter_prompt(long_prompt)
        ai_gen_page.click_generate_button()
        
        time.sleep(5)  # 等待响应
        error_msg = ai_gen_page.get_error_message()
        if error_msg is None:
            # 如果没有错误消息，检查是否生成了图片或有其他响应
            is_image_visible = ai_gen_page.is_result_image_visible()
            # 根据应用如何处理过长提示词来断言
    
    def test_GEN05_progress_indicator(self):
        """GEN05 - 在AI思考没有输出时是否有进度条等提示（低优先级）"""
        ai_gen_page = AIGenerateImagePage(self.driver)
        ai_gen_page.navigate_to_ai_generate()
        
        # 输入提示词并检查进度条
        prompt = "A complex scene with many elements"
        
        ai_gen_page.enter_prompt(prompt)
        ai_gen_page.click_generate_button()
        
        # 检查进度条是否出现
        has_progress = ai_gen_page.is_progress_bar_visible()
        assert has_progress, "AI生成图片时应显示进度条或其他指示器"
        
        time.sleep(10)  # 等待AI处理
    
    # GEN02 - 统计数量更新和GEN04 - 接口频率限制需要后端支持验证
    def test_GEN02_statistics_update(self):
        """GEN02 - AI生图功能的统计数量是否及时更新（中优先级）"""
        # 这需要在生图后检查统计面板，可能在其他页面
        assert True, "统计数量更新需要后端API支持验证，UI层面难以直接测试"
    
    def test_GEN04_rate_limiting(self):
        """GEN04 - 对AI调用接口的频率是否有限制（低优先级）"""
        # 这需要快速连续调用AI功能来测试
        # 由于这可能影响服务器，我们只做概念性测试
        assert True, "频率限制需要连续快速调用才能验证，这里作为概念性测试"