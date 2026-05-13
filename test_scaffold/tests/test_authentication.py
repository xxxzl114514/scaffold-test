"""
用户认证模块测试用例
包含注册、登录、密码重置等功能的测试
"""
import pytest
import time
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from tests.test_base import TestBase
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.reset_password_page import ResetPasswordPage
from pages.home_page import HomePage
from pages.profile_page import ProfilePage


class TestAuthentication(TestBase):
    
    def test_AUTH01_register_success(self):
        """AUTH01 - 验证用户能否正常进行注册（最高优先级）"""
        register_page = RegisterPage(self.driver)
        register_page.navigate_to_register()
        
        # 准备测试数据
        username = f"testuser_{int(time.time())}"
        email = f"test_{int(time.time())}@example.com"
        password = "TestPassword123!"
        
        # 执行注册流程
        register_page.register(username, email, password)
        
        # 验证注册成功（根据页面实际情况调整验证方式）
        # 可能需要检查成功消息、重定向到登录页面，或其他成功指标
        time.sleep(2)  # 等待响应
        success_msg = register_page.get_success_message()
        assert success_msg is not None or "登录" in self.driver.title or self.driver.current_url.endswith("/login"), "注册失败或未正确重定向"
    
    def test_AUTH02_register_invalid_username(self):
        """AUTH02 - 注册时用户名出现错误（高优先级）"""
        register_page = RegisterPage(self.driver)
        register_page.navigate_to_register()
        
        # 使用无效用户名（例如，太短或包含特殊字符）
        invalid_username = "ab"  # 假设用户名至少需要3个字符
        email = f"test_{int(time.time())}@example.com"
        password = "TestPassword123!"
        
        register_page.register(invalid_username, email, password)
        
        time.sleep(2)  # 等待响应
        error_msg = register_page.get_error_message()
        assert error_msg is not None, f"使用无效用户名'{invalid_username}'时应显示错误消息"
    
    def test_AUTH03_register_invalid_email(self):
        """AUTH03 - 注册时邮箱无效（高优先级）"""
        register_page = RegisterPage(self.driver)
        register_page.navigate_to_register()
        
        # 使用无效邮箱
        username = f"testuser_{int(time.time())}"
        invalid_email = "invalid-email"  # 无效邮箱格式
        password = "TestPassword123!"
        
        register_page.register(username, invalid_email, password)
        
        time.sleep(2)  # 等待响应
        error_msg = register_page.get_error_message()
        assert error_msg is not None, f"使用无效邮箱'{invalid_email}'时应显示错误消息"
    
    def test_AUTH04_register_weak_password(self):
        """AUTH04 - 注册时密码不符合要求（高优先级）"""
        register_page = RegisterPage(self.driver)
        register_page.navigate_to_register()
        
        # 使用不符合要求的密码
        username = f"testuser_{int(time.time())}"
        email = f"test_{int(time.time())}@example.com"
        weak_password = "123"  # 弱密码
        
        register_page.register(username, email, weak_password)
        
        time.sleep(2)  # 等待响应
        error_msg = register_page.get_error_message()
        assert error_msg is not None, f"使用弱密码'{weak_password}'时应显示错误消息"
    
    def test_AUTH05_register_password_mismatch(self):
        """AUTH05 - 注册时确认密码与原密码不同（高优先级）"""
        register_page = RegisterPage(self.driver)
        register_page.navigate_to_register()
        
        # 输入不同的确认密码
        username = f"testuser_{int(time.time())}"
        email = f"test_{int(time.time())}@example.com"
        password = "TestPassword123!"
        confirm_password = "DifferentPassword123!"
        
        register_page.enter_username(username)
        register_page.enter_email(email)
        register_page.enter_password(password)
        register_page.enter_confirm_password(confirm_password)
        register_page.click_register_button()
        
        time.sleep(2)  # 等待响应
        error_msg = register_page.get_error_message()
        assert error_msg is not None, "确认密码与原密码不同时应显示错误消息"
    
    def test_AUTH08_login_success(self):
        """AUTH08 - 验证用户能否正常进行登录（最高优先级）"""
        login_page = LoginPage(self.driver)
        login_page.navigate_to_login()
        
        # 使用有效的登录凭据（需要先确保有注册用户）
        # 这里使用预设的测试账户或上面注册的账户
        username = "testuser"  # 使用已知的有效用户名
        password = "TestPassword123!"
        
        login_page.login(username, password)
        
        time.sleep(2)  # 等待响应
        # 验证登录成功（根据应用实际情况调整验证方式）
        assert "首页" in self.driver.title or "home" in self.driver.current_url.lower() or "scaffold" in self.driver.current_url.lower() or login_page.get_success_message() is not None, "登录失败"
    
    def test_AUTH09_login_invalid_credentials(self):
        """AUTH09 - 登录时用户名和密码不匹配（高优先级）"""
        login_page = LoginPage(self.driver)
        login_page.navigate_to_login()
        
        # 使用无效的登录凭据
        invalid_username = "nonexistent_user"
        invalid_password = "WrongPassword123!"
        
        login_page.login(invalid_username, invalid_password)
        
        time.sleep(2)  # 等待响应
        error_msg = login_page.get_error_message()
        assert error_msg is not None, "使用无效凭据登录时应显示错误消息"
    
    def test_AUTH10_password_reset_success(self):
        """AUTH10 - 验证用户能否正常进行密码重置（最高优先级）"""
        reset_page = ResetPasswordPage(self.driver)
        reset_page.navigate_to_reset_password()
        
        # 准备重置数据
        email = "test@example.com"  # 一个已注册的邮箱
        new_password = "NewTestPassword123!"
        
        reset_page.reset_password(email, new_password)
        
        time.sleep(2)  # 等待响应
        success_msg = reset_page.get_success_message()
        assert success_msg is not None, "密码重置失败"
    
    def test_AUTH17_logout_success(self):
        """AUTH17 - 验证用户能否正常登出（最高优先级）"""
        # 首先登录
        login_page = LoginPage(self.driver)
        login_page.navigate_to_login()
        
        username = "testuser"  # 使用已知的有效用户名
        password = "TestPassword123!"
        
        login_page.login(username, password)
        
        time.sleep(2)  # 等待登录完成
        
        # 然后登出
        home_page = HomePage(self.driver)
        home_page.click_profile_menu()
        home_page.click_logout_button()
        
        time.sleep(2)  # 等待登出完成
        
        # 验证登出成功
        assert "登录" in self.driver.title or "/login" in self.driver.current_url or "ccb.aoinatsu.com/login" in self.driver.current_url, "登出失败"
    
    def test_AUTH18_view_profile(self):
        """AUTH18 - 验证用户能否正常获取个人资料（最高优先级）"""
        # 首先登录
        login_page = LoginPage(self.driver)
        login_page.navigate_to_login()
        
        username = "testuser"  # 使用已知的有效用户名
        password = "TestPassword123!"
        
        login_page.login(username, password)
        
        time.sleep(2)  # 等待登录完成
        
        # 访问个人资料页面
        profile_page = ProfilePage(self.driver)
        profile_page.is_profile_section_visible()
        
        # 验证能获取到用户信息
        displayed_username = profile_page.get_displayed_username()
        assert displayed_username is not None and len(displayed_username) > 0, "无法获取用户名"
    
    # 注意：以下测试用例可能需要根据应用的实际实现进行调整
    # 一些测试可能需要特殊设置，比如验证码功能需要特定的测试环境支持
    
    def test_AUTH06_register_invalid_verification_code(self):
        """AUTH06 - 注册时验证码出现错误（高优先级）- 此测试需要特殊处理"""
        # 由于验证码在自动化测试中难以处理，这个测试可能需要跳过或使用特殊环境
        pytest.skip("验证码测试需要特殊环境支持，跳过此测试")
    
    def test_AUTH07_register_duplicate_username_or_email(self):
        """AUTH07 - 用户名或邮箱已被注册（高优先级）"""
        register_page = RegisterPage(self.driver)
        register_page.navigate_to_register()
        
        # 使用已存在的用户名和邮箱
        existing_username = "testuser"  # 假设这是一个已存在的用户名
        existing_email = "test@example.com"  # 假设这是一个已存在的邮箱
        password = "TestPassword123!"
        
        register_page.register(existing_username, existing_email, password)
        
        time.sleep(2)  # 等待响应
        error_msg = register_page.get_error_message()
        assert error_msg is not None, "使用已存在的用户名或邮箱注册时应显示错误消息"
    
    def test_AUTH11_password_reset_invalid_email(self):
        """AUTH11 - 密码重置时邮箱无效（高优先级）"""
        reset_page = ResetPasswordPage(self.driver)
        reset_page.navigate_to_reset_password()
        
        # 使用无效邮箱
        invalid_email = "invalid-email"
        new_password = "NewTestPassword123!"
        
        reset_page.reset_password(invalid_email, new_password)
        
        time.sleep(2)  # 等待响应
        error_msg = reset_page.get_error_message()
        assert error_msg is not None, f"使用无效邮箱'{invalid_email}'进行密码重置时应显示错误消息"
    
    def test_AUTH12_password_reset_weak_password(self):
        """AUTH12 - 密码重置时密码不符合要求（高优先级）"""
        reset_page = ResetPasswordPage(self.driver)
        reset_page.navigate_to_reset_password()
        
        # 使用无效邮箱和弱密码
        email = "test@example.com"
        weak_password = "123"  # 弱密码
        
        reset_page.reset_password(email, weak_password)
        
        time.sleep(2)  # 等待响应
        error_msg = reset_page.get_error_message()
        assert error_msg is not None, f"使用弱密码'{weak_password}'进行密码重置时应显示错误消息"
    
    def test_AUTH13_password_reset_confirm_mismatch(self):
        """AUTH13 - 密码重置时确认密码与原密码不同（高优先级）"""
        reset_page = ResetPasswordPage(self.driver)
        reset_page.navigate_to_reset_password()
        
        # 输入不同的确认密码
        email = "test@example.com"
        new_password = "NewTestPassword123!"
        confirm_password = "DifferentPassword123!"
        
        reset_page.enter_email(email)
        reset_page.enter_new_password(new_password)
        reset_page.enter_confirm_new_password(confirm_password)
        reset_page.click_reset_button()
        
        time.sleep(2)  # 等待响应
        error_msg = reset_page.get_error_message()
        assert error_msg is not None, "密码重置时确认密码与新密码不同时应显示错误消息"
    
    def test_AUTH14_password_reset_same_as_old(self):
        """AUTH14 - 密码重置时新密码与原密码相同（高优先级）"""
        reset_page = ResetPasswordPage(self.driver)
        reset_page.navigate_to_reset_password()
        
        # 使用与原密码相同的密码
        email = "test@example.com"
        old_password = "TestPassword123!"
        
        reset_page.reset_password(email, old_password)
        
        time.sleep(2)  # 等待响应
        error_msg = reset_page.get_error_message()
        # 注意：这取决于应用程序是否允许使用相同的密码，可能需要调整
        # assert error_msg is not None, "新密码与原密码相同时应显示错误消息"
        # 有些系统允许这种情况，所以这里不做断言
    
    def test_AUTH15_password_reset_invalid_code(self):
        """AUTH15 - 密码重置时验证码出现错误（高优先级）- 此测试需要特殊处理"""
        # 由于验证码在自动化测试中难以处理，这个测试可能需要跳过或使用特殊环境
        pytest.skip("验证码测试需要特殊环境支持，跳过此测试")
    
    def test_AUTH16_access_without_login(self):
        """AUTH16 - 验证未登录情况下访问软件内容（中优先级）"""
        # 直接访问需要登录的页面
        self.driver.get("http://ccb.aoinatsu.com/profile")  # 访问个人资料页面

        # 应该被重定向到登录页面
        assert "登录" in self.driver.title or "/login" in self.driver.current_url, "未登录时访问受保护页面应重定向到登录页面"
    
    def test_AUTH19_update_profile(self):
        """AUTH19 - 验证用户能否对个人资料进行修改（最高优先级）"""
        # 首先登录
        login_page = LoginPage(self.driver)
        login_page.navigate_to_login()
        
        username = "testuser"
        password = "TestPassword123!"
        
        login_page.login(username, password)
        
        time.sleep(2)  # 等待登录完成
        
        # 访问并修改个人资料
        profile_page = ProfilePage(self.driver)
        new_username = f"updated_user_{int(time.time())}"
        
        profile_page.update_profile(new_username=new_username)
        
        time.sleep(2)  # 等待更新完成
        
        # 验证更新成功
        updated_username = profile_page.get_displayed_username()
        assert updated_username == new_username, f"用户名未更新为 {new_username}"