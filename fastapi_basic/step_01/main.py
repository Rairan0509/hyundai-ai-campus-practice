from fastapi import FastAPI, Query
from typing import List, Dict

app = FastAPI()

# 기본 endpoint
@app.get("/")
def read_root():
    return {"message":"Hello, FastAPI"}

# 경로 파라메터 /items/1 /items/2
# /users/123/items/foobar 
# (사용자들 중에 123이란 사용자를 찾고, 그 사용자의 items에서 foobar라는 item을 찾아라)
@app.get("/items/{item_id}") # {item_id}는 고유 식별자, 
def read_item(item_id):
    return {"item_id": item_id}

@app.get("/users/{user_id}/items/{item_name}")
def read_item(user_id, item_name):
    return {"user_id":user_id, "item_name": item_name}

# 쿼리 파라메터
# @app.get("/items/")
# def read_items(skip = 0, limit = 10):
#     return {"skip": skip, "limit":limit}

# # List 데이터 타입을 쿼리 매개변수로 받는 라우트 예제
# @app.get("/items/")
# def read_items(q: List[int] = Query([])):   # 빈 리스트를 기본값으로 설정
#     return {"q": q}

# # Dict 데이터 타입을 요청 바디로 받는 라우트 예제
# @app.post("/create-item/")
# def create_item(item: Dict[str, int]):
#     return item

@app.post("/items/")
def create_item(item: dict):
    return {"item": item}

@app.put("/items/{item_id}")
def update_item(item_id: int, item: dict):
    return {"item_id": item_id, "updated_item": item}

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    return {"message": f"Item {item_id} has been deleted"}