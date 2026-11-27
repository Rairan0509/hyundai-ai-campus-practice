from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel
from typing import Optional
from fastapi.templating import Jinja2Templates

app = FastAPI()

# 과제 1
# 메모 등록 API 만들기
# 요구 사항
# - Memo 모델을 만드세요
#====================================
# title         문자열 필수
# content       문자열 필수
# is_important  불리언 선택 기본값 None


class Memo(BaseModel):
    title : str
    content : str
    is_important : Optional[bool] = None

@app.post("/memos/")
async def create_memo(memo: Memo):
    return {"memo": memo.model_dump()}

# 과제1 생각해보기: pydantic을 이용해 타입 지정을 함으로서 타입을 맞춰주지 않으면
# 서버 자체에서 차단을 해버립니다.


# 과제 2
# 회원가입 API - 비밀번호는 돌려주지 않기
# - UserSignup 모델을 만드세요
#====================================
# username          문자열 필수
# email             문자열 필수
# password          불리언 선택 기본값 None
# age               정수 필수
# marketing_agree   불리언 선택 기본값 False

class UserSignup(BaseModel):
    username: str
    email: str
    password: str
    age: int
    marketing_agree: bool = False

@app.post("/users/signup/")
async def create_usersignup(usersignup: UserSignup):
    return {
        "username":usersignup.username,
        "email": usersignup.email,
        "age": usersignup.age,
        "marketing_agree": usersignup.marketing_agree}

# 과제2 생각해보기: 타입 지정을 할때 기본값을 False로 넣어놨기 때문에
# 값을 넣지 않아도 기본값으로 자동 출력 된다.

# 과제 3
# 쇼핑몰 주문 금액 계산 API
# - Order 모델을 만드세요
#====================================
# product_name      문자열 필수
# price             실수 필수
# quantity          정수 필수
# coupon_code       문자열 선택 기본값 None

class Order(BaseModel):
    product_name : str
    price : float
    quantity : int
    coupon_code: Optional[str] = None


@app.post("/orders/")
async def create_order(order: Order):
    total_price = order.price * order.quantity
    if order.coupon_code == "WELCOME10":
        discount = total_price * 0.1
    else:
        discount = 0
    final_price = total_price - discount
    return {
        "product_name": order.product_name,
        "quantity": order.quantity,
        "total_price": total_price,
        "discount": discount,
        "final_price": final_price
    }

# 과제3 생각해보기: Pydantic이 float을 지정했지만 값을 넣었을때
# 그 값이 바뀌지않고 타입 변환이 되는가를 판단합니다.
# price에 예를 들어서 10000을 넣어도 10000 과 10000.0 은 같은 값이니
# 변환해줘도 괜찮다고 판단하고 float으로 변환했습니다.


# 과제 4
# 메모 수정 API (경로 매개변수 + 요청 바디)
# - MemoUpdate 모델을 만드세요
#====================================
# title         문자열 필수
# content       문자열 필수
# is_important  불리언 선택 기본값 None


class MemoUpdate(BaseModel):
    title : str
    content : str
    is_important : Optional[bool] = None

@app.put("/memos/{memo_id}")
async def memo_update(memo_id: int, updated_memo:dict):
    return {"memo_id": memo_id, "updated_memo" : updated_memo}

# 과제4 생각해보기: 경로 매개변수를 지정했고, 그 매개변수의 타입까지
# 지정을 했기 때문에 정수 이외의 매개변수를 집어 넣으면 에러가 나는 위치가
# path로 나옵니다.


# 과제 5
# 할 일(To-Do) 관리 API - 등록·목록·상세 조회
# - Todo 모델을 만드세요
#====================================
# task      문자열 필수
# priority  정수 선택 기본값 3
# done      불리언 선택 기본값 False

class Todo(BaseModel):
    task: str
    priority: int = 3
    done : bool = False

todo_db =[]

@app.post("/todos/")
async def create_todo(todo: Todo):
    todo_db.append(todo.model_dump())
    todo_id = len(todo_db)-1
    return {
        "todo_id": todo_id,
        "todo":todo_db[todo_id]
    }


@app.get("/todos/")
async def total_todo(skip:int = 0, limit:int =10):
    total = len(todo_db)
    return {
        "total": total,
        "todos": todo_db[skip: skip+limit]}

# 도전 과제 2: HTML 화면 만들기
template =Jinja2Templates(directory="template")

@app.get("/todos/page")
async def todo_page(request: Request):
    return template.TemplateResponse(request, "todo.html", {"todos":todo_db})


@app.get("/todos/{todo_id}")
async def read_todo(todo_id: int):
    if todo_id >= 0 and todo_id < len(todo_db):
        return {"todo_id": todo_id, "todo": todo_db[todo_id]}
    return {"error": f"{todo_id}번 할 일이 없습니다."}

# 과제5 생각해보기: 
# 첫번째 : "error": f"{todo_id}번 할 일이 없습니다."를 리턴하는 것을
# raise를 이용해서 404 상태 코드를 일으키게 합니다.
# 두번째 : 파일이나 데이터베이스 저장이 되는게 아닌 todo_db = []는
# 파이썬 프로그램의 메모리의 저장이 됩니다. 그래서 서버가 꺼지거나 다시
# todo_db = [] 가 다시 실행 되기 때문에 빈 리스트가 됩니다. 서버를 
# 껐다 켜도 남아 있게 하려면 json파일로 저장하거나 데이터베이스에 저장해야
# 합니다


# 도전 과제 1 - 1
# Todo PUT로 할 일 수정

@app.put("/todos/{todo_id}")
async def todo_update(todo_id :int, todo : dict):
    if todo_id >= 0 and todo_id < len(todo_db):
        return {
            "todo_id" : todo_id,
            "updated_todo" : todo
        }
    else:
        raise HTTPException(status_code=404, detail=f"{todo_id}번은 없는 번호입니다.")


# 도전 과제 1 - 2
# Todo DELETE로 할 일 삭제

@app.delete("/todos/{todo_id}")
async def todo_delete(todo_id: int):
    if todo_id >= 0 and todo_id < len(todo_db):
        todo_db.pop(todo_id)
        return {"message" : f"{todo_id} has been deleted"}
    else:
        raise HTTPException(status_code=404, detail=f"{todo_id}번은 없는 번호입니다.")


