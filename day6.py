from typing import Annotated

from fastapi import FastAPI, Query,Path

app = FastAPI()

# 言葉のリストって命名に変更した。
wordList = ["こんにちは", "Codex", "PR作成よろしく", "Slackのボット", "RAG"]


@app.get("/words")
# これはなんの関数か分からないかな
# 検索をかけている関数って点はわかるんだけど。
# queryがなかったら
# 関数名ってなんか変じゃない？

# query:Annotated[str | None, Query(min_length=2, max_length=10)] = None
# Query で「最小2文字・最大10文字」というルールを付けている
def search(query: Annotated[str | None, Query(min_length=2, max_length=10)] = None):
    # もしqueryがなかったら
    # wordListを返す。
    if query is None:
        return {"items": wordList}
    # sってなに？
    # for word in wordListはwordListを１つずつ取り出す
    return {"items": [word for word in wordList if query in word]}
    # 書き直すと...
    # for word in wordList:
    # if query in word:
    # wordList.append(word)

# 
@app.get("/tags")
# Annotatedがわからないかな
# Query関数がわからないかな
def tags(tag: Annotated[list[str], Query()] = []):
    return {"tags": tag}

# queryに該当する文字を入力すると
# 該当したものを返してくれるかな