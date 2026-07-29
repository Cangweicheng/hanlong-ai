@echo off
chcp 65001 >nul
echo ========================================
echo   老狗AI · 智能客服 一键安装脚本
echo ========================================
echo.

echo [1/5] 检查Python环境...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ 未检测到Python，请先安装Python 3.10+
    echo 下载地址: https://www.python.org/downloads/
    echo 安装时勾选"Add Python to PATH"
    pause
    exit /b 1
)
echo ✅ Python已安装

echo [2/5] 创建虚拟环境...
if not exist "venv" (
    python -m venv venv
)
call venv\Scripts\activate.bat

echo [3/5] 安装依赖...
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple flask openai requests
echo ✅ 依赖安装完成

echo [4/5] 初始化配置...
if not exist "config.json" (
    echo { > config.json
    echo   "model_endpoint": "http://127.0.0.1:11434/v1", >> config.json
    echo   "model_name": "qwen2.5:7b", >> config.json
    echo   "knowledge_file": "knowledge.md", >> config.json
    echo   "port": 5000, >> config.json
    echo   "business_name": "你的店铺名" >> config.json
    echo } >> config.json
    echo ✅ 配置文件已生成，请编辑 config.json
) else (
    echo ✅ 配置文件已存在
)

echo [5/5] 创建知识库模板...
if not exist "knowledge.md" (
    echo # 客服知识库 > knowledge.md
    echo. >> knowledge.md
    echo ## 店铺信息 >> knowledge.md
    echo - 店铺名称：你的店铺名 >> knowledge.md
    echo - 发货时间：48小时内 >> knowledge.md
    echo - 包邮条件：满99元包邮 >> knowledge.md
    echo. >> knowledge.md
    echo ## 常见问题 >> knowledge.md
    echo ### Q: 什么时候发货？ >> knowledge.md
    echo A: 下单后48小时内发货，节假日顺延。 >> knowledge.md
    echo. >> knowledge.md
    echo ### Q: 可以退换吗？ >> knowledge.md
    echo A: 7天无理由退换，不影响二次销售即可。 >> knowledge.md
    echo ✅ 知识库模板已生成，请编辑 knowledge.md
)

echo.
echo ========================================
echo   ✅ 安装完成！
echo ========================================
echo.
echo 启动服务: 双击 start.bat
echo 打开客服界面: 浏览器访问 http://localhost:5000
echo 配置知识库: 编辑 knowledge.md
echo.
echo 有问题联系: 老狗AI 微信 weicheng0008
echo.
pause
