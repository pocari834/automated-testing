"""
创建示例测试报告，用于查看前端显示效果
"""
import sys
from datetime import datetime, timedelta
from app.database import SessionLocal
from app import models

def create_sample_reports():
    """创建三个示例 UI 测试报告"""
    db = SessionLocal()
    
    try:
        # 获取第一个项目（如果存在）
        project = db.query(models.Project).filter(models.Project.is_deleted == False).first()
        if not project:
            print("[ERROR] 没有找到项目，请先创建一个项目")
            return
        
        print(f"[INFO] 使用项目: {project.name} (ID: {project.id})")
        
        # 清理旧的示例报告（可选）
        # db.query(models.TestReport).filter(models.TestReport.name.like("示例报告%")).delete()
        # db.commit()
        
        # 报告1: 成功的测试报告（有步骤截图）
        report1 = models.TestReport(
            project_id=project.id,
            name="示例报告1: 成功测试（带步骤截图）",
            type="ui",
            task_id="sample-task-1",
            result_data={
                "success": True,
                "duration": 45.5,
                "screenshot_path": "./uploads/screenshots/case_1/step_999_测试完成.png",
                "error_log": None,
                "steps": [
                    {
                        "step_index": 0,
                        "step_name": "访问起始网址",
                        "step_type": "访问网址",
                        "success": True,
                        "screenshot_path": "./uploads/screenshots/case_1/step_0_访问起始网址.png",
                        "comment": "已访问: https://example.com",
                        "error": None,
                        "timestamp": (datetime.now() - timedelta(seconds=45)).timestamp()
                    },
                    {
                        "step_index": 1,
                        "step_name": "点击元素",
                        "step_type": "点击元素",
                        "success": True,
                        "screenshot_path": "./uploads/screenshots/case_1/step_1_点击元素.png",
                        "comment": "已点击: button#submit",
                        "error": None,
                        "timestamp": (datetime.now() - timedelta(seconds=35)).timestamp()
                    },
                    {
                        "step_index": 2,
                        "step_name": "输入文本",
                        "step_type": "输入文本",
                        "success": True,
                        "screenshot_path": "./uploads/screenshots/case_1/step_2_输入文本.png",
                        "comment": "在 input#username 中输入: testuser",
                        "error": None,
                        "timestamp": (datetime.now() - timedelta(seconds=25)).timestamp()
                    },
                    {
                        "step_index": 3,
                        "step_name": "断言标题",
                        "step_type": "断言标题",
                        "success": True,
                        "screenshot_path": "./uploads/screenshots/case_1/step_3_断言标题.png",
                        "comment": "标题验证通过: Welcome Page",
                        "error": None,
                        "timestamp": (datetime.now() - timedelta(seconds=15)).timestamp()
                    },
                    {
                        "step_index": 999,
                        "step_name": "测试完成",
                        "step_type": "测试完成",
                        "success": True,
                        "screenshot_path": "./uploads/screenshots/case_1/step_999_测试完成.png",
                        "comment": "所有步骤执行完成",
                        "error": None,
                        "timestamp": datetime.now().timestamp()
                    }
                ]
            },
            pass_rate=100.0,
            start_time=datetime.now() - timedelta(seconds=45),
            duration=45.5
        )
        db.add(report1)
        print("[OK] 创建报告1: 成功测试（5个步骤）")
        
        # 报告2: 失败的测试报告（有步骤截图和错误）
        report2 = models.TestReport(
            project_id=project.id,
            name="示例报告2: 失败测试（步骤3失败）",
            type="ui",
            task_id="sample-task-2",
            result_data={
                "success": False,
                "duration": 28.3,
                "screenshot_path": "./uploads/screenshots/case_2/step_3_断言标题.png",
                "error_log": "AssertionError: 标题不匹配，期望: Welcome Page, 实际: Error Page",
                "steps": [
                    {
                        "step_index": 0,
                        "step_name": "访问起始网址",
                        "step_type": "访问网址",
                        "success": True,
                        "screenshot_path": "./uploads/screenshots/case_2/step_0_访问起始网址.png",
                        "comment": "已访问: https://example.com",
                        "error": None,
                        "timestamp": (datetime.now() - timedelta(seconds=28)).timestamp()
                    },
                    {
                        "step_index": 1,
                        "step_name": "点击元素",
                        "step_type": "点击元素",
                        "success": True,
                        "screenshot_path": "./uploads/screenshots/case_2/step_1_点击元素.png",
                        "comment": "已点击: button#submit",
                        "error": None,
                        "timestamp": (datetime.now() - timedelta(seconds=20)).timestamp()
                    },
                    {
                        "step_index": 2,
                        "step_name": "输入文本",
                        "step_type": "输入文本",
                        "success": True,
                        "screenshot_path": "./uploads/screenshots/case_2/step_2_输入文本.png",
                        "comment": "在 input#username 中输入: testuser",
                        "error": None,
                        "timestamp": (datetime.now() - timedelta(seconds=12)).timestamp()
                    },
                    {
                        "step_index": 3,
                        "step_name": "断言标题",
                        "step_type": "断言标题",
                        "success": False,
                        "screenshot_path": "./uploads/screenshots/case_2/step_3_断言标题.png",
                        "comment": "标题验证失败",
                        "error": "AssertionError: 标题不匹配，期望: Welcome Page, 实际: Error Page",
                        "timestamp": (datetime.now() - timedelta(seconds=5)).timestamp()
                    }
                ]
            },
            pass_rate=0.0,
            start_time=datetime.now() - timedelta(seconds=28),
            duration=28.3
        )
        db.add(report2)
        print("[OK] 创建报告2: 失败测试（步骤3失败）")
        
        # 报告3: 长时间运行的测试报告（更多步骤）
        report3 = models.TestReport(
            project_id=project.id,
            name="示例报告3: 多步骤测试（10个步骤）",
            type="ui",
            task_id="sample-task-3",
            result_data={
                "success": True,
                "duration": 120.8,
                "screenshot_path": "./uploads/screenshots/case_3/step_999_测试完成.png",
                "error_log": None,
                "steps": [
                    {
                        "step_index": i,
                        "step_name": f"步骤 {i+1}",
                        "step_type": ["访问网址", "点击元素", "输入文本", "等待元素", "截图"][i % 5],
                        "success": True,
                        "screenshot_path": f"./uploads/screenshots/case_3/step_{i}_步骤_{i+1}.png",
                        "comment": f"执行了步骤 {i+1} 的操作",
                        "error": None,
                        "timestamp": (datetime.now() - timedelta(seconds=120-i*10)).timestamp()
                    }
                    for i in range(10)
                ] + [
                    {
                        "step_index": 999,
                        "step_name": "测试完成",
                        "step_type": "测试完成",
                        "success": True,
                        "screenshot_path": "./uploads/screenshots/case_3/step_999_测试完成.png",
                        "comment": "所有步骤执行完成",
                        "error": None,
                        "timestamp": datetime.now().timestamp()
                    }
                ]
            },
            pass_rate=100.0,
            start_time=datetime.now() - timedelta(seconds=120),
            duration=120.8
        )
        db.add(report3)
        print("[OK] 创建报告3: 多步骤测试（10个步骤）")
        
        db.commit()
        print("\n[SUCCESS] 已创建 3 个示例测试报告！")
        print("\n现在可以在前端'测试报告'页面查看这些报告了。")
        
    except Exception as e:
        db.rollback()
        print(f"[ERROR] 创建报告失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    finally:
        db.close()

if __name__ == "__main__":
    print("=" * 50)
    print("创建示例测试报告")
    print("=" * 50)
    print()
    create_sample_reports()

