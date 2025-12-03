"""
数据库初始化脚本
用于创建数据库表结构
"""
from app.database import engine, Base
from app.models import (
    Project, APITestCase, APITestSuite, APITestSuiteCase,
    UITestCase, PerformanceTest, TestReport
)
from config import settings

def init_database():
    """初始化数据库，创建所有表"""
    print(f"正在连接到数据库: {settings.DATABASE_URL.split('@')[1] if '@' in settings.DATABASE_URL else '未知'}")
    print("正在创建数据库表...")
    
    try:
        # 创建所有表
        Base.metadata.create_all(bind=engine)
        print("✓ 数据库表创建成功！")
        print("\n已创建的表：")
        print("  - projects")
        print("  - api_test_cases")
        print("  - api_test_suites")
        print("  - api_test_suite_cases")
        print("  - ui_test_cases")
        print("  - performance_tests")
        print("  - test_reports")
    except Exception as e:
        print(f"✗ 创建数据库表时出错: {e}")
        print("\n请检查：")
        print("  1. SQL Server 服务是否已启动")
        print("  2. 数据库 'test_platform' 是否已创建")
        print("  3. 用户名和密码是否正确")
        print("  4. SQL Server 是否允许 TCP/IP 连接")
        raise

if __name__ == "__main__":
    init_database()

