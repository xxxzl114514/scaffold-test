"""
登录页面对象
"""
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from helpers.base_page import BasePage
from selenium.webdriver.common.by import By


class LoginPage(BasePage):
    # 页面元素定位器
    LOCATOR_USERNAME_INPUT = (By.XPATH, "//input[@placeholder='用户名' or @placeholder='邮箱' or @placeholder='Username' or @placeholder='Email' or contains(@name, 'username') or contains(@name, 'email')]")
    LOCATOR_PASSWORD_INPUT = (By.XPATH, "//input[@type='password' and (contains(@placeholder, '密码') or contains(@placeholder, 'Password'))]")
    LOCATOR_LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), '登录') or contains(text(), 'Login') or contains(@class, 'login-btn') or contains(@type, 'submit')]")
    LOCATOR_REGISTER_LINK = (By.XPATH, "//a[contains(text(), '注册') or contains(text(), 'Register') or contains(@href, 'register')]")
    LOCATOR_RESET_PASSWORD_LINK = (By.XPATH, "//a[contains(text(), '忘记密码') or contains(text(), 'Reset Password') or contains(@href, 'reset')]")
    LOCATOR_ERROR_MESSAGE = (By.XPATH, "//div[contains(@class, 'error') or contains(@class, 'message') or contains(@class, 'alert')]")
    LOCATOR_SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class, 'success') or contains(@class, 'message') or contains(@class, 'alert') and not(contains(@class, 'error'))]")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.base_url = "/login"  # 假设登录页面路径
    
    def navigate_to_login(self):
        """导航到登录页面"""
        self.driver.get(f"{self.driver.current_url}/login")
    
    def enter_username(self, username):
        """输入用户名"""
        self.input_text(self.LOCATOR_USERNAME_INPUT, username)
    
    def enter_password(self, password):
        """输入密码"""
        self.input_text(self.LOCATOR_PASSWORD_INPUT, password)
    
    def click_login_button(self):
        """点击登录按钮"""
        self.click_element(self.LOCATOR_LOGIN_BUTTON)
    
    def click_register_link(self):
        """点击注册链接"""
        self.click_element(self.LOCATOR_REGISTER_LINK)
    
    def click_reset_password_link(self):
        """点击重置密码链接"""
        self.click_element(self.LOCATOR_RESET_PASSWORD_LINK)
    
    def get_error_message(self):
        """获取错误消息"""
        if self.is_element_present(self.LOCATOR_ERROR_MESSAGE):
            return self.get_text(self.LOCATOR_ERROR_MESSAGE)
        return None
    
    def get_success_message(self):
        """获取成功消息"""
        if self.is_element_present(self.LOCATOR_SUCCESS_MESSAGE):
            return self.get_text(self.LOCATOR_SUCCESS_MESSAGE)
        return None
    
    def login(self, username, password):
        """执行完整登录流程"""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()