"""
注册页面对象
"""
from helpers.base_page import BasePage
from selenium.webdriver.common.by import By


class RegisterPage(BasePage):
    # 页面元素定位器
    LOCATOR_USERNAME_INPUT = (By.XPATH, "//input[@placeholder='用户名' or @placeholder='Username' or contains(@name, 'username')]")
    LOCATOR_EMAIL_INPUT = (By.XPATH, "//input[@placeholder='邮箱' or @placeholder='Email' or contains(@name, 'email')]")
    LOCATOR_PASSWORD_INPUT = (By.XPATH, "//input[@type='password' and (contains(@placeholder, '密码') or contains(@placeholder, 'Password'))]")
    LOCATOR_CONFIRM_PASSWORD_INPUT = (By.XPATH, "//input[@type='password' and (contains(@placeholder, '确认密码') or contains(@placeholder, 'Confirm Password'))]")
    LOCATOR_VERIFICATION_CODE_INPUT = (By.XPATH, "//input[@placeholder='验证码' or @placeholder='Verification Code' or contains(@name, 'code')]")
    LOCATOR_SEND_CODE_BUTTON = (By.XPATH, "//button[contains(text(), '发送验证码') or contains(text(), 'Send Code') or contains(@class, 'send-code')]")
    LOCATOR_REGISTER_BUTTON = (By.XPATH, "//button[contains(text(), '注册') or contains(text(), 'Register') or contains(@class, 'register-btn') or contains(@type, 'submit')]")
    LOCATOR_LOGIN_LINK = (By.XPATH, "//a[contains(text(), '已有账号') or contains(text(), '登录') or contains(text(), 'Login') or contains(@href, 'login')]")
    LOCATOR_ERROR_MESSAGE = (By.XPATH, "//div[contains(@class, 'error') or contains(@class, 'message') or contains(@class, 'alert')]")
    LOCATOR_SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class, 'success') or contains(@class, 'message') or contains(@class, 'alert') and not(contains(@class, 'error'))]")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.base_url = "/register"  # 假设注册页面路径
    
    def navigate_to_register(self):
        """导航到注册页面"""
        self.driver.get(f"{self.driver.current_url}/register")
    
    def enter_username(self, username):
        """输入用户名"""
        self.input_text(self.LOCATOR_USERNAME_INPUT, username)
    
    def enter_email(self, email):
        """输入邮箱"""
        self.input_text(self.LOCATOR_EMAIL_INPUT, email)
    
    def enter_password(self, password):
        """输入密码"""
        self.input_text(self.LOCATOR_PASSWORD_INPUT, password)
    
    def enter_confirm_password(self, confirm_password):
        """输入确认密码"""
        self.input_text(self.LOCATOR_CONFIRM_PASSWORD_INPUT, confirm_password)
    
    def enter_verification_code(self, code):
        """输入验证码"""
        self.input_text(self.LOCATOR_VERIFICATION_CODE_INPUT, code)
    
    def click_send_code_button(self):
        """点击发送验证码按钮"""
        self.click_element(self.LOCATOR_SEND_CODE_BUTTON)
    
    def click_register_button(self):
        """点击注册按钮"""
        self.click_element(self.LOCATOR_REGISTER_BUTTON)
    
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
    
    def register(self, username, email, password, confirm_password=None, verification_code=None):
        """执行完整注册流程"""
        self.enter_username(username)
        self.enter_email(email)
        self.enter_password(password)
        if confirm_password:
            self.enter_confirm_password(confirm_password)
        else:
            self.enter_confirm_password(password)  # 使用相同的密码作为确认
        
        if verification_code:
            self.enter_verification_code(verification_code)
        
        self.click_register_button()