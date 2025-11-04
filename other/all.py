from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
import time
import asyncio

app = FastAPI()

# 配置 CORS 中间件，允许特定来源跨域访问
origins = [
    "http://127.0.0.1:5500",  # 前端地址
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # 或使用 ["*"] 允许所有来源
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# HTTP 普通接口示例
@app.get("/")
async def read_root():
    return {"message": "Hello, HTTP!"}

# WebSocket 接口示例
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            # 回送消息到客户端
            await websocket.send_text(f"你发送了: {data}")
    except WebSocketDisconnect:
        print("WebSocket 连接断开")

# SSE 接口示例
@app.get("/sse")
async def sse_endpoint():
    async def event_stream():
        while True:
            # 每秒发送一条消息
            await asyncio.sleep(1)
            yield f"data: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n"
    return StreamingResponse(event_stream(), media_type="text/event-stream")

# 一个简单的 HTML 页面，用于测试 HTTP、WebSocket 和 SSE
html = """
<!DOCTYPE html>
<html>
    <head>
        <title>HTTP + WebSocket + SSE 示例</title>
    </head>
    <body>
        <h2>HTTP 请求测试</h2>
        <button onclick="httpRequest()">发送 HTTP 请求</button>
        <p id="httpResult"></p>

        <h2>WebSocket 测试</h2>
        <button onclick="connectWS()">连接 WebSocket</button>
        <input type="text" id="wsInput" placeholder="输入消息">
        <button onclick="sendWS()">发送消息</button>
        <p id="wsResult"></p>

        <h2>SSE 测试</h2>
        <button onclick="connectSSE(this)" isconnect="0">连接 SSE</button>
        <p id="sseResult"></p>

        <script>
            function httpRequest() {
                fetch("/")
                    .then(response => response.json())
                    .then(data => {
                        document.getElementById("httpResult").innerText = JSON.stringify(data);
                    });
            }

            let ws;
            function connectWS() {
                ws = new WebSocket("ws://127.0.0.1:5000/ws");
                ws.onmessage = function(event) {
                    document.getElementById("wsResult").innerText += "\\n" + event.data;
                };
            }

            function sendWS() {
                const msg = document.getElementById("chat-input").value;
                if(ws && ws.readyState === WebSocket.OPEN) {
                    ws.send(msg);
                }
            }

            let eventSource;
            function connectSSE(e) {
                console.log(e);
                if(e.getAttribute("isconnect") == 1) {
                    eventSource.close();
                    e.innerText = "连接 SSE";
                    e.setAttribute("isconnect", 0);
                    document.getElementById("sseResult").innerText += "\\n已断开\\n";
                    return;
                }else{
                document.getElementById("sseResult").innerText += "已连接";
                eventSource = new EventSource("http://127.0.0.1:5000/sse");
                eventSource.onmessage = function(event) {
                    document.getElementById("sseResult").innerText += "\\n" + event.data;
                };
                e.setAttribute("isconnect", 1);
                e.innerText = "断开 SSE";
                }

            }
        </script>
    </body>
</html>
"""

# 用于展示测试页面
@app.get("/test", response_class=HTMLResponse)
async def get():
    return html

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=5000)
