"""
AI生图页面对象
"""
from helpers.base_page import BasePage
from selenium.webdriver.common.by import By


class AIGenerateImagePage(BasePage):
    # 页面元素定位器
    LOCATOR_PROMPT_INPUT = (By.XPATH, "//textarea[@placeholder='输入提示词' or @placeholder='Enter prompt' or contains(@class, 'prompt-input')]")
    LOCATOR_NEGATIVE_PROMPT_INPUT = (By.XPATH, "//textarea[@placeholder='负面提示词' or @placeholder='Negative prompt' or contains(@class, 'negative-prompt-input')]")
    LOCATOR_GENERATE_BUTTON = (By.XPATH, "//button[contains(text(), '生成') or contains(text(), 'Generate') or contains(@class, 'generate-btn')]")
    LOCATOR_STYLE_SELECT = (By.XPATH, "//select[contains(@class, 'style-select') or contains(@name, 'style')]")
    LOCATOR_SIZE_SELECT = (By.XPATH, "//select[contains(@class, 'size-select') or contains(@name, 'size')]")
    LOCATOR_QUALITY_SELECT = (By.XPATH, "//select[contains(@class, 'quality-select') or contains(@name, 'quality')]")
    LOCATOR_RESULT_IMAGE = (By.XPATH, "//img[contains(@class, 'result-image') or contains(@class, 'generated-image')]")
    LOCATOR_DOWNLOAD_BUTTON = (By.XPATH, "//button[contains(text(), '下载') or contains(text(), 'Download') or contains(@class, 'download-btn')]")
    LOCATOR_HISTORY_BUTTON = (By.XPATH, "//button[contains(text(), '历史记录') or contains(text(), 'History') or contains(@class, 'history-btn')]")
    LOCATOR_PROGRESS_BAR = (By.XPATH, "//div[contains(@class, 'progress-bar') or contains(@class, 'loading') or contains(@class, 'generating')]")
    LOCATOR_ERROR_MESSAGE = (By.XPATH, "//div[contains(@class, 'error') or contains(@class, 'message') or contains(@class, 'alert')]")
    LOCATOR_SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class, 'success') or contains(@class, 'message') or contains(@class, 'alert') and not(contains(@class, 'error'))]")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.base_url = "/ai-generate"  # 假设AI生图页面路径
    
    def navigate_to_ai_generate(self):
        """导航到AI生图页面"""
        self.driver.get(f"{self.driver.current_url}/ai-generate")
    
    def enter_prompt(self, prompt):
        """输入提示词"""
        self.input_text(self.LOCATOR_PROMPT_INPUT, prompt)
    
    def enter_negative_prompt(self, negative_prompt):
        """输入负面提示词"""
        self.input_text(self.LOCATOR_NEGATIVE_PROMPT_INPUT, negative_prompt)
    
    def click_generate_button(self):
        """点击生成按钮"""
        self.click_element(self.LOCATOR_GENERATE_BUTTON)
    
    def select_style(self, style_value):
        """选择风格"""
        self.select_dropdown_by_value(self.LOCATOR_STYLE_SELECT, style_value)
    
    def select_size(self, size_value):
        """选择尺寸"""
        self.select_dropdown_by_value(self.LOCATOR_SIZE_SELECT, size_value)
    
    def select_quality(self, quality_value):
        """选择质量"""
        self.select_dropdown_by_value(self.LOCATOR_QUALITY_SELECT, quality_value)
    
    def is_result_image_visible(self):
        """检查结果图片是否可见"""
        return self.is_element_present(self.LOCATOR_RESULT_IMAGE)
    
    def click_download_button(self):
        """点击下载按钮"""
        self.click_element(self.LOCATOR_DOWNLOAD_BUTTON)
    
    def click_history_button(self):
        """点击历史记录按钮"""
        self.click_element(self.LOCATOR_HISTORY_BUTTON)
    
    def is_progress_bar_visible(self):
        """检查进度条是否可见"""
        return self.is_element_present(self.LOCATOR_PROGRESS_BAR)
    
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
    
    def generate_image(self, prompt, negative_prompt=None, style=None, size=None, quality=None):
        """执行完整图片生成流程"""
        self.enter_prompt(prompt)
        
        if negative_prompt:
            self.enter_negative_prompt(negative_prompt)
        
        if style:
            self.select_style(style)
        
        if size:
            self.select_size(size)
        
        if quality:
            self.select_quality(quality)
        
        self.click_generate_button()