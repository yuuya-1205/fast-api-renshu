from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class UserIn(BaseModel):
    name: str
    password: str
    email: str


class UserOut(BaseModel):
    name: str
    email: str

# responseModelを削除すると確かに
# {"name":"うし","password":"himitsu",
# "email":"a@example.com"}%
@app.post("/users", response_model=UserOut)
def create_user(user: UserIn):
    return user

# curl -X POST http://127.0.0.1:8000/users -H 
# "Content-Type: application/json" -d 
# '{"name": "うし", "password": "himitsu", "email": "a@example.com"}'

# 上記をユーザーが送信する
# この先がよくわかっていない
# サーバーにリクエストを送る
# APIがレスポンスを返す
# ユーザーがレスポンスを受け取る。
# これでいいのかな？

# ①ユーザーがcurlコマンドでサーバーへ送る
# ②サーバーが受け取る
# ③FastAPIが探す
# ④FastAPIが中身を確かめる
# ⑤関数が動く(create_user関数)
# ⑥FastAPIが返す形に絞る
# ⑦サーバーが返す
# ⑧ユーザーが受け取る