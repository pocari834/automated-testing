# 快速修复：测试执行缓慢或进度条不动

## 问题诊断

如果测试执行很慢或进度条不动，通常是因为：

### 1. Celery Worker 未运行

**检查方法：**
```powershell
py check_celery.py
```

**解决方法：**
启动 Celery Worker（新开一个终端窗口）：
```powershell
# 激活虚拟环境
.venv\Scripts\Activate.ps1

# 启动 Celery Worker
celery -A app.celery_app worker --loglevel=info --pool=eventlet
```

### 2. Redis 未运行

**检查方法：**
```powershell
py check_redis.py
```

**解决方法：**
启动 Redis（参考 `REDIS_SETUP.md`）

### 3. 任务卡在 PENDING 状态

如果任务状态一直是 `PENDING`，说明：
- Celery Worker 没有接收到任务
- 或者任务在队列中等待

**解决方法：**
1. 确保 Redis 正在运行
2. 确保 Celery Worker 正在运行
3. 检查 Celery Worker 的日志，看是否有错误

## 完整启动流程

### 终端 1: Redis
```powershell
# 如果使用 Docker
docker start redis

# 或直接运行 Redis
C:\redis\redis-server.exe
```

### 终端 2: FastAPI 后端
```powershell
.venv\Scripts\Activate.ps1
py run.py
```

### 终端 3: Celery Worker（重要！）
```powershell
.venv\Scripts\Activate.ps1
celery -A app.celery_app worker --loglevel=info --pool=eventlet
```

### 终端 4: 前端（可选）
```powershell
cd frontend
npm run dev
```

## 验证所有服务

运行检查脚本：
```powershell
# 检查 Redis
py check_redis.py

# 检查 Celery
py check_celery.py
```

两个都显示 `[OK]` 才能正常执行测试。

## 常见错误

### 错误：任务一直 PENDING
- **原因**：Celery Worker 未运行
- **解决**：启动 Celery Worker

### 错误：Connection refused (Redis)
- **原因**：Redis 未运行
- **解决**：启动 Redis

### 错误：进度条不动
- **原因**：任务可能卡住或 Worker 未处理
- **解决**：
  1. 检查 Celery Worker 日志
  2. 重启 Celery Worker
  3. 检查测试脚本是否有问题

