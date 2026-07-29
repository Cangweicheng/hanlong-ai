@echo off
chcp 65001 >nul
echo 启动老狗AI客服系统...
call venv\Scripts\activate.bat
python server.py
pause
