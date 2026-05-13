"""
提示词工作台页面对象
"""
from helpers.base_page import BasePage
from selenium.webdriver.common.by import By


class PromptWorkbenchPage(BasePage):
    # 页面元素定位器
    LOCATOR_PROMPT_INPUT = (By.XPATH, "//textarea[@placeholder='输入提示词' or @placeholder='Enter prompt' or contains(@class, 'prompt-input')]")
    LOCATOR_OPTIMIZE_BUTTON = (By.XPATH, "//button[contains(text(), '优化') or contains(text(), 'Optimize') or contains(@class, 'optimize-btn')]")
    LOCATOR_GENERATE_BUTTON = (By.XPATH, "//button[contains(text(), '生成') or contains(text(), 'Generate') or contains(@class, 'generate-btn')]")
    LOCATOR_RESULT_OUTPUT = (By.XPATH, "//div[contains(@class, 'result-output') or contains(@class, 'optimized-prompt') or contains(@class, 'output')]")
    LOCATOR_HISTORY_BUTTON = (By.XPATH, "//button[contains(text(), '历史记录') or contains(text(), 'History') or contains(@class, 'history-btn')]")
    LOCATOR_IMPORT_BUTTON = (By.XPATH, "//button[contains(text(), '导入') or contains(text(), 'Import') or contains(@class, 'import-btn')]")
    LOCATOR_FILE_UPLOAD_INPUT = (By.XPATH, "//input[@type='file' and contains(@class, 'file-upload') or contains(@name, 'file')]")
    LOCATOR_PROGRESS_BAR = (By.XPATH, "//div[contains(@class, 'progress-bar') or contains(@class, 'loading')]")
    LOCATOR_ERROR_MESSAGE = (By.XPATH, "//div[contains(@class, 'error') or contains(@class, 'message') or contains(@class, 'alert')]")
    LOCATOR_SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class, 'success') or contains(@class, 'message') or contains(@class, 'alert') and not(contains(@class, 'error'))]")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.base_url = "/prompt-workbench"  # 假设提示词工作台页面路径
    
    def navigate_to_prompt_workbench(self):
        """导航到提示词工作台页面"""
        self.driver.get(f"{self.driver.current_url}/prompt-workbench")
    
    def enter_prompt(self, prompt):
        """输入提示词"""
        self.input_text(self.LOCATOR_PROMPT_INPUT, prompt)
    
    def click_optimize_button(self):
        """点击优化按钮"""
        self.click_element(self.LOCATOR_OPTIMIZE_BUTTON)
    
    def click_generate_button(self):
        """点击生成按钮"""
        self.click_element(self.LOCATOR_GENERATE_BUTTON)
    
    def get_result_output(self):
        """获取结果输出"""
        if self.is_element_present(self.LOCATOR_RESULT_OUTPUT):
            return self.get_text(self.LOCATOR_RESULT_OUTPUT)
        return None
    
    def click_history_button(self):
        """点击历史记录按钮"""
        self.click_element(self.LOCATOR_HISTORY_BUTTON)
    
    def click_import_button(self):
        """点击导入按钮"""
        self.click_element(self.LOCATOR_IMPORT_BUTTON)
    
    def upload_file(self, file_path):
        """上传文件"""
        self.input_text(self.LOCATOR_FILE_UPLOAD_INPUT, file_path)
    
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
    
    def optimize_prompt(self, prompt):
        """执行提示词优化流程"""
        self.enter_prompt(prompt)
        self.click_optimize_button()