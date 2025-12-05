@echo off
chcp 65001 > nul
title Windows Optimizer v3.2.3 - Installer & Launcher

:: 配置Python脚本名称
set "SCRIPT_NAME=jif_windows_optimizer_v3.2.3.py"

:: 检查Python是否安装
echo [INFO] Checking Python installation...
python --version > nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python未安装或未添加到PATH！
    echo 请先安装Python，并在安装时勾选"Add Python to PATH"。
    pause
    exit /b 1
)

:: 检查pip是否可用
echo [INFO] 检查pip...
pip --version > nul 2>&1
if errorlevel 1 (
    echo [ERROR] pip不可用！
    pause
    exit /b 1
)

:: 安装/升级psutil库
echo [INFO] 安装/升级psutil库...
pip install --upgrade psutil

:: 检查安装是否成功
pip show psutil > nul 2>&1
if errorlevel 1 (
    echo [ERROR] psutil安装失败！
    pause
    exit /b 1
)

echo [SUCCESS] psutil安装成功！

:: 检查脚本是否存在
if not exist "%SCRIPT_NAME%" (
    echo [ERROR] %SCRIPT_NAME% 未在当前目录找到！
    pause
    exit /b 1
)

:: 以管理员身份启动Python脚本
echo [INFO] 以管理员身份启动Windows优化工具...
powershell -Command "Start-Process python -ArgumentList '%SCRIPT_NAME%' -Verb RunAs"

echo [INFO] Windows优化工具已启动！
exit /b 0