from fastapi import FastAPI


app = FastAPI()

# 기본 endpoint
@app.get("/")
def read_root():
    return {"message":"Hello, FastAPI"}

# 경로 파라메터 /items/1 /items/2
# /users/123/items/foobar 
# (사용자들 중에 123이란 사용자를 찾고, 그 사용자의 items에서 foobar라는 item을 찾아라)

@app.get("/users/{user_id}/items/{item_id}")
def read_item(user_id, item_id):
    return {"user_id":user_id, "item_name": item_id}

@app.post("/items/")
def create_item(item: dict):
    return {"item": item}

@app.put("/items/{item_id}")
def update_item(item_id: int, item: dict):
    return {"item_id": item_id, "updated_item": item}

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    return {"message": f"Item {item_id} has been deleted"}