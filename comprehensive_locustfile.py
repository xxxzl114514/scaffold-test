from locust import HttpUser, task, between, SequentialTaskSet
import json
import random
import tempfile
import os


class ScaffoldUser(HttpUser):
    """
    Scaffold应用性能测试用户类
    """
    wait_time = between(1, 3)  # 用户操作间隔时间
    token = None

    # 设置主机地址为远程服务器
    host = "http://ccb.aoinatsu.com/"

    def on_start(self):
        """用户开始时的初始化操作"""
        # 尝试获取认证token（如果需要的话）
        self.login_if_needed()

    def login_if_needed(self):
        """如果需要登录则执行登录操作"""
        login_payload = {
            "name": "xxxzl114",
            "password": "12345678"
        }
        try:
            response = self.client.post("/api/user/login", json=login_payload)
            if response.status_code == 200:
                data = response.json()
                self.token = data.get("token", "")
                print(f"登录成功，获取token: {self.token[:20]}..." if self.token else "登录失败：未获取到token")
            else:
                print(f"登录失败，状态码: {response.status_code}, 响应: {response.text}")
        except Exception as e:
            print(f"登录异常: {e}")
            # 如果登录失败，继续执行其他任务
            pass

    def add_auth_header(self):
        """添加认证头到请求"""
        headers = {}
        if self.token:
            headers['Authorization'] = f'Bearer {self.token}'
        return headers

    @task(4)
    def health_check(self):
        """检查API健康状态"""
        headers = self.add_auth_header()
        self.client.get("/api/health", headers=headers)

    @task(3)
    def get_statistics(self):
        """获取API统计数据"""
        headers = self.add_auth_header()
        self.client.get("/api/statistics", headers=headers)

    @task(3)
    def get_recommend_posts(self):
        """获取推荐帖子"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            self.client.get(f"/api/user/{user_id}/recommend", headers=headers)
        except:
            pass

    @task(2)
    def get_hotest_posts(self):
        """获取最热帖子"""
        headers = self.add_auth_header()
        self.client.get("/api/user/hotest", headers=headers)

    @task(2)
    def get_newest_posts(self):
        """获取最新帖子"""
        headers = self.add_auth_header()
        self.client.get("/api/user/newest", headers=headers)

    @task(1)
    def upload_file(self):
        """文件上传测试"""
        # 创建测试文件
        test_content = f"Test file content for performance testing {random.randint(1, 10000)}"

        files = {
            'files': ('test_file.txt', test_content.encode('utf-8'), 'text/plain')
        }

        headers = self.add_auth_header()
        if self.token:
            headers['Authorization'] = f'Bearer {self.token}'

        try:
            self.client.post("/api/file/upload", files=files, headers=headers)
        except Exception as e:
            # 忽略上传错误，继续测试
            pass

    @task(1)
    def ai_optimize_request(self):
        """AI优化请求测试"""
        headers = self.add_auth_header()
        if self.token:
            headers['Authorization'] = f'Bearer {self.token}'

        payload = {
            "prompt": f"Test prompt for performance evaluation {random.randint(1, 1000)}",
            "stages": 4
        }

        try:
            self.client.post("/api/optimize", headers=headers, json=payload)
        except Exception as e:
            # 忽略错误，继续测试
            pass

    @task(1)
    def get_user_posts(self):
        """获取用户帖子"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            self.client.get(f"/api/user/{user_id}/posts", headers=headers)
        except:
            pass

    @task(1)
    def get_post_detail(self):
        """获取帖子详情"""
        headers = self.add_auth_header()
        try:
            post_id = random.randint(1, 100)
            user_id = random.randint(1, 100)
            self.client.get(f"/api/user/post/{post_id}?user_id={user_id}", headers=headers)
        except:
            pass

    @task(1)
    def create_post(self):
        """创建帖子"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            post_data = {
                'title': f'Test Post {random.randint(1, 1000)}',
                'context': f'Test content for post {random.randint(1, 1000)}',
                'author_name': 'test_author'
            }
            self.client.post(f"/api/user/{user_id}/create_post", data=post_data, headers=headers)
        except:
            pass

    @task(1)
    def update_post(self):
        """更新帖子"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            post_id = random.randint(1, 100)
            post_data = {
                'title': f'Updated Post {random.randint(1, 1000)}',
                'context': f'Updated content for post {random.randint(1, 1000)}'
            }
            self.client.put(f"/api/user/{user_id}/{post_id}/update_post", data=post_data, headers=headers)
        except:
            pass

    @task(1)
    def delete_post(self):
        """删除帖子"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            post_id = random.randint(1, 100)
            self.client.delete(f"/api/user/{user_id}/{post_id}/delete_post", headers=headers)
        except:
            pass

    @task(1)
    def create_comment(self):
        """创建评论"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            post_id = random.randint(1, 100)
            comment_data = {
                'context': f'Test comment {random.randint(1, 1000)}'
            }
            self.client.post(f"/api/user/{user_id}/{post_id}/create_comment", data=comment_data, headers=headers)
        except:
            pass

    @task(1)
    def delete_comment(self):
        """删除评论"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            comment_id = random.randint(1, 100)
            self.client.delete(f"/api/user/{user_id}/{comment_id}/delete_comment", headers=headers)
        except:
            pass

    @task(1)
    def toggle_like(self):
        """切换点赞状态"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            post_id = random.randint(1, 100)
            self.client.post(f"/api/user/{user_id}/{post_id}/like", headers=headers)
        except:
            pass

    @task(1)
    def get_like_status(self):
        """获取点赞状态"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            post_id = random.randint(1, 100)
            self.client.get(f"/api/user/{user_id}/{post_id}/like/status", headers=headers)
        except:
            pass

    @task(1)
    def toggle_favorite(self):
        """切换收藏状态"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            post_id = random.randint(1, 100)
            self.client.post(f"/api/user/{user_id}/{post_id}/favorite", headers=headers)
        except:
            pass

    @task(1)
    def get_favorite_status(self):
        """获取收藏状态"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            post_id = random.randint(1, 100)
            self.client.get(f"/api/user/{user_id}/{post_id}/favorite/status", headers=headers)
        except:
            pass

    @task(1)
    def get_user_favorites(self):
        """获取用户收藏"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            self.client.get(f"/api/user/{user_id}/favorites", headers=headers)
        except:
            pass

    @task(1)
    def get_browse_history(self):
        """获取浏览历史"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            self.client.get(f"/api/user/{user_id}/history/browse", headers=headers)
        except:
            pass

    @task(1)
    def delete_browse_history(self):
        """删除浏览历史记录"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            record_id = random.randint(1, 100)
            self.client.delete(f"/api/user/{user_id}/history/browse/{record_id}", headers=headers)
        except:
            pass

    @task(1)
    def clear_browse_history(self):
        """清空浏览历史"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            self.client.delete(f"/api/user/{user_id}/history/browse", headers=headers)
        except:
            pass

    @task(1)
    def search_posts(self):
        """搜索帖子"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            search_type = random.choice(['title', 'content', 'tag'])
            query = f"test_query_{random.randint(1, 100)}"
            self.client.get(f"/api/user/{user_id}/search?q={query}&type={search_type}", headers=headers)
        except:
            pass

    @task(1)
    def get_search_history(self):
        """获取搜索历史"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            self.client.get(f"/api/user/{user_id}/history/search", headers=headers)
        except:
            pass

    @task(1)
    def delete_search_history(self):
        """删除搜索历史记录"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            record_id = random.randint(1, 100)
            self.client.delete(f"/api/user/{user_id}/history/search/{record_id}", headers=headers)
        except:
            pass

    @task(1)
    def clear_search_history(self):
        """清空搜索历史"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            self.client.delete(f"/api/user/{user_id}/history/search", headers=headers)
        except:
            pass

    @task(1)
    def generate_image(self):
        """AI图片生成"""
        headers = self.add_auth_header()
        if self.token:
            headers['Authorization'] = f'Bearer {self.token}'

        payload = {
            "prompt": f"Test image prompt for performance evaluation {random.randint(1, 1000)}",
        }

        try:
            self.client.post("/api/generate_image", headers=headers, json=payload)
        except Exception as e:
            # 忽略错误，继续测试
            pass

    @task(1)
    def get_ai_history(self):
        """获取AI历史记录"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            self.client.get(f"/api/user/{user_id}/history/ai", headers=headers)
        except:
            pass

    @task(1)
    def get_ai_history_detail(self):
        """获取AI历史记录详情"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            history_id = random.randint(1, 100)
            self.client.get(f"/api/user/{user_id}/history/ai/{history_id}", headers=headers)
        except:
            pass

    @task(1)
    def delete_ai_history(self):
        """删除AI历史记录"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            history_id = random.randint(1, 100)
            self.client.delete(f"/api/user/{user_id}/history/ai/{history_id}", headers=headers)
        except:
            pass

    @task(1)
    def clear_all_ai_history(self):
        """清空所有AI历史记录"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            self.client.delete(f"/api/user/{user_id}/history/ai", headers=headers)
        except:
            pass

    @task(1)
    def get_image_history(self):
        """获取图片历史记录"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            self.client.get(f"/api/user/{user_id}/history/image", headers=headers)
        except:
            pass

    @task(1)
    def get_image_history_detail(self):
        """获取图片历史记录详情"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            history_id = random.randint(1, 100)
            self.client.get(f"/api/user/{user_id}/history/image/{history_id}", headers=headers)
        except:
            pass

    @task(1)
    def delete_image_history(self):
        """删除图片历史记录"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            history_id = random.randint(1, 100)
            self.client.delete(f"/api/user/{user_id}/history/image/{history_id}", headers=headers)
        except:
            pass

    @task(1)
    def clear_all_image_history(self):
        """清空所有图片历史记录"""
        headers = self.add_auth_header()
        try:
            user_id = random.randint(1, 100)
            self.client.delete(f"/api/user/{user_id}/history/image", headers=headers)
        except:
            pass


class PublicApiUser(HttpUser):
    """
    测试不需要认证的公开接口
    """
    wait_time = between(1, 3)

    # 设置主机地址为远程服务器
    host = "http://ccb.aoinatsu.com/"

    @task(5)
    def test_login(self):
        """测试登录接口"""
        login_payload = {
            "name": "xxxzl114",
            "password": "12345678"
        }
        try:
            response = self.client.post("/api/user/login", json=login_payload)
            if response.status_code == 200:
                print("登录测试成功")
        except:
            pass

    @task(2)
    def test_send_code(self):
        """测试发送验证码接口"""
        payload = {
            "email": f"test{random.randint(1, 1000)}@example.com"
        }
        try:
            self.client.post("/api/user/send-code", json=payload)
        except:
            pass

    @task(1)
    def test_register(self):
        """测试注册接口"""
        payload = {
            "name": f"test_user_{random.randint(1, 1000)}",
            "email": f"test{random.randint(1, 1000)}@example.com",
            "verification_code": "123456",
            "password": "testpassword123"
        }
        try:
            self.client.post("/api/user/register", json=payload)
        except:
            pass

    @task(1)
    def test_reset_password(self):
        """测试重置密码接口"""
        payload = {
            "email": f"test{random.randint(1, 1000)}@example.com",
            "verification_code": "123456",
            "new_password": "newpassword123"
        }
        try:
            self.client.post("/api/user/reset-password", json=payload)
        except:
            pass

    @task(1)
    def test_get_user_info(self):
        """测试获取用户信息接口"""
        try:
            user_id = random.randint(1, 100)
            self.client.get(f"/api/user/{user_id}")
        except:
            pass


class AuthenticatedApiUser(HttpUser):
    """
    测试需要认证的用户接口
    """
    wait_time = between(1, 3)

    token = None

    # 设置主机地址为远程服务器
    host = "http://ccb.aoinatsu.com/"

    def on_start(self):
        """用户开始时的初始化操作"""
        self.login_if_needed()

    def login_if_needed(self):
        """如果需要登录则执行登录操作"""
        login_payload = {
            "name": "xxxzl114",
            "password": "12345678"
        }
        try:
            response = self.client.post("/api/user/login", json=login_payload)
            if response.status_code == 200:
                data = response.json()
                self.token = data.get("token", "")
                print(f"认证用户登录成功")
            else:
                print(f"认证用户登录失败，状态码: {response.status_code}")
        except Exception as e:
            print(f"认证用户登录异常: {e}")
            # 如果登录失败，继续执行其他任务
            pass

    def add_auth_header(self):
        """添加认证头到请求"""
        headers = {}
        if self.token:
            headers['Authorization'] = f'Bearer {self.token}'
        return headers

    @task(1)
    def test_logout(self):
        """测试登出接口"""
        headers = self.add_auth_header()
        try:
            self.client.post("/api/user/logout", headers=headers)
        except:
            pass

    @task(1)
    def test_get_current_user(self):
        """测试获取当前用户信息接口"""
        headers = self.add_auth_header()
        try:
            self.client.get("/api/user/me", headers=headers)
        except:
            pass