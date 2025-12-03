@echo off
chcp 65001 >nul
echo ========================================
echo 启动 Celery Worker
echo ========================================
echo.

REM 检查虚拟环境
if not exist ".venv\Scripts\Activate.ps1" (
    echo [ERROR] 未找到虚拟环境
    echo 请先创建虚拟环境: py -m venv .venv
    pause
    exit /b 1
)

REM 激活虚拟环境并启动 Celery
echo [INFO] 正在启动 Celery Worker...
echo.

REM 使用 PowerShell 启动（因为需要激活虚拟环境）
powershell -Command "& {. .venv\Scripts\Activate.ps1; python celery_worker.py}"

pause

