# Scaffold 测试项目

Scaffold AI 绘画交流平台的自动化测试与性能测试套件。

## 内容

- **`test_scaffold/`** — Selenium + pytest UI 自动化测试
  - Page Object Model 设计模式
  - 覆盖用户认证、帖子管理、AI 工坊、搜索、互动等全部功能模块
- **`comprehensive_locustfile.py`** — Locust 性能测试脚本
  - 模拟多用户并发场景（已认证用户、匿名用户）

## 快速运行

```bash
# UI 测试
cd test_scaffold
pip install -r requirements.txt
python run_tests.py

# 性能测试
locust -f comprehensive_locustfile.py
```

## 测试覆盖

| 模块 | 用例数 | 描述 |
|------|--------|------|
| 用户认证 | 19 | 注册/登录/登出/密码重置/权限控制 |
| 帖子管理 | 13 | 发布/编辑/删除/文件上传 |
| AI 提示词工坊 | 6 | 提示词优化 |
| AI 文生图 | 5 | 图片生成及限流 |
| 搜索 | 6 | 关键词/标签搜索 |
| 推荐 | 6 | 推荐/最热/最新 |
| 帖子互动 | 16 | 点赞/收藏/评论 |
| 浏览记录 | 4 | 浏览历史管理 |
| 历史记录 | 10 | AI 生成/优化历史 |
| 其他功能 | 10 | 杂项功能验证 |

> 被测系统：`http://ccb.aoinatsu.com`
