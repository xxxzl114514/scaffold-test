"""
首页页面对象
"""
from helpers.base_page import BasePage
from selenium.webdriver.common.by import By


class HomePage(BasePage):
    # 页面元素定位器
    LOCATOR_LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), '登录') or contains(@class, 'login-btn')]")
    LOCATOR_REGISTER_BUTTON = (By.XPATH, "//button[contains(text(), '注册') or contains(@class, 'register-btn')]")
    LOCATOR_SEARCH_INPUT = (By.XPATH, "//input[@placeholder='搜索...' or contains(@class, 'search-input')]")
    LOCATOR_SEARCH_BUTTON = (By.XPATH, "//button[contains(@class, 'search-btn') or contains(@class, 'search-icon')]")
    LOCATOR_RECOMMENDED_POSTS_SECTION = (By.XPATH, "//div[contains(@class, 'recommended-posts') or contains(@class, 'home-recommend')]")
    LOCATOR_HOTTEST_POSTS_SECTION = (By.XPATH, "//div[contains(@class, 'hot-posts') or contains(@class, 'home-hot')]")
    LOCATOR_NEWEST_POSTS_SECTION = (By.XPATH, "//div[contains(@class, 'new-posts') or contains(@class, 'home-new')]")
    LOCATOR_COMMUNITY_FEED = (By.XPATH, "//div[contains(@class, 'community-feed') or contains(@class, 'community-dynamic')]")
    LOCATOR_PROFILE_MENU = (By.XPATH, "//div[contains(@class, 'profile-menu') or contains(@class, 'user-dropdown')]")
    LOCATOR_LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), '退出登录') or contains(text(), 'Logout') or contains(@class, 'logout-btn')]")
    LOCATOR_CREATE_POST_BUTTON = (By.XPATH, "//button[contains(text(), '发布') or contains(text(), 'Create Post') or contains(@class, 'create-post-btn')]")
    LOCATOR_USER_PROFILE_LINK = (By.XPATH, "//a[contains(@class, 'user-profile-link') or contains(@href, '/profile')]")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def click_login_button(self):
        """点击登录按钮"""
        self.click_element(self.LOCATOR_LOGIN_BUTTON)
    
    def click_register_button(self):
        """点击注册按钮"""
        self.click_element(self.LOCATOR_REGISTER_BUTTON)
    
    def enter_search_query(self, query):
        """输入搜索查询"""
        self.input_text(self.LOCATOR_SEARCH_INPUT, query)
    
    def click_search_button(self):
        """点击搜索按钮"""
        self.click_element(self.LOCATOR_SEARCH_BUTTON)
    
    def is_recommended_posts_visible(self):
        """检查推荐帖子区域是否可见"""
        return self.is_element_present(self.LOCATOR_RECOMMENDED_POSTS_SECTION)
    
    def is_hottest_posts_visible(self):
        """检查最热帖子区域是否可见"""
        return self.is_element_present(self.LOCATOR_HOTTEST_POSTS_SECTION)
    
    def is_newest_posts_visible(self):
        """检查最新帖子区域是否可见"""
        return self.is_element_present(self.LOCATOR_NEWEST_POSTS_SECTION)
    
    def is_community_feed_visible(self):
        """检查社区动态是否可见"""
        return self.is_element_present(self.LOCATOR_COMMUNITY_FEED)
    
    def click_profile_menu(self):
        """点击用户菜单"""
        self.click_element(self.LOCATOR_PROFILE_MENU)
    
    def click_logout_button(self):
        """点击退出登录按钮"""
        self.click_element(self.LOCATOR_LOGOUT_BUTTON)
    
    def click_create_post_button(self):
        """点击创建帖子按钮"""
        self.click_element(self.LOCATOR_CREATE_POST_BUTTON)
    
    def click_user_profile_link(self):
        """点击用户档案链接"""
        self.click_element(self.LOCATOR_USER_PROFILE_LINK)