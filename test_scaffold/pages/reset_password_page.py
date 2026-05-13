"""
密码重置页面对象
"""
from helpers.base_page import BasePage
from selenium.webdriver.common.by import By


class ResetPasswordPage(BasePage):
    # 页面元素定位器
    LOCATOR_EMAIL_INPUT = (By.XPATH, "//input[@placeholder='邮箱' or @placeholder='Email' or contains(@name, 'email')]")
    LOCATOR_PASSWORD_INPUT = (By.XPATH, "//input[@type='password' and (contains(@placeholder, '新密码') or contains(@placeholder, 'New Password'))]")
    LOCATOR_CONFIRM_PASSWORD_INPUT = (By.XPATH, "//input[@type='password' and (contains(@placeholder, '确认新密码') or contains(@placeholder, 'Confirm New Password'))]")
    LOCATOR_VERIFICATION_CODE_INPUT = (By.XPATH, "//input[@placeholder='验证码' or @placeholder='Verification Code' or contains(@name, 'code')]")
    LOCATOR_SEND_CODE_BUTTON = (By.XPATH, "//button[contains(text(), '发送验证码') or contains(text(), 'Send Code') or contains(@class, 'send-code')]")
    LOCATOR_RESET_BUTTON = (By.XPATH, "//button[contains(text(), '重置密码') or contains(text(), 'Reset Password') or contains(@class, 'reset-btn') or contains(@type, 'submit')]")
    LOCATOR_LOGIN_LINK = (By.XPATH, "//a[contains(text(), '返回登录') or contains(text(), 'Back to Login') or contains(@href, 'login')]")
    LOCATOR_ERROR_MESSAGE = (By.XPATH, "//div[contains(@class, 'error') or contains(@class, 'message') or contains(@class, 'alert')]")
    LOCATOR_SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class, 'success') or contains(@class, 'message') or contains(@class, 'alert') and not(contains(@class, 'error'))]")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.base_url = "/reset-password"  # 假设密码重置页面路径
    
    def navigate_to_reset_password(self):
        """导航到密码重置页面"""
        self.driver.get(f"{self.driver.current_url}/reset-password")
    
    def enter_email(self, email):
        """输入邮箱"""
        self.input_text(self.LOCATOR_EMAIL_INPUT, email)
    
    def enter_new_password(self, password):
        """输入新密码"""
        self.input_text(self.LOCATOR_PASSWORD_INPUT, password)
    
    def enter_confirm_new_password(self, confirm_password):
        """输入确认新密码"""
        self.input_text(self.LOCATOR_CONFIRM_PASSWORD_INPUT, confirm_password)
    
    def enter_verification_code(self, code):
        """输入验证码"""
        self.input_text(self.LOCATOR_VERIFICATION_CODE_INPUT, code)
    
    def click_send_code_button(self):
        """点击发送验证码按钮"""
        self.click_element(self.LOCATOR_SEND_CODE_BUTTON)
    
    def click_reset_button(self):
        """点击重置按钮"""
        self.click_element(self.LOCATOR_RESET_BUTTON)
    
    def click_login_link(self):
        """点击登录链接"""
        self.click_element(self.LOCATOR_LOGIN_LINK)
    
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
    
    def reset_password(self, email, new_password, confirm_password=None, verification_code=None):
        """执行完整密码重置流程"""
        self.enter_email(email)
        self.enter_new_password(new_password)
        if confirm_password:
            self.enter_confirm_new_password(confirm_password)
        else:
            self.enter_confirm_new_password(new_password)  # 使用相同的密码作为确认
        
        if verification_code:
            self.enter_verification_code(verification_code)
        
        self.click_reset_button()