"""
Scaffold Web应用自动化测试套件
主执行脚本
"""
import os
import sys
import subprocess
import argparse
from datetime import datetime


def run_tests(test_type="all", browser="chrome", headless=True, output_dir="reports"):
    """
    运行测试
    
    :param test_type: 测试类型 (all, smoke, regression, specific module)
    :param browser: 浏览器类型 (chrome, firefox)
    :param headless: 是否使用无头模式
    :param output_dir: 报告输出目录
    """
    # 创建报告目录
    os.makedirs(output_dir, exist_ok=True)
    
    # 构建pytest命令
    cmd = ["pytest"]
    
    # 根据测试类型添加参数
    if test_type == "smoke":
        cmd.extend(["-m", "smoke"])
    elif test_type == "regression":
        cmd.extend(["-m", "regression"])
    elif test_type in ["authentication", "post", "ai", "history", "search", 
                       "recommendation", "post_action", "browse_history", "other"]:
        cmd.extend(["-m", test_type])
    elif test_type != "all":
        # 如果指定了特定的测试文件或目录
        cmd.append(test_type)
    
    # 添加浏览器配置
    env = os.environ.copy()
    env["BROWSER_NAME"] = browser
    env["HEADLESS"] = str(headless).lower()
    
    # 添加报告相关参数
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    html_report = os.path.join(output_dir, f"test_report_{timestamp}.html")
    junit_report = os.path.join(output_dir, f"junit_report_{timestamp}.xml")

    cmd.extend([
        f"--html={html_report}",
        f"--self-contained-html",
        f"--junit-xml={junit_report}",
        "-v",
        f"--tb=short"
    ])
    
    print(f"正在运行测试: {' '.join(cmd)}")
    print(f"使用浏览器: {browser}, 无头模式: {headless}")
    
    try:
        result = subprocess.run(cmd, env=env, check=True, capture_output=True, text=True)
        print("测试执行完成!")
        print(result.stdout)
        return result.returncode
    except subprocess.CalledProcessError as e:
        print(f"测试执行失败: {e}")
        print("STDOUT:", e.stdout)
        print("STDERR:", e.stderr)
        return e.returncode
    except Exception as e:
        print(f"运行测试时发生错误: {e}")
        return 1


def main():
    parser = argparse.ArgumentParser(description="Scaffold Web应用自动化测试执行器")
    parser.add_argument(
        "--type", 
        choices=["all", "smoke", "regression", "authentication", "post", "ai", 
                "history", "search", "recommendation", "post_action", 
                "browse_history", "other"],
        default="all",
        help="测试类型"
    )
    parser.add_argument(
        "--browser",
        choices=["chrome", "firefox"],
        default="chrome",
        help="浏览器类型"
    )
    parser.add_argument(
        "--headless",
        action="store_true",
        default=True,
        help="使用无头模式运行测试"
    )
    parser.add_argument(
        "--no-headless",
        action="store_false",
        dest="headless",
        help="使用有界面模式运行测试"
    )
    parser.add_argument(
        "--output-dir",
        default="reports",
        help="报告输出目录"
    )
    parser.add_argument(
        "--test-file",
        help="指定要运行的特定测试文件"
    )
    
    args = parser.parse_args()
    
    # 如果指定了特定测试文件，则使用该文件而不是测试类型
    test_target = args.test_file if args.test_file else args.type
    
    exit_code = run_tests(
        test_type=test_target,
        browser=args.browser,
        headless=args.headless,
        output_dir=args.output_dir
    )
    
    sys.exit(exit_code)


if __name__ == "__main__":
    main()