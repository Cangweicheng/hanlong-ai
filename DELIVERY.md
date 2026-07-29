# 交付说明 - 客户看这个就够了
## 看[README.md](README.md)了解产品，下面是交付详情

文件说明：
- `install.bat` - 双击安装，自动配置环境
- `start.bat` - 双击启动客服系统
- `server.py` - 客服服务程序（不用改）
- `knowledge.md` - 你的知识库，改这个就行
- `config.json` - 配置文件（端口、店铺名）

## 部署步骤
1. 把整个文件夹发给客户
2. 客户双击 install.bat 安装依赖（需要先装Python）
3. 编辑 knowledge.md 填产品和问答
4. 双击 start.bat 启动
5. 浏览器打开 http://localhost:5000 开始用

## 进阶
- 接入本地大模型（Ollama/qwen2.5）可以完全离线运行
- 微信/闲鱼/抖音接入是进阶版，联系微信 weicheng0008
