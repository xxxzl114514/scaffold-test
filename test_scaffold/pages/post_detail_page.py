"""
帖子详情页面对象
"""
from helpers.base_page import BasePage
from selenium.webdriver.common.by import By


class PostDetailPage(BasePage):
    # 页面元素定位器
    LOCATOR_POST_TITLE = (By.XPATH, "//h1[contains(@class, 'post-title') or contains(@class, 'title')] | //div[contains(@class, 'post-header')]//h1")
    LOCATOR_POST_CONTENT = (By.XPATH, "//div[contains(@class, 'post-content') or contains(@class, 'content')]")
    LOCATOR_POST_AUTHOR = (By.XPATH, "//div[contains(@class, 'post-author') or contains(@class, 'author')]")
    LOCATOR_POST_DATE = (By.XPATH, "//div[contains(@class, 'post-date') or contains(@class, 'date')]")
    LOCATOR_LIKE_BUTTON = (By.XPATH, "//button[contains(@class, 'like-btn') or contains(@class, 'like-button')]")
    LOCATOR_DISLIKE_BUTTON = (By.XPATH, "//button[contains(@class, 'dislike-btn') or contains(@class, 'dislike-button')]")
    LOCATOR_FAVORITE_BUTTON = (By.XPATH, "//button[contains(@class, 'favorite-btn') or contains(@class, 'favorite-button') or contains(@class, 'bookmark-btn')]")
    LOCATOR_COMMENT_INPUT = (By.XPATH, "//textarea[contains(@class, 'comment-input') or contains(@placeholder, '评论') or contains(@placeholder, 'Comment')]")
    LOCATOR_COMMENT_BUTTON = (By.XPATH, "//button[contains(text(), '评论') or contains(text(), 'Comment') or contains(@class, 'comment-btn')]")
    LOCATOR_COMMENTS_SECTION = (By.XPATH, "//div[contains(@class, 'comments-section') or contains(@class, 'comments-list')]")
    LOCATOR_EDIT_POST_BUTTON = (By.XPATH, "//button[contains(text(), '编辑') or contains(text(), 'Edit') or contains(@class, 'edit-btn')]")
    LOCATOR_DELETE_POST_BUTTON = (By.XPATH, "//button[contains(text(), '删除') or contains(text(), 'Delete') or contains(@class, 'delete-btn')]")
    LOCATOR_SHARE_BUTTON = (By.XPATH, "//button[contains(text(), '分享') or contains(text(), 'Share') or contains(@class, 'share-btn')]")
    LOCATOR_BACK_BUTTON = (By.XPATH, "//button[contains(text(), '返回') or contains(text(), 'Back') or contains(@class, 'back-btn')]")
    LOCATOR_LIKE_COUNT = (By.XPATH, "//span[contains(@class, 'like-count') or contains(@class, 'likes')]")
    LOCATOR_COMMENT_COUNT = (By.XPATH, "//span[contains(@class, 'comment-count') or contains(@class, 'comments')]")
    LOCATOR_FAVORITE_COUNT = (By.XPATH, "//span[contains(@class, 'favorite-count') or contains(@class, 'favorites')]")
    LOCATOR_ERROR_MESSAGE = (By.XPATH, "//div[contains(@class, 'error') or contains(@class, 'message') or contains(@class, 'alert')]")
    LOCATOR_SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class, 'success') or contains(@class, 'message') or contains(@class, 'alert') and not(contains(@class, 'error'))]")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def get_post_title(self):
        """获取帖子标题"""
        if self.is_element_present(self.LOCATOR_POST_TITLE):
            return self.get_text(self.LOCATOR_POST_TITLE)
        return None
    
    def get_post_content(self):
        """获取帖子内容"""
        if self.is_element_present(self.LOCATOR_POST_CONTENT):
            return self.get_text(self.LOCATOR_POST_CONTENT)
        return None
    
    def get_post_author(self):
        """获取帖子作者"""
        if self.is_element_present(self.LOCATOR_POST_AUTHOR):
            return self.get_text(self.LOCATOR_POST_AUTHOR)
        return None
    
    def get_post_date(self):
        """获取帖子日期"""
        if self.is_element_present(self.LOCATOR_POST_DATE):
            return self.get_text(self.LOCATOR_POST_DATE)
        return None
    
    def click_like_button(self):
        """点击点赞按钮"""
        self.click_element(self.LOCATOR_LIKE_BUTTON)
    
    def click_dislike_button(self):
        """点击取消点赞按钮"""
        self.click_element(self.LOCATOR_DISLIKE_BUTTON)
    
    def click_favorite_button(self):
        """点击收藏按钮"""
        self.click_element(self.LOCATOR_FAVORITE_BUTTON)
    
    def enter_comment(self, comment):
        """输入评论"""
        self.input_text(self.LOCATOR_COMMENT_INPUT, comment)
    
    def click_comment_button(self):
        """点击评论按钮"""
        self.click_element(self.LOCATOR_COMMENT_BUTTON)
    
    def is_comments_section_visible(self):
        """检查评论区域是否可见"""
        return self.is_element_present(self.LOCATOR_COMMENTS_SECTION)
    
    def click_edit_post_button(self):
        """点击编辑帖子按钮"""
        self.click_element(self.LOCATOR_EDIT_POST_BUTTON)
    
    def click_delete_post_button(self):
        """点击删除帖子按钮"""
        self.click_element(self.LOCATOR_DELETE_POST_BUTTON)
    
    def click_share_button(self):
        """点击分享按钮"""
        self.click_element(self.LOCATOR_SHARE_BUTTON)
    
    def click_back_button(self):
        """点击返回按钮"""
        self.click_element(self.LOCATOR_BACK_BUTTON)
    
    def get_like_count(self):
        """获取点赞数"""
        if self.is_element_present(self.LOCATOR_LIKE_COUNT):
            return self.get_text(self.LOCATOR_LIKE_COUNT)
        return "0"
    
    def get_comment_count(self):
        """获取评论数"""
        if self.is_element_present(self.LOCATOR_COMMENT_COUNT):
            return self.get_text(self.LOCATOR_COMMENT_COUNT)
        return "0"
    
    def get_favorite_count(self):
        """获取收藏数"""
        if self.is_element_present(self.LOCATOR_FAVORITE_COUNT):
            return self.get_text(self.LOCATOR_FAVORITE_COUNT)
        return "0"
    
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
    
    def add_comment(self, comment):
        """添加评论"""
        self.enter_comment(comment)
        self.click_comment_button()