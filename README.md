# Scaffold - AI 绘画交流平台

同济大学《软件工程》课程项目（2025-2026 秋季学期）—— 一个基于 AI 的绘画创作与分享社区。

## 技术栈

| 层级 | 技术 |
|------|------|
| **前端** | Vue 3 + TypeScript + Vite 7 + Element Plus + Tailwind CSS |
| **后端** | Python 3 + Flask + SQLAlchemy + MySQL + Redis + Celery |
| **AI 集成** | 阿里云 DashScope（提示词优化 / 文生图） |
| **CI/CD** | GitLab CI |

## 功能模块

- **用户系统** — 注册、登录、密码重置、个人信息管理
- **帖子管理** — 发布、编辑、删除，支持图片上传和标签
- **AI 提示词工坊** — 利用 AI 优化和增强提示词
- **AI 文生图** — 自定义风格、尺寸、质量生成图片
- **社区互动** — 点赞、收藏、评论、分享
- **发现与搜索** — 推荐、最热、最新帖子，关键词/标签搜索
- **历史记录** — 浏览历史、AI 生成历史、优化历史

## 项目结构

```
Scaffold/               # 主应用（前端 + 后端）
├── backend/            # Flask API 服务
├── frontend/           # Vue 3 前端
└── ...

test_scaffold/          # Selenium 自动化 UI 测试套件
├── pages/              # Page Object Model
├── tests/              # pytest 测试用例
└── ...

comprehensive_locustfile.py  # Locust 性能测试脚本
```

## 快速开始

### 后端

```bash
cd Scaffold/backend
pip install -r requirements.txt
python app.py
```

### 前端

```bash
cd Scaffold/frontend
pnpm install
pnpm dev
```

## 测试

```bash
# UI 自动化测试
cd test_scaffold
python run_tests.py

# 性能测试
locust -f comprehensive_locustfile.py
```

## 部署

项目通过 GitLab CI 自动构建并部署至 `http://ccb.aoinatsu.com`。
