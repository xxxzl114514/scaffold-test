"""
浏览历史页面对象
"""
from helpers.base_page import BasePage
from selenium.webdriver.common.by import By


class BrowseHistoryPage(BasePage):
    # 页面元素定位器
    LOCATOR_HISTORY_LIST = (By.XPATH, "//div[contains(@class, 'history-list') or contains(@class, 'browse-history-list')]")
    LOCATOR_HISTORY_ITEM = (By.XPATH, "//div[contains(@class, 'history-item') or contains(@class, 'browse-item')]")
    LOCATOR_DELETE_BUTTON = (By.XPATH, "//button[contains(text(), '删除') or contains(text(), 'Delete') or contains(@class, 'delete-btn')]")
    LOCATOR_CLEAR_ALL_BUTTON = (By.XPATH, "//button[contains(text(), '清空全部') or contains(text(), 'Clear All') or contains(@class, 'clear-all-btn')]")
    LOCATOR_POST_LINK = (By.XPATH, "//a[contains(@class, 'post-link') or contains(@class, 'history-post-link')]")
    LOCATOR_ITEM_TITLE = (By.XPATH, "//div[contains(@class, 'item-title') or contains(@class, 'history-title')]")
    LOCATOR_ITEM_DATE = (By.XPATH, "//div[contains(@class, 'item-date') or contains(@class, 'history-date')]")
    LOCATOR_ERROR_MESSAGE = (By.XPATH, "//div[contains(@class, 'error') or contains(@class, 'message') or contains(@class, 'alert')]")
    LOCATOR_SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class, 'success') or contains(@class, 'message') or contains(@class, 'alert') and not(contains(@class, 'error'))]")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.base_url = "/browse-history"  # 假设浏览历史页面路径
    
    def navigate_to_browse_history(self):
        """导航到浏览历史页面"""
        self.driver.get(f"{self.driver.current_url}/browse-history")
    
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
    
    def click_post_link_for_item(self, item_index=0):
        """点击特定历史项目的帖子链接"""
        items = self.find_elements(self.LOCATOR_HISTORY_ITEM)
        if item_index < len(items):
            # 在特定历史项目内查找帖子链接
            post_link = items[item_index].find_element(By.XPATH, ".//a[contains(@class, 'post-link') or contains(@class, 'history-post-link')]")
            post_link.click()
    
    def get_item_title(self, item_index=0):
        """获取特定历史项目的标题"""
        items = self.find_elements(self.LOCATOR_HISTORY_ITEM)
        if item_index < len(items):
            title_element = items[item_index].find_element(By.XPATH, ".//div[contains(@class, 'item-title') or contains(@class, 'history-title')]")
            return title_element.text
        return None
    
    def get_item_date(self, item_index=0):
        """获取特定历史项目的日期"""
        items = self.find_elements(self.LOCATOR_HISTORY_ITEM)
        if item_index < len(items):
            date_element = items[item_index].find_element(By.XPATH, ".//div[contains(@class, 'item-date') or contains(@class, 'history-date')]")
            return date_element.text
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