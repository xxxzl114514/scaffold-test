"""
个人资料页面对象
"""
from helpers.base_page import BasePage
from selenium.webdriver.common.by import By


class ProfilePage(BasePage):
    # 页面元素定位器
    LOCATOR_PROFILE_SECTION = (By.XPATH, "//div[contains(@class, 'profile-section') or contains(@class, 'user-profile')]")
    LOCATOR_USERNAME_DISPLAY = (By.XPATH, "//span[contains(@class, 'username') or contains(@class, 'display-name')]")
    LOCATOR_EMAIL_DISPLAY = (By.XPATH, "//span[contains(@class, 'email') or contains(@class, 'user-email')]")
    LOCATOR_EDIT_PROFILE_BUTTON = (By.XPATH, "//button[contains(text(), '编辑资料') or contains(text(), 'Edit Profile') or contains(@class, 'edit-profile-btn')]")
    LOCATOR_SAVE_CHANGES_BUTTON = (By.XPATH, "//button[contains(text(), '保存') or contains(text(), 'Save') or contains(@class, 'save-btn')]")
    LOCATOR_CANCEL_BUTTON = (By.XPATH, "//button[contains(text(), '取消') or contains(text(), 'Cancel') or contains(@class, 'cancel-btn')]")
    LOCATOR_USERNAME_INPUT = (By.XPATH, "//input[@placeholder='用户名' or @placeholder='Username' or contains(@name, 'username')]")
    LOCATOR_EMAIL_INPUT = (By.XPATH, "//input[@placeholder='邮箱' or @placeholder='Email' or contains(@name, 'email')]")
    LOCATOR_AVATAR_INPUT = (By.XPATH, "//input[@type='file' and contains(@class, 'avatar-upload')]")
    LOCATOR_BROWSE_HISTORY_LINK = (By.XPATH, "//a[contains(text(), '浏览记录') or contains(text(), 'Browse History') or contains(@href, 'history')]")
    LOCATOR_MY_POSTS_LINK = (By.XPATH, "//a[contains(text(), '我的帖子') or contains(text(), 'My Posts') or contains(@href, 'posts')]")
    LOCATOR_FAVORITE_POSTS_LINK = (By.XPATH, "//a[contains(text(), '收藏') or contains(text(), 'Favorites') or contains(@href, 'favorites')]")
    LOCATOR_ERROR_MESSAGE = (By.XPATH, "//div[contains(@class, 'error') or contains(@class, 'message') or contains(@class, 'alert')]")
    LOCATOR_SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class, 'success') or contains(@class, 'message') or contains(@class, 'alert') and not(contains(@class, 'error'))]")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def is_profile_section_visible(self):
        """检查个人资料区域是否可见"""
        return self.is_element_present(self.LOCATOR_PROFILE_SECTION)
    
    def get_displayed_username(self):
        """获取显示的用户名"""
        if self.is_element_present(self.LOCATOR_USERNAME_DISPLAY):
            return self.get_text(self.LOCATOR_USERNAME_DISPLAY)
        return None
    
    def get_displayed_email(self):
        """获取显示的邮箱"""
        if self.is_element_present(self.LOCATOR_EMAIL_DISPLAY):
            return self.get_text(self.LOCATOR_EMAIL_DISPLAY)
        return None
    
    def click_edit_profile_button(self):
        """点击编辑资料按钮"""
        self.click_element(self.LOCATOR_EDIT_PROFILE_BUTTON)
    
    def click_save_changes_button(self):
        """点击保存更改按钮"""
        self.click_element(self.LOCATOR_SAVE_CHANGES_BUTTON)
    
    def click_cancel_button(self):
        """点击取消按钮"""
        self.click_element(self.LOCATOR_CANCEL_BUTTON)
    
    def enter_new_username(self, username):
        """输入新用户名"""
        self.input_text(self.LOCATOR_USERNAME_INPUT, username)
    
    def enter_new_email(self, email):
        """输入新邮箱"""
        self.input_text(self.LOCATOR_EMAIL_INPUT, email)
    
    def upload_avatar(self, file_path):
        """上传头像"""
        self.input_text(self.LOCATOR_AVATAR_INPUT, file_path)
    
    def click_browse_history_link(self):
        """点击浏览记录链接"""
        self.click_element(self.LOCATOR_BROWSE_HISTORY_LINK)
    
    def click_my_posts_link(self):
        """点击我的帖子链接"""
        self.click_element(self.LOCATOR_MY_POSTS_LINK)
    
    def click_favorite_posts_link(self):
        """点击收藏帖子链接"""
        self.click_element(self.LOCATOR_FAVORITE_POSTS_LINK)
    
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
    
    def update_profile(self, new_username=None, new_email=None):
        """更新个人资料"""
        self.click_edit_profile_button()
        
        if new_username:
            self.enter_new_username(new_username)
        
        if new_email:
            self.enter_new_email(new_email)
        
        self.click_save_changes_button()