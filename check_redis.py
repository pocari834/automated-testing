"""
检查 Redis 服务是否运行
"""
import socket
import sys

def check_redis(host='localhost', port=6379):
    """检查 Redis 是否可连接"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(2)
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except Exception as e:
        print(f"检查 Redis 连接时出错: {e}")
        return False

if __name__ == "__main__":
    print("正在检查 Redis 服务...")
    if check_redis():
        print("[OK] Redis 服务正在运行 (localhost:6379)")
        sys.exit(0)
    else:
        print("[ERROR] Redis 服务未运行 (localhost:6379)")
        print("\n请按照以下步骤启动 Redis:")
        print("\n【Windows 用户】")
        print("1. 如果已安装 Redis for Windows:")
        print("   - 找到 redis-server.exe 并运行")
        print("   - 或在命令行运行: redis-server")
        print("\n2. 如果使用 WSL (Windows Subsystem for Linux):")
        print("   wsl")
        print("   sudo service redis-server start")
        print("\n3. 如果使用 Docker:")
        print("   docker run -d -p 6379:6379 --name redis redis:latest")
        print("\n4. 下载 Redis for Windows:")
        print("   https://github.com/microsoftarchive/redis/releases")
        print("   或")
        print("   https://github.com/tporadowski/redis/releases")
        print("\n【Linux/Mac 用户】")
        print("   sudo systemctl start redis")
        print("   或")
        print("   redis-server")
        sys.exit(1)

