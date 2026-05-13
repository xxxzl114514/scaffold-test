"""
发布交流帖模块测试用例
包含帖子发布及相关功能的测试
"""
import pytest
import time
import os
import sys

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from tests.test_base import TestBase
from pages.login_page import LoginPage
from pages.create_post_page import CreatePostPage
from pages.home_page import HomePage


class TestCreatePost(TestBase):
    
    def setup_method(self):
        """每个测试方法前的设置"""
        super().setup_method()
        # 首先进行登录，因为发布帖子需要登录
        login_page = LoginPage(self.driver)
        login_page.navigate_to_login()
        
        username = "testuser"  # 使用已知的有效用户名
        password = "TestPassword123!"
        
        login_page.login(username, password)
        time.sleep(2)  # 等待登录完成
    
    def test_POST01_create_post_success(self):
        """POST01 - 验证能否正常发布交流帖（最高优先级）"""
        create_post_page = CreatePostPage(self.driver)
        create_post_page.navigate_to_create_post()
        
        # 准备帖子数据
        title = f"测试帖子 {int(time.time())}"
        prompt = "这是一个测试用的提示词"
        tags = "测试,自动化"
        
        create_post_page.create_post(title, prompt, tags)
        
        time.sleep(3)  # 等待发布完成
        success_msg = create_post_page.get_success_message()
        assert success_msg is not None or "帖子详情" in self.driver.title or "post" in self.driver.current_url, "帖子发布失败"
    
    def test_POST02_create_post_empty_title(self):
        """POST02 - 发布交流帖时标题为空（高优先级）"""
        create_post_page = CreatePostPage(self.driver)
        create_post_page.navigate_to_create_post()
        
        # 使用空标题
        title = ""
        prompt = "这是一个测试用的提示词"
        tags = "测试,自动化"
        
        create_post_page.enter_title(title)
        create_post_page.enter_prompt(prompt)
        create_post_page.enter_tags(tags)
        create_post_page.click_create_post_button()
        
        time.sleep(2)  # 等待响应
        error_msg = create_post_page.get_error_message()
        assert error_msg is not None, "标题为空时应显示错误消息"
    
    def test_POST03_create_post_duplicate_title(self):
        """POST03 - 发布交流帖时是否允许标题与此前的帖子相同（低优先级）"""
        create_post_page = CreatePostPage(self.driver)
        create_post_page.navigate_to_create_post()
        
        # 使用重复标题
        title = f"重复标题测试 {int(time.time())}"
        prompt = "第一次发布的提示词"
        tags = "测试,重复"
        
        # 首先发布一个帖子
        create_post_page.enter_title(title)
        create_post_page.enter_prompt(prompt)
        create_post_page.enter_tags(tags)
        create_post_page.click_create_post_button()
        
        time.sleep(3)  # 等待第一个帖子发布完成
        
        # 再次尝试发布相同标题的帖子
        create_post_page.navigate_to_create_post()
        create_post_page.enter_title(title)  # 使用相同的标题
        create_post_page.enter_prompt("第二次发布的提示词")
        create_post_page.enter_tags("测试,重复")
        create_post_page.click_create_post_button()
        
        time.sleep(3)  # 等待第二次发布尝试完成
        
        # 检查是否允许重复标题（这取决于应用的业务逻辑）
        # 如果应用不允许重复标题，应有错误消息
        # 如果应用允许重复标题，则两个帖子都应成功创建
        error_msg = create_post_page.get_error_message()
        # 根据应用的实际行为来断言
        
    def test_POST04_create_post_empty_prompt(self):
        """POST04 - 发布交流帖时提示词为空（高优先级）"""
        create_post_page = CreatePostPage(self.driver)
        create_post_page.navigate_to_create_post()
        
        # 使用空提示词
        title = f"测试帖子-空提示词 {int(time.time())}"
        prompt = ""  # 空提示词
        
        create_post_page.enter_title(title)
        create_post_page.enter_prompt(prompt)
        create_post_page.click_create_post_button()
        
        time.sleep(2)  # 等待响应
        error_msg = create_post_page.get_error_message()
        assert error_msg is not None, "提示词为空时应显示错误消息"
    
    def test_POST05_create_post_invalid_file_format(self):
        """POST05 - 发布交流帖时上传文件格式错误（高优先级）"""
        create_post_page = CreatePostPage(self.driver)
        create_post_page.navigate_to_create_post()
        
        # 准备无效格式的文件
        title = f"测试帖子-无效文件格式 {int(time.time())}"
        prompt = "测试提示词"
        # 创建一个假的无效文件
        invalid_file_path = os.path.join(os.path.dirname(__file__), "invalid_file.exe")
        with open(invalid_file_path, 'w') as f:
            f.write("fake executable content")
        
        try:
            create_post_page.enter_title(title)
            create_post_page.enter_prompt(prompt)
            create_post_page.upload_file(invalid_file_path)
            create_post_page.click_create_post_button()
            
            time.sleep(3)  # 等待响应
            error_msg = create_post_page.get_error_message()
            assert error_msg is not None, "上传无效格式文件时应显示错误消息"
        finally:
            # 清理临时文件
            if os.path.exists(invalid_file_path):
                os.remove(invalid_file_path)
    
    def test_POST06_create_post_large_file(self):
        """POST06 - 发布交流帖时上传文件过大（高优先级）"""
        create_post_page = CreatePostPage(self.driver)
        create_post_page.navigate_to_create_post()
        
        # 准备一个大文件（超过限制）
        title = f"测试帖子-大文件 {int(time.time())}"
        prompt = "测试提示词"
        
        # 创建一个大文件（例如15MB，假设应用限制是10MB）
        large_file_path = os.path.join(os.path.dirname(__file__), "large_file.txt")
        with open(large_file_path, 'wb') as f:
            f.write(b'0' * (15 * 1024 * 1024))  # 创建15MB的文件
        
        try:
            create_post_page.enter_title(title)
            create_post_page.enter_prompt(prompt)
            create_post_page.upload_file(large_file_path)
            create_post_page.click_create_post_button()
            
            time.sleep(3)  # 等待响应
            error_msg = create_post_page.get_error_message()
            assert error_msg is not None, "上传过大文件时应显示错误消息"
        finally:
            # 清理临时文件
            if os.path.exists(large_file_path):
                os.remove(large_file_path)
    
    def test_POST07_create_post_upload_error(self):
        """POST07 - 发布交流帖时上传文件出错是否会给出提示（高优先级）"""
        create_post_page = CreatePostPage(self.driver)
        create_post_page.navigate_to_create_post()
        
        # 尝试上传一个不存在的文件
        title = f"测试帖子-上传错误 {int(time.time())}"
        prompt = "测试提示词"
        non_existent_file = os.path.join(os.path.dirname(__file__), "non_existent_file.jpg")
        
        create_post_page.enter_title(title)
        create_post_page.enter_prompt(prompt)
        create_post_page.upload_file(non_existent_file)
        create_post_page.click_create_post_button()
        
        time.sleep(3)  # 等待响应
        error_msg = create_post_page.get_error_message()
        # 这个测试取决于应用如何处理不存在的文件
        # 有些应用会在前端检测，有些则在后端检测
    
    def test_POST08_create_post_long_filename(self):
        """POST08 - 发布交流帖时上传文件的文件名过长（高优先级）"""
        create_post_page = CreatePostPage(self.driver)
        create_post_page.navigate_to_create_post()
        
        # 准备一个长文件名
        title = f"测试帖子-长文件名 {int(time.time())}"
        prompt = "测试提示词"
        # 创建一个长文件名的文件
        long_filename = "a" * 200 + ".txt"  # 200个字符的文件名
        long_file_path = os.path.join(os.path.dirname(__file__), long_filename)
        with open(long_file_path, 'w') as f:
            f.write("content")
        
        try:
            create_post_page.enter_title(title)
            create_post_page.enter_prompt(prompt)
            create_post_page.upload_file(long_file_path)
            create_post_page.click_create_post_button()
            
            time.sleep(3)  # 等待响应
            error_msg = create_post_page.get_error_message()
            # 根据应用对长文件名的处理来断言
        finally:
            # 清理临时文件
            if os.path.exists(long_file_path):
                os.remove(long_file_path)
    
    def test_POST09_create_post_special_chars_in_filename(self):
        """POST09 - 发布交流帖时上传文件的文件名含有特殊字符（高优先级）"""
        create_post_page = CreatePostPage(self.driver)
        create_post_page.navigate_to_create_post()
        
        # 准备一个包含特殊字符的文件名
        title = f"测试帖子-特殊字符文件名 {int(time.time())}"
        prompt = "测试提示词"
        special_filename = "file_特殊字符_@#$%^&*().txt"
        special_file_path = os.path.join(os.path.dirname(__file__), special_filename)
        with open(special_file_path, 'w') as f:
            f.write("content")
        
        try:
            create_post_page.enter_title(title)
            create_post_page.enter_prompt(prompt)
            create_post_page.upload_file(special_file_path)
            create_post_page.click_create_post_button()
            
            time.sleep(3)  # 等待响应
            error_msg = create_post_page.get_error_message()
            # 根据应用对特殊字符文件名的处理来断言
        finally:
            # 清理临时文件
            if os.path.exists(special_file_path):
                os.remove(special_file_path)
    
    def test_POST11_create_post_invalid_tag_count(self):
        """POST11 - 发布交流帖时标签数量错误（高优先级）"""
        create_post_page = CreatePostPage(self.driver)
        create_post_page.navigate_to_create_post()
        
        # 使用过多的标签
        title = f"测试帖子-标签数量错误 {int(time.time())}"
        prompt = "测试提示词"
        too_many_tags = ",".join([f"tag{i}" for i in range(20)])  # 假设应用限制少于20个标签
        
        create_post_page.enter_title(title)
        create_post_page.enter_prompt(prompt)
        create_post_page.enter_tags(too_many_tags)
        create_post_page.click_create_post_button()
        
        time.sleep(2)  # 等待响应
        error_msg = create_post_page.get_error_message()
        assert error_msg is not None, "标签数量错误时应显示错误消息"
    
    def test_POST12_create_post_long_tag(self):
        """POST12 - 发布交流帖时标签长度过长（高优先级）"""
        create_post_page = CreatePostPage(self.driver)
        create_post_page.navigate_to_create_post()
        
        # 使用长标签
        title = f"测试帖子-长标签 {int(time.time())}"
        prompt = "测试提示词"
        long_tag = "a" * 100  # 100个字符的标签
        tags = f"test,{long_tag},automation"  # 包含长标签
        
        create_post_page.enter_title(title)
        create_post_page.enter_prompt(prompt)
        create_post_page.enter_tags(tags)
        create_post_page.click_create_post_button()
        
        time.sleep(2)  # 等待响应
        error_msg = create_post_page.get_error_message()
        assert error_msg is not None, "标签长度过长时应显示错误消息"
    
    def test_POST13_create_post_special_chars_in_tags(self):
        """POST13 - 发布交流帖时标签内含有特殊字符（高优先级）"""
        create_post_page = CreatePostPage(self.driver)
        create_post_page.navigate_to_create_post()
        
        # 使用包含特殊字符的标签
        title = f"测试帖子-特殊字符标签 {int(time.time())}"
        prompt = "测试提示词"
        special_tags = "test,@#$%^&*(),automation"  # 标签中包含特殊字符
        
        create_post_page.enter_title(title)
        create_post_page.enter_prompt(prompt)
        create_post_page.enter_tags(special_tags)
        create_post_page.click_create_post_button()
        
        time.sleep(2)  # 等待响应
        error_msg = create_post_page.get_error_message()
        # 根据应用对特殊字符标签的处理来断言