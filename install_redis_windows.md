# Windows 安装 Redis 指南

## 方法 1: 下载 Redis for Windows (推荐)

### 步骤 1: 下载 Redis

访问以下链接下载 Redis for Windows：

**推荐版本（最新稳定版）:**
- https://github.com/tporadowski/redis/releases
- 下载 `Redis-x64-5.0.14.1.zip` 或最新版本

**备用版本:**
- https://github.com/microsoftarchive/redis/releases
- 下载 `Redis-x64-3.0.504.zip` 或最新版本

### 步骤 2: 解压 Redis

1. 下载后解压到某个目录，例如：
   ```
   C:\redis
   ```

2. 解压后的目录结构应该包含：
   - `redis-server.exe` - Redis 服务器
   - `redis-cli.exe` - Redis 客户端
   - `redis.conf` - 配置文件

### 步骤 3: 启动 Redis

**方式 A: 直接运行（前台运行）**
```powershell
# 进入 Redis 目录
cd C:\redis

# 启动 Redis 服务器
.\redis-server.exe
```

**方式 B: 后台运行（推荐）**
```powershell
# 进入 Redis 目录
cd C:\redis

# 启动 Redis 服务器（后台运行）
Start-Process -FilePath ".\redis-server.exe" -WindowStyle Hidden
```

**方式 C: 添加到系统服务（开机自启）**
1. 以管理员身份运行 PowerShell
2. 使用 NSSM (Non-Sucking Service Manager) 将 Redis 安装为服务
   - 下载 NSSM: https://nssm.cc/download
   - 安装服务：
     ```powershell
     nssm install Redis "C:\redis\redis-server.exe"
     nssm start Redis
     ```

### 步骤 4: 验证 Redis 运行

打开新的 PowerShell 窗口：

```powershell
# 进入 Redis 目录
cd C:\redis

# 测试连接
.\redis-cli.exe ping
```

如果返回 `PONG`，说明 Redis 正在运行。

或者运行项目提供的检查脚本：
```powershell
py check_redis.py
```

## 方法 2: 使用 Chocolatey 安装（如果已安装 Chocolatey）

```powershell
# 以管理员身份运行 PowerShell
choco install redis-64 -y
```

安装后，Redis 会自动作为服务启动。

## 方法 3: 使用 WSL (Windows Subsystem for Linux)

### 步骤 1: 安装 WSL

```powershell
# 以管理员身份运行 PowerShell
wsl --install
```

重启计算机后，WSL 会自动完成安装。

### 步骤 2: 在 WSL 中安装 Redis

```bash
# 进入 WSL
wsl

# 更新包列表
sudo apt-get update

# 安装 Redis
sudo apt-get install redis-server -y

# 启动 Redis
sudo service redis-server start

# 设置开机自启
sudo systemctl enable redis-server
```

### 步骤 3: 验证

```bash
# 在 WSL 中测试
redis-cli ping
```

## 快速启动脚本

如果已经解压了 Redis 到 `C:\redis`，可以使用以下 PowerShell 脚本：

```powershell
# 创建 start_redis_simple.ps1
$redisPath = "C:\redis\redis-server.exe"
if (Test-Path $redisPath) {
    Start-Process -FilePath $redisPath -WindowStyle Hidden
    Write-Host "[OK] Redis 已启动"
    Start-Sleep -Seconds 2
    py check_redis.py
} else {
    Write-Host "[ERROR] 未找到 Redis: $redisPath"
    Write-Host "请先下载并解压 Redis 到 C:\redis"
}
```

## 常见问题

### Q: 端口 6379 已被占用
A: 可以修改 Redis 端口：
1. 编辑 `redis.conf` 文件
2. 找到 `port 6379`，改为其他端口，如 `port 6380`
3. 启动时指定配置文件：`redis-server.exe redis.conf`
4. 同时需要修改项目的 `.env` 文件中的 Redis 端口

### Q: Redis 启动后立即退出
A: 检查：
1. 是否有错误日志
2. 端口是否被占用
3. 配置文件是否有语法错误

### Q: 如何停止 Redis
A: 
- 如果前台运行：按 `Ctrl+C`
- 如果后台运行：使用任务管理器结束进程，或运行：
  ```powershell
  Get-Process redis-server | Stop-Process
  ```

## 下一步

Redis 启动后，继续启动项目：

1. **验证 Redis 运行**
   ```powershell
   py check_redis.py
   ```

2. **启动 FastAPI 后端**
   ```powershell
   py run.py
   ```

3. **启动 Celery Worker**
   ```powershell
   celery -A app.celery_app worker --loglevel=info --pool=eventlet
   ```

