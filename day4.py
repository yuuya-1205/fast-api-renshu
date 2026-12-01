from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Memoが型
# BaseModelがその方にチェック機能をつけるための土台
# pydanticがというライブラリが用意してくれる。
class Memo(BaseModel): 
    title: str
    body: str | None = None
    minutes: int = 15

# @これはデコレータ
# app.postPOSTというメソッドで受け付ける
# "/memos"URLのパス
# 流れ
# POST /memosが来る
# FastAPIがcreate_memo()を呼び出す
# returnの中身が相手に返される
@app.post("/memos")
def create_memo(memo: Memo):
    return {"saved": memo, "title_length": len(memo.title)}

# 今回、学習したこと
# ①classについて
# ②postについて
# ③curl -X POST http://127.0.0.1:8000/memos \
#   -H "Content-Type: application/json" \
#   -d '{"title": "FastAPI 4日目", "body": "ボディを受け取った"}'
# ④{"saved":{"title":"FastAPI 4日目","body":"ボディを受け取った","minutes":15},"title_length":11}%   
# 上記が返ってきた。
# curlコマンドについて理解したい。
# ⑤curl -i -X POST http://127.0.0.1:8000/memos -H "Content-Type: application/json" -d '{"body": "タイトルなし"}'
# ⑥HTTP/1.1 422 Unprocessable Content
# date: Mon, 30 Nov 2026 23:12:50 GMT
# server: uvicorn
# content-length: 115
# content-type: application/json
# {"detail":[{"type":"missing","loc":["body","title"],"msg":"Field required","input":{"body":"タイトルなし"}}]}% 
# 上記のエラー分に対して考えるかな
# この図解をしてみるのもありかな
# これ、notionでノートをとりながら書いた方が捗るね。
# 作業手順を記載するようになるし、
