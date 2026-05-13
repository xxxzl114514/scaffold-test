# Scaffold Web应用自动化测试套件

这是一个为Scaffold Web应用创建的完整Selenium自动化测试套件，覆盖了您提供的所有测试用例。

## 项目结构

```
test_scaffold/
├── config/                 # 配置文件
│   ├── __init__.py
│   ├── config.py          # 测试配置
│   └── test_config.ini    # 环境配置文件
├── helpers/               # 辅助类
│   ├── __init__.py
│   ├── base_page.py       # 页面基础类
│   └── browser_helper.py  # 浏览器辅助类
├── pages/                 # 页面对象类
│   ├── __init__.py
│   ├── home_page.py       # 首页
│   ├── login_page.py      # 登录页
│   ├── register_page.py   # 注册页
│   ├── ...                # 其他页面
├── tests/                 # 测试用例
│   ├── __init__.py
│   ├── test_base.py       # 测试基类
│   ├── test_authentication.py  # 用户认证测试
│   ├── test_create_post.py     # 发布帖子测试
│   ├── ...                     # 其他测试模块
├── reports/               # 测试报告输出目录
├── pytest.ini             # pytest配置文件
├── run_tests.py           # 测试执行脚本
├── __init__.py
└── README.md              # 本文件
```

## 功能覆盖

测试套件覆盖了以下功能模块：

1. **用户认证模块** (AUTH01-AUTH19)
   - 用户注册
   - 用户登录
   - 密码重置
   - 个人资料管理

2. **发布交流帖模块** (POST01-POST13)
   - 帖子发布
   - 文件上传验证
   - 标签验证

3. **提示词工作台模块** (WB01-WB06)
   - AI提示词优化
   - 进度指示

4. **生成历史模块** (HIS01-HIS05)
   - 提示词优化历史
   - 历史记录管理

5. **AI生图模块** (GEN01-GEN05)
   - AI图像生成
   - 参数设置

6. **生图历史模块** (GENHIS01-GENHIS05)
   - 生成图像历史
   - 历史记录管理

7. **搜索功能模块** (SEARCH01-SEARCH06)
   - 搜索功能
   - 搜索结果处理

8. **帖子推荐模块** (RECOM01-RECOM06)
   - 个性化推荐
   - 热门和最新帖子

9. **帖子操作模块** (POSTACT01-POSTACT16)
   - 点赞、收藏、评论
   - 帖子编辑和删除

10. **浏览记录模块** (READHIS01-READHIS04)
    - 浏览历史管理

11. **其他功能模块** (OTHER01-OTHER10)
    - 各种其他功能

## 环境准备

### 1. 安装Python依赖
```bash
pip install selenium webdriver-manager pytest pytest-html requests
```

### 2. 确保已安装Chrome浏览器
测试套件默认使用Chrome浏览器，需要安装ChromeDriverManager自动管理驱动程序。

## 运行测试

### 1. 运行所有测试
```bash
python run_tests.py
```

### 2. 运行特定类型的测试
```bash
# 运行特定模块测试（通过关键字过滤）
python run_tests.py --test-file "tests/test_authentication.py"
python run_tests.py --test-file "tests/test_create_post.py"
python run_tests.py --test-file "tests/test_prompt_workbench.py"
# ... 等等

# 或使用pytest直接运行
python -m pytest tests/test_authentication.py -v
python -m pytest tests/ -k "AUTH" -v  # 运行包含AUTH的测试
python -m pytest tests/ -k "POST" -v  # 运行包含POST的测试
```

### 3. 运行单个测试用例
```bash
# 运行单个测试方法
python -m pytest tests/test_authentication.py::TestAuthentication::test_AUTH08_login_success -v
```

### 4. 使用不同浏览器
```bash
# 使用Firefox浏览器
python run_tests.py --browser firefox

# 使用Chrome浏览器（默认）
python run_tests.py --browser chrome
```

### 5. 有界面模式运行
```bash
# 默认是无头模式，使用--no-headless参数可以有界面运行
python run_tests.py --no-headless
```

### 6. 运行特定测试文件
```bash
python run_tests.py --test-file tests/test_authentication.py
```

## 配置选项

可以通过环境变量自定义配置：

- `BASE_URL`: 应用的基础URL (默认: http://ccb.aoinatsu.com)
- `BROWSER_NAME`: 浏览器名称 (默认: chrome)
- `HEADLESS`: 是否使用无头模式 (默认: true)
- `DEFAULT_TIMEOUT`: 默认超时时间 (默认: 10秒)

## 测试报告

测试执行后会生成以下报告：

1. **HTML报告**: `reports/test_report_YYYYMMDD_HHMMSS.html`
2. **JUnit XML报告**: `reports/junit_report_YYYYMMDD_HHMMSS.xml`

## 注意事项

1. **应用服务**: 此测试套件针对部署在服务器上的Scaffold应用进行测试
   - 应用访问地址: http://ccb.aoinatsu.com
   - 无需本地启动服务

2. **测试数据**: 部分测试用例需要预设的测试账户，请确保数据库中有适当的测试数据

3. **验证码测试**: 某些涉及验证码的测试用例可能需要特殊环境设置，已在代码中标记为跳过

4. **页面元素定位**: 测试中使用的元素定位器是通用的，实际使用时可能需要根据应用的具体HTML结构进行调整

5. **异步操作**: 涉及AI生成的测试可能需要较长的等待时间，已设置适当的等待时间

## 扩展测试

如果需要添加新的测试用例，请：

1. 在相应的页面对象类中添加新的定位器和方法
2. 在对应的测试文件中添加新的测试方法
3. 遵循现有的代码结构和命名约定