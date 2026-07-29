"""汉龙科技AI客服系统 - 客户本地运行版"""
import os, json, re
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

CONFIG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'config.json')
KNOWLEDGE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'knowledge.md')

def load_config():
    if os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"port": 5000}

def load_knowledge():
    if not os.path.exists(KNOWLEDGE_PATH):
        return ""
    with open(KNOWLEDGE_PATH, 'r', encoding='utf-8') as f:
        return f.read()

def get_response(user_msg, knowledge):
    msg = user_msg.lower().strip()
    qa_pairs = {
        '发货': '亲，下单后48小时内发货，节假日顺延哦~',
        '快递': '默认发中通/圆通，需要其他快递请备注~',
        '包邮': '满99元包邮，不满补8元运费哦~',
        '退换': '7天无理由退换，不影响二次销售即可~',
        '价格': '具体价格看商品详情页，有优惠活动会标注哦~',
        '在吗': '在的亲，有什么可以帮您？',
        '你好': '你好呀~ 欢迎光临，有什么可以帮您？',
        '质量': '亲放心，质量有保障，有问题随时找客服~',
    }
    for kw, resp in qa_pairs.items():
        if kw in msg:
            return resp
    config = load_config()
    endpoint = config.get('model_endpoint', '')
    if endpoint:
        try:
            import requests as req
            sys_p = f"你是{config.get('business_name','店铺')}客服，语气亲切简洁。根据知识库回答，不知道就说帮您转人工。\n知识库：{knowledge[:1500]}"
            r = req.post(f"{endpoint}/chat/completions",
                json={"model": config.get('model_name','qwen2.5:7b'),
                      "messages": [{"role":"system","content":sys_p},{"role":"user","content":user_msg}],
                      "temperature":0.3, "max_tokens":200}, timeout=10)
            if r.status_code == 200:
                return r.json()['choices'][0]['message']['content']
        except:
            pass
    return "这个问题我帮您转人工客服，稍等哦~"

HTML_PAGE = """<!DOCTYPE html><html><head><meta charset="utf-8"><title>汉龙科技 AI客服</title>
<style>body{font-family:'Microsoft YaHei',sans-serif;max-width:500px;margin:20px auto;background:#fafafa}
h2{color:#333;text-align:center}.chat{height:400px;overflow-y:auto;background:#fff;border-radius:12px;padding:16px;margin-bottom:12px;box-shadow:0 2px 8px rgba(0,0,0,0.1)}
.msg{margin:8px 0;padding:10px 14px;border-radius:12px;max-width:80%;line-height:1.5}
.user{background:#07c160;color:#fff;margin-left:auto;text-align:right}
.bot{background:#f0f0f0;color:#333}
.input-row{display:flex;gap:8px}input{flex:1;padding:12px;border:1px solid #ddd;border-radius:8px;font-size:14px}
button{padding:12px 24px;background:#07c160;color:#fff;border:none;border-radius:8px;cursor:pointer}</style>
</head><body><h2>🐉 汉龙科技 AI客服</h2><div class="chat" id="chat"><div class="msg bot">你好~ 请问有什么可以帮您？</div></div>
<div class="input-row"><input id="msg" placeholder="输入消息..." onkeydown="if(event.key==='Enter')send()"><button onclick="send()">发送</button></div>
<script>
async function send(){const i=document.getElementById('msg');const m=i.value.trim();if(!m)return;
const c=document.getElementById('chat');
c.innerHTML+='<div class="msg user">'+m+'</div>';i.value='';c.scrollTop=c.scrollHeight;
try{const r=await fetch('/api/chat?msg='+encodeURIComponent(m));
const j=await r.json();
c.innerHTML+='<div class="msg bot">'+j.response+'</div>'}
catch(e){c.innerHTML+='<div class="msg bot">客服暂时离线，请稍后再试</div>'}
c.scrollTop=c.scrollHeight;}</script></body></html>"""

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        p = urlparse(self.path)
        if p.path == '/' or p.path == '/index.html':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(HTML_PAGE.encode('utf-8'))
        elif p.path == '/api/chat':
            params = parse_qs(p.query)
            msg = params.get('msg', [''])[0]
            knowledge = load_knowledge()
            resp = get_response(msg, knowledge)
            self.send_response(200)
            self.send_header('Content-type', 'application/json; charset=utf-8')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps({'response': resp}, ensure_ascii=False).encode('utf-8'))
    
    def log_message(self, format, *args):
        pass

if __name__ == '__main__':
    import sys
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    config = load_config()
    port = config.get('port', 5000)
    print('[OK] 汉龙科技AI客服启动成功')
    print(f'   浏览器访问: http://localhost:{port}')
    print(f'   Ctrl+C 停止')
    HTTPServer(('0.0.0.0', port), Handler).serve_forever()
