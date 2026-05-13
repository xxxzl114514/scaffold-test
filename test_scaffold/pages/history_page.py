"""
历史记录页面对象
"""
from helpers.base_page import BasePage
from selenium.webdriver.common.by import By


class HistoryPage(BasePage):
    # 页面元素定位器
    LOCATOR_AI_HISTORY_TAB = (By.XPATH, "//button[contains(text(), 'AI优化历史') or contains(text(), 'AI History') or contains(@data-tab, 'ai')]")
    LOCATOR_IMAGE_HISTORY_TAB = (By.XPATH, "//button[contains(text(), '生图历史') or contains(text(), 'Image History') or contains(@data-tab, 'image')]")
    LOCATOR_HISTORY_LIST = (By.XPATH, "//div[contains(@class, 'history-list') or contains(@class, 'records-list')]")
    LOCATOR_HISTORY_ITEM = (By.XPATH, "//div[contains(@class, 'history-item') or contains(@class, 'record-item')]")
    LOCATOR_DELETE_BUTTON = (By.XPATH, "//button[contains(text(), '删除') or contains(text(), 'Delete') or contains(@class, 'delete-btn')]")
    LOCATOR_CLEAR_ALL_BUTTON = (By.XPATH, "//button[contains(text(), '清空全部') or contains(text(), 'Clear All') or contains(@class, 'clear-all-btn')]")
    LOCATOR_DETAIL_BUTTON = (By.XPATH, "//button[contains(text(), '详情') or contains(text(), 'Detail') or contains(@class, 'detail-btn')]")
    LOCATOR_SEARCH_INPUT = (By.XPATH, "//input[@placeholder='搜索历史' or @placeholder='Search History' or contains(@class, 'search-input')]")
    LOCATOR_SORT_DROPDOWN = (By.XPATH, "//select[contains(@class, 'sort-select') or contains(@class, 'order-select')]")
    LOCATOR_COUNT_DISPLAY = (By.XPATH, "//span[contains(@class, 'count-display') or contains(@class, 'total-count')]")
    LOCATOR_ERROR_MESSAGE = (By.XPATH, "//div[contains(@class, 'error') or contains(@class, 'message') or contains(@class, 'alert')]")
    LOCATOR_SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class, 'success') or contains(@class, 'message') or contains(@class, 'alert') and not(contains(@class, 'error'))]")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.base_url = "/history"  # 假设历史记录页面路径
    
    def navigate_to_history(self):
        """导航到历史记录页面"""
        self.driver.get(f"{self.driver.current_url}/history")
    
    def click_ai_history_tab(self):
        """点击AI历史标签"""
        self.click_element(self.LOCATOR_AI_HISTORY_TAB)
    
    def click_image_history_tab(self):
        """点击图片历史标签"""
        self.click_element(self.LOCATOR_IMAGE_HISTORY_TAB)
    
    def is_history_list_visible(self):
        """检查历史列表是否可见"""
        return self.is_element_present(self.LOCATOR_HISTORY_LIST)
    
    def get_history_items_count(self):
        """获取历史项目数量"""
        items = self.find_elements(self.LOCATOR_HISTORY_ITEM)
        return len(items)
    
    def click_delete_button_for_item(self, item_index=0):
        """点击特定历史项目的删除按钮"""
        items = self.find_elements(self.LOCATOR_HISTORY_ITEM)
        if item_index < len(items):
            # 在特定历史项目内查找删除按钮
            delete_btn = items[item_index].find_element(By.XPATH, ".//button[contains(text(), '删除') or contains(text(), 'Delete')]")
            delete_btn.click()
    
    def click_clear_all_button(self):
        """点击清空全部按钮"""
        self.click_element(self.LOCATOR_CLEAR_ALL_BUTTON)
    
    def click_detail_button_for_item(self, item_index=0):
        """点击特定历史项目的详情按钮"""
        items = self.find_elements(self.LOCATOR_HISTORY_ITEM)
        if item_index < len(items):
            # 在特定历史项目内查找详情按钮
            detail_btn = items[item_index].find_element(By.XPATH, ".//button[contains(text(), '详情') or contains(text(), 'Detail')]")
            detail_btn.click()
    
    def enter_search_query(self, query):
        """输入搜索查询"""
        self.input_text(self.LOCATOR_SEARCH_INPUT, query)
    
    def select_sort_option(self, option_value):
        """选择排序选项"""
        self.select_dropdown_by_value(self.LOCATOR_SORT_DROPDOWN, option_value)
    
    def get_count_display(self):
        """获取计数显示"""
        if self.is_element_present(self.LOCATOR_COUNT_DISPLAY):
            return self.get_text(self.LOCATOR_COUNT_DISPLAY)
        return None
    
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