"""
浏览器辅助类
负责初始化和管理WebDriver实例
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from config.config import Config


class BrowserHelper:
    def __init__(self):
        self.driver = None
    
    def get_driver(self):
        """
        获取WebDriver实例
        :return: WebDriver实例
        """
        if Config.BROWSER_NAME.lower() == 'chrome':
            self.driver = self._get_chrome_driver()
        elif Config.BROWSER_NAME.lower() == 'firefox':
            self.driver = self._get_firefox_driver()
        else:
            raise ValueError(f"不支持的浏览器: {Config.BROWSER_NAME}")
        
        # 设置页面加载超时
        self.driver.set_page_load_timeout(Config.DEFAULT_TIMEOUT)
        return self.driver
    
    def _get_chrome_driver(self):
        """
        获取Chrome WebDriver实例
        :return: Chrome WebDriver实例
        """
        chrome_options = Options()
        if Config.HEADLESS:
            chrome_options.add_argument('--headless')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--window-size=1920,1080')
        
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        return driver
    
    def _get_firefox_driver(self):
        """
        获取Firefox WebDriver实例
        :return: Firefox WebDriver实例
        """
        firefox_options = FirefoxOptions()
        if Config.HEADLESS:
            firefox_options.add_argument('--headless')
        
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=firefox_options)
        return driver
    
    def quit_driver(self):
        """
        关闭WebDriver实例
        """
        if self.driver:
            self.driver.quit()