# Redis 安装和启动指南

## 问题
错误信息：`Error 10061 connecting to localhost:6379. 由于目标计算机积极拒绝，无法连接。`

这表示 Redis 服务未运行。

## 解决方案

### Windows 用户

#### 方式 1: 使用 Docker (推荐，最简单)

1. **安装 Docker Desktop**
   - 下载：https://www.docker.com/products/docker-desktop
   - 安装并启动 Docker Desktop

2. **启动 Redis 容器**
   ```powershell
   docker run -d -p 6379:6379 --name redis redis:latest
   ```

3. **验证 Redis 运行**
   ```powershell
   docker ps
   ```
   应该能看到 redis 容器在运行

4. **停止 Redis (需要时)**
   ```powershell
   docker stop redis
   ```

5. **重新启动 Redis (下次使用时)**
   ```powershell
   docker start redis
   ```

#### 方式 2: 下载 Redis for Windows

1. **下载 Redis**
   - 推荐：https://github.com/tporadowski/redis/releases
   - 下载最新版本的 `Redis-x64-*.zip`

2. **解压并运行**
   ```powershell
   # 解压到某个目录，例如 C:\redis
   # 然后运行
   C:\redis\redis-server.exe
   ```

3. **或添加到 PATH**
   - 将 Redis 目录添加到系统 PATH
   - 然后可以直接运行：`redis-server`

#### 方式 3: 使用 WSL (Windows Subsystem for Linux)

1. **安装 WSL**
   ```powershell
   wsl --install
   ```

2. **在 WSL 中安装 Redis**
   ```bash
   sudo apt-get update
   sudo apt-get install redis-server
   ```

3. **启动 Redis**
   ```bash
   sudo service redis-server start
   ```

4. **设置开机自启**
   ```bash
   sudo systemctl enable redis-server
   ```

### Linux/Mac 用户

```bash
# 安装 Redis
sudo apt-get install redis-server  # Ubuntu/Debian
# 或
brew install redis  # Mac

# 启动 Redis
sudo systemctl start redis  # Linux
# 或
redis-server  # Mac/Linux (前台运行)
# 或
brew services start redis  # Mac (后台服务)

# 设置开机自启
sudo systemctl enable redis  # Linux
```

## 验证 Redis 是否运行

### 方法 1: 使用检查脚本
```powershell
py check_redis.py
```

### 方法 2: 使用 redis-cli
```powershell
redis-cli ping
```
如果返回 `PONG`，说明 Redis 正在运行。

### 方法 3: 使用 telnet
```powershell
telnet localhost 6379
```
如果能连接，说明 Redis 正在运行。

## 快速启动脚本

Windows 用户可以使用提供的批处理脚本：
```powershell
start_redis.bat
```

## 常见问题

### Q: Docker 容器启动失败
A: 确保 Docker Desktop 正在运行，并且端口 6379 未被占用。

### Q: 端口 6379 已被占用
A: 可以修改 Redis 端口，或停止占用该端口的程序。

### Q: Redis 启动后立即退出
A: 检查日志文件，通常是因为配置文件问题或权限问题。

## 下一步

Redis 启动后，继续启动项目：

1. **启动 FastAPI 后端**
   ```powershell
   py run.py
   ```

2. **启动 Celery Worker**
   ```powershell
   celery -A app.celery_app worker --loglevel=info --pool=eventlet
   ```

3. **启动前端** (可选)
   ```powershell
   cd frontend
   npm run dev
   ```

