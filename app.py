from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/")
def home():
    return HTMLResponse("""
    <html>
    <head>
        <title>Unsloth Cloud</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body{
                font-family:Arial;
                text-align:center;
                padding:50px;
                background:#111;
                color:white;
            }
            h1{
                font-size:32px;
            }
            .box{
                margin-top:30px;
                padding:20px;
                border:1px solid #444;
                border-radius:12px;
            }
        </style>
    </head>
    <body>
        <h1>Unsloth Cloud Ready</h1>
        <div class="box">
            iPhone Safari 已可访问
        </div>
    </body>
    </html>
    """)
