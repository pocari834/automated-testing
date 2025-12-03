"""
检查 Celery Worker 是否运行
注意：需要在虚拟环境中运行，且已安装 celery
"""
import sys
import os

# 检查是否在虚拟环境中
if not hasattr(sys, 'real_prefix') and not (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
    print("[WARNING] 建议在虚拟环境中运行此脚本")
    print("激活虚拟环境: .venv\\Scripts\\Activate.ps1")

try:
    from app.celery_app import celery_app
    
    def check_celery():
        """检查 Celery 连接和 Worker 状态"""
        try:
            # 检查 broker 连接
            inspect = celery_app.control.inspect()
            active_workers = inspect.active()
            
            if active_workers:
                print("[OK] Celery Worker 正在运行")
                print(f"活跃的 Worker 数量: {len(active_workers)}")
                for worker_name in active_workers.keys():
                    print(f"  - {worker_name}")
                return True
            else:
                print("[ERROR] 没有检测到活跃的 Celery Worker")
                print("\n请启动 Celery Worker:")
                print("  celery -A app.celery_app worker --loglevel=info --pool=eventlet")
                return False
        except Exception as e:
            print(f"[ERROR] 无法连接到 Celery Broker: {e}")
            print("\n可能的原因:")
            print("1. Redis 未运行 - 请先启动 Redis (运行: py check_redis.py)")
            print("2. Celery Worker 未运行 - 请启动 Worker")
            print("3. Redis 连接配置错误 - 检查 config.py 中的 REDIS_URL")
            return False
    
    if __name__ == "__main__":
        print("正在检查 Celery Worker 状态...")
        print("=" * 50)
        if check_celery():
            sys.exit(0)
        else:
            sys.exit(1)
            
except ImportError as e:
    print("[ERROR] 无法导入 celery 模块")
    print(f"错误: {e}")
    print("\n请确保:")
    print("1. 已激活虚拟环境: .venv\\Scripts\\Activate.ps1")
    print("2. 已安装依赖: pip install -r requirements.txt")
    sys.exit(1)
except Exception as e:
    print(f"[ERROR] 检查过程中出错: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

