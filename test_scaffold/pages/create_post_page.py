"""
发布帖子页面对象
"""
from helpers.base_page import BasePage
from selenium.webdriver.common.by import By


class CreatePostPage(BasePage):
    # 页面元素定位器
    LOCATOR_TITLE_INPUT = (By.XPATH, "//input[@placeholder='标题' or @placeholder='Title' or contains(@name, 'title')]")
    LOCATOR_PROMPT_INPUT = (By.XPATH, "//textarea[@placeholder='提示词' or @placeholder='Prompt' or contains(@name, 'prompt') or contains(@class, 'prompt-input')]")
    LOCATOR_FILE_UPLOAD_INPUT = (By.XPATH, "//input[@type='file' and contains(@class, 'file-upload') or contains(@name, 'file')]")
    LOCATOR_TAGS_INPUT = (By.XPATH, "//input[@placeholder='标签' or @placeholder='Tags' or contains(@name, 'tags') or contains(@class, 'tags-input')]")
    LOCATOR_CREATE_POST_BUTTON = (By.XPATH, "//button[contains(text(), '发布') or contains(text(), 'Create Post') or contains(@class, 'create-post-btn') or contains(@type, 'submit')]")
    LOCATOR_CANCEL_BUTTON = (By.XPATH, "//button[contains(text(), '取消') or contains(text(), 'Cancel') or contains(@class, 'cancel-btn')]")
    LOCATOR_ERROR_MESSAGE = (By.XPATH, "//div[contains(@class, 'error') or contains(@class, 'message') or contains(@class, 'alert')]")
    LOCATOR_SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class, 'success') or contains(@class, 'message') or contains(@class, 'alert') and not(contains(@class, 'error'))]")
    LOCATOR_PREVIEW_SECTION = (By.XPATH, "//div[contains(@class, 'preview') or contains(@class, 'post-preview')]")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.base_url = "/create-post"  # 假设创建帖子页面路径
    
    def navigate_to_create_post(self):
        """导航到创建帖子页面"""
        self.driver.get(f"{self.driver.current_url}/create-post")
    
    def enter_title(self, title):
        """输入标题"""
        self.input_text(self.LOCATOR_TITLE_INPUT, title)
    
    def enter_prompt(self, prompt):
        """输入提示词"""
        self.input_text(self.LOCATOR_PROMPT_INPUT, prompt)
    
    def upload_file(self, file_path):
        """上传文件"""
        self.input_text(self.LOCATOR_FILE_UPLOAD_INPUT, file_path)
    
    def enter_tags(self, tags):
        """输入标签（以逗号分隔）"""
        self.input_text(self.LOCATOR_TAGS_INPUT, tags)
    
    def click_create_post_button(self):
        """点击创建帖子按钮"""
        self.click_element(self.LOCATOR_CREATE_POST_BUTTON)
    
    def click_cancel_button(self):
        """点击取消按钮"""
        self.click_element(self.LOCATOR_CANCEL_BUTTON)
    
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
    
    def is_preview_visible(self):
        """检查预览区域是否可见"""
        return self.is_element_present(self.LOCATOR_PREVIEW_SECTION)
    
    def create_post(self, title, prompt, tags=None, file_path=None):
        """执行完整帖子创建流程"""
        self.enter_title(title)
        self.enter_prompt(prompt)
        
        if tags:
            self.enter_tags(tags)
        
        if file_path:
            self.upload_file(file_path)
        
        self.click_create_post_button()