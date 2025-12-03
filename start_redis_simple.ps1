# Redis 简单启动脚本
# 使用方法: 先下载并解压 Redis 到 C:\redis，然后运行此脚本

$redisPath = "C:\redis\redis-server.exe"

Write-Host "========================================"
Write-Host "Redis 启动脚本"
Write-Host "========================================"
Write-Host ""

# 检查 Redis 是否已安装
if (-not (Test-Path $redisPath)) {
    Write-Host "[ERROR] 未找到 Redis: $redisPath" -ForegroundColor Red
    Write-Host ""
    Write-Host "请先下载并解压 Redis:"
    Write-Host "1. 访问: https://github.com/tporadowski/redis/releases"
    Write-Host "2. 下载 Redis-x64-*.zip"
    Write-Host "3. 解压到 C:\redis"
    Write-Host ""
    Write-Host "或者修改此脚本中的 `$redisPath` 变量指向您的 Redis 安装路径"
    Write-Host ""
    pause
    exit 1
}

# 检查 Redis 是否已在运行
$redisRunning = Get-Process -Name "redis-server" -ErrorAction SilentlyContinue
if ($redisRunning) {
    Write-Host "[INFO] Redis 已在运行 (PID: $($redisRunning.Id))" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "验证连接..."
    py check_redis.py
    pause
    exit 0
}

# 启动 Redis
Write-Host "[INFO] 正在启动 Redis..." -ForegroundColor Green
try {
    Start-Process -FilePath $redisPath -WindowStyle Hidden
    Start-Sleep -Seconds 2
    
    # 验证是否启动成功
    $redisProcess = Get-Process -Name "redis-server" -ErrorAction SilentlyContinue
    if ($redisProcess) {
        Write-Host "[OK] Redis 已启动 (PID: $($redisProcess.Id))" -ForegroundColor Green
        Write-Host ""
        Write-Host "验证连接..."
        py check_redis.py
    } else {
        Write-Host "[ERROR] Redis 启动失败" -ForegroundColor Red
        Write-Host "请检查 Redis 日志或手动运行: $redisPath"
    }
} catch {
    Write-Host "[ERROR] 启动 Redis 时出错: $_" -ForegroundColor Red
}

Write-Host ""
Write-Host "提示: Redis 正在后台运行"
Write-Host "停止 Redis: Get-Process redis-server | Stop-Process"
Write-Host ""
pause

