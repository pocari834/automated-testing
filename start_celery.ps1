# 启动 Celery Worker 脚本
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "启动 Celery Worker" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# 检查虚拟环境
if (-not (Test-Path ".venv\Scripts\Activate.ps1")) {
    Write-Host "[ERROR] 未找到虚拟环境" -ForegroundColor Red
    Write-Host "请先创建虚拟环境: py -m venv .venv" -ForegroundColor Yellow
    pause
    exit 1
}

# 激活虚拟环境
Write-Host "[INFO] 激活虚拟环境..." -ForegroundColor Green
& .venv\Scripts\Activate.ps1

# 检查 Redis
Write-Host "[INFO] 检查 Redis 连接..." -ForegroundColor Green
$redisCheck = & python check_redis.py 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "[WARNING] Redis 可能未运行" -ForegroundColor Yellow
    Write-Host "建议先启动 Redis，然后重新运行此脚本" -ForegroundColor Yellow
    Write-Host ""
    $continue = Read-Host "是否继续启动 Celery Worker? (y/n)"
    if ($continue -ne "y" -and $continue -ne "Y") {
        exit 1
    }
}

# 启动 Celery Worker
Write-Host ""
Write-Host "[INFO] 正在启动 Celery Worker..." -ForegroundColor Green
Write-Host "按 Ctrl+C 停止 Worker" -ForegroundColor Yellow
Write-Host ""

try {
    python celery_worker.py
} catch {
    Write-Host "[ERROR] 启动失败: $_" -ForegroundColor Red
    pause
    exit 1
}

