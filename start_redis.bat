@echo off
chcp 65001 >nul
echo ========================================
echo Redis 启动脚本
echo ========================================
echo.

REM 检查是否已安装 Redis
where redis-server >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo [OK] 找到 Redis，正在启动...
    start "Redis Server" redis-server
    echo [OK] Redis 已启动
    echo 请保持此窗口打开，或关闭窗口以停止 Redis
    pause
    exit /b 0
)

REM 检查是否安装了 Docker
where docker >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo [INFO] 检测到 Docker，尝试使用 Docker 启动 Redis...
    docker ps -a | findstr redis >nul 2>&1
    if %ERRORLEVEL% EQU 0 (
        echo [INFO] 发现已存在的 Redis 容器，正在启动...
        docker start redis
    ) else (
        echo [INFO] 创建新的 Redis 容器...
        docker run -d -p 6379:6379 --name redis redis:latest
    )
    echo [OK] Redis 容器已启动
    echo 使用以下命令停止: docker stop redis
    pause
    exit /b 0
)

echo [ERROR] 未找到 Redis 或 Docker
echo.
echo 请选择以下方式之一安装 Redis:
echo.
echo 方式 1: 下载 Redis for Windows
echo   https://github.com/tporadowski/redis/releases
echo   下载后解压，运行 redis-server.exe
echo.
echo 方式 2: 使用 Docker (推荐)
echo   1. 安装 Docker Desktop: https://www.docker.com/products/docker-desktop
echo   2. 运行: docker run -d -p 6379:6379 --name redis redis:latest
echo.
echo 方式 3: 使用 WSL
echo   1. 安装 WSL: wsl --install
echo   2. 在 WSL 中: sudo apt-get install redis-server
echo   3. 启动: sudo service redis-server start
echo.
pause

