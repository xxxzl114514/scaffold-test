"""
页面基础类
提供通用页面操作方法
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from config.config import Config


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.DEFAULT_TIMEOUT)
    
    def find_element(self, locator):
        """
        查找元素
        :param locator: (By, value) 元组
        :return: WebElement
        """
        return self.wait.until(EC.presence_of_element_located(locator))
    
    def find_elements(self, locator):
        """
        查找多个元素
        :param locator: (By, value) 元组
        :return: WebElement列表
        """
        return self.wait.until(EC.presence_of_all_elements_located(locator))
    
    def click_element(self, locator):
        """
        点击元素
        :param locator: (By, value) 元组
        """
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
    
    def input_text(self, locator, text):
        """
        输入文本
        :param locator: (By, value) 元组
        :param text: 要输入的文本
        """
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
    
    def get_text(self, locator):
        """
        获取元素文本
        :param locator: (By, value) 元组
        :return: 元素文本
        """
        element = self.find_element(locator)
        return element.text
    
    def is_element_present(self, locator):
        """
        检查元素是否存在
        :param locator: (By, value) 元组
        :return: True/False
        """
        try:
            self.find_element(locator)
            return True
        except TimeoutException:
            return False
    
    def select_dropdown_by_value(self, locator, value):
        """
        通过值选择下拉框选项
        :param locator: (By, value) 元组
        :param value: 要选择的值
        """
        element = self.find_element(locator)
        select = Select(element)
        select.select_by_value(value)
    
    def select_dropdown_by_visible_text(self, locator, text):
        """
        通过可见文本选择下拉框选项
        :param locator: (By, value) 元组
        :param text: 要选择的文本
        """
        element = self.find_element(locator)
        select = Select(element)
        select.select_by_visible_text(text)
    
    def wait_for_element_to_disappear(self, locator):
        """
        等待元素消失
        :param locator: (By, value) 元组
        """
        try:
            self.wait.until_not(EC.presence_of_element_located(locator))
        except TimeoutException:
            pass  # 如果元素一直存在，也不抛异常
    
    def scroll_to_element(self, locator):
        """
        滚动到元素位置
        :param locator: (By, value) 元组
        """
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
    
    def execute_js(self, script, *args):
        """
        执行JavaScript代码
        :param script: JavaScript代码
        :param args: 参数
        :return: 执行结果
        """
        return self.driver.execute_script(script, *args)
    
    def take_screenshot(self, filename):
        """
        截取屏幕快照
        :param filename: 文件名
        """
        self.driver.save_screenshot(filename)
    
    def navigate_to(self, url):
        """
        导航到指定URL
        :param url: URL地址
        """
        self.driver.get(url)