# HYUNDAI AI Insight Campus 실습 저장소

현대 AI Insight Campus 과정에서 진행한 실습과 과제를 프로젝트별 폴더로 정리한 저장소입니다.
LangChain 기초부터 멀티모달 RAG, Streamlit 앱, FastAPI 기반 AI 에이전트 챗봇까지 단계적으로 다루고, FastAPI 웹 서버 기초(DB·ORM·인증·쓰레드·비동기)와 파이썬 객체지향과 소켓 네트워크 프로그래밍 기초도 함께 정리했습니다.

## 프로젝트 목록

| 폴더 | 주제 | 주요 기술 |
|---|---|---|
| [`test`](./test) | LangChain 순차 체인 기초 | LangChain LCEL, PromptTemplate, gpt-4o-mini |
| [`multimodal-rag`](./multimodal-rag) | 현대차 IR 자료(텍스트·표·그래프) 멀티모달 RAG | unstructured, MultiVectorRetriever, Chroma, gpt-4o-mini |
| [`fashionRAG-asisstant`](./fashionRAG-asisstant) | CLIP 이미지 검색 기반 패션 스타일링 어시스턴트 | CLIP(open-clip), Chroma, Fashionpedia, GPT 비전 |
| [`streamlit-assistant`](./streamlit-assistant) | FashionRAG를 Streamlit 웹 앱으로 구현 | Streamlit, CLIP, Chroma, LangChain |
| [`ai_agent_chatbot_system`](./ai_agent_chatbot_system) | 쇼핑몰 API + 의도 분류 AI 에이전트 챗봇 | FastAPI, PostgreSQL(pgvector), Redis, LangChain, sLLM(LoRA) |
| [`opp_python`](./opp_python) | 파이썬 객체지향 프로그래밍(OOP) + RPG 게임 과제 | 클래스·상속·다형성, `@property`, `abc`(추상 클래스), SOLID, 디자인 패턴 |
| [`network_programming`](./network_programming) | 소켓으로 직접 만드는 TCP/UDP 네트워크 프로그래밍 | `socket`, `threading`, `struct` (표준 라이브러리만 사용) |
| [`fastapi_basic`](./fastapi_basic) | FastAPI 기초부터 MySQL·ORM·인증(JWT, 세션)·쓰레드·비동기까지 단계별 실습 | FastAPI, Pydantic, Jinja2, PyMySQL, SQLAlchemy, JWT, `threading`, `asyncio`, httpx, pytest |
| [`fastapi_memo`](./fastapi_memo) | LAB 단계별로 키워 가는 마이 메모 앱 | FastAPI, SQLAlchemy 2.0, MySQL, bcrypt, `SessionMiddleware` |

---

## 1. test: LangChain 순차 체인

숙박 시설 리뷰를 여러 단계의 체인으로 처리하는 LangChain 기초 실습입니다.

- 리뷰 번역 → 한 문장 요약 → 긍정/부정 점수(0~10점) 매기기를 체인으로 연결
- `PromptTemplate`, `StrOutputParser`, `RunnablePassthrough`로 앞 단계 결과를 다음 단계 입력으로 전달

```bash
cd test
python sequential_chain_.py
```

## 2. multimodal-rag: IR 자료 멀티모달 RAG

현대자동차 2025년 3분기 경영실적 IR 자료(20쪽)에서 **텍스트·표·그래프를 모두 검색 근거로 쓰는** 멀티모달 RAG를 구현하고, 텍스트 RAG와 Before/After로 비교했습니다.

- **추출**: unstructured `partition_pdf`(hi_res)로 텍스트, 표, 이미지를 분리
- **요약으로 검색, 원본으로 답변**: 요약은 Chroma에, 원본(표 HTML, 그래프 이미지)은 docstore에 같은 `doc_id`로 저장
- **비교 결과**: 표와 범례가 있는 그래프 질문에서 멀티모달 RAG가 우세했고, 이미지가 잘리거나 요약에 핵심 단어가 빠지는 한계도 확인

| 폴더 | 내용 |
|---|---|
| `invest/` | 강의 연습용 노트북 |
| `practice/` | 단계별 실습 (데이터 추출 → 요약 생성 → 임베딩·최종 체인) |
| `notebooks/` | 과제 최종 노트북 `Multi_modal_RAG.ipynb` |
| `src/` | `extract.py`, `summarize.py`, `retriever.py` 모듈 |

자세한 설계 근거, 아키텍처, 질의응답 결과는 [`multimodal-rag/README.md`](./multimodal-rag/README.md)에서 확인할 수 있습니다.

## 3. fashionRAG-asisstant: CLIP 기반 패션 RAG

한국어로 질문하면 비슷한 패션 사진을 찾아 보여 주고 스타일링 조언을 해 주는 멀티모달 RAG 실습입니다.

- **데이터**: Hugging Face `detection-datasets/fashionpedia`(CC BY 4.0) 이미지 500장
- **검색**: CLIP으로 텍스트와 이미지를 같은 벡터 공간에 임베딩하고 Chroma에 저장
- **생성**: 질문 번역 체인(한→영) → 이미지 검색 → GPT 비전 모델이 검색된 사진을 근거로 답변
- **실습**: 검색 개수 조정, 이미지로 이미지 검색, 페르소나 변경, 거리 임계값 필터

## 4. streamlit-assistant: FashionRAG 웹 앱

노트북으로 만든 FashionRAG를 Streamlit 웹 앱으로 옮긴 실습입니다.

| 파일 | 역할 |
|---|---|
| `fashion_rag_core.py` | 데이터 준비, 이미지 색인, 검색, LangChain 체인 등 핵심 로직 |
| `app.py` | FashionRAG 메인 화면 |
| `app_practice.py` | OpenAI 없이 CLIP만으로 사진을 찾는 검색기 |
| `hello_app.py` | Streamlit의 rerun과 `session_state` 동작 원리 체험 |

- 화면(`app.py`)과 로직(`fashion_rag_core.py`)을 분리해 재사용성과 테스트 편의성을 높임
- `st.cache_resource`로 CLIP 모델과 벡터 DB를 한 번만 불러와 응답 속도 개선

```bash
cd streamlit-assistant
streamlit run app.py
```

## 5. ai_agent_chatbot_system: AI 에이전트 챗봇 시스템

회원·상품·주문 API를 갖춘 쇼핑몰 백엔드에 **질문 의도를 분류해 응답 방식을 바꾸는** AI 챗봇을 붙인 프로젝트입니다.

**API 기능**
- 회원: 회원가입, 로그인(JWT), 마이페이지
- 상품: 등록, 검색, 상세 조회
- 주문: 주문 생성, 내 주문 내역 조회
- 문서: RAG용 문장 벡터 DB 저장, 조회, 수정

**챗봇 의도 분류**

| 질문 유형 | 예시 | 처리 방식 |
|---|---|---|
| 일반 질문 | 내 주문 내역 | 서버 API 조회 → LLM 자연어 응답 |
| 비구조화 질문 | 환불 정책, 교환, 배송 | RAG 검색 → LLM 응답 (유사도가 낮으면 "적절한 정책이 없습니다") |
| 민감 질문 | 내 정보, 마이페이지 | 서버 API 조회 → sLLM 자연어 응답 |
| 그 외 | — | "답변이 어려운 질문입니다" |

**고도화**
- 이전 대화 history를 반영한 멀티턴 대화
- Redis 시맨틱 캐시로 같은 질문의 토큰 비용 절감
- dense + sparse(BM25) 하이브리드 검색
- 질의 분류용 sLLM(Llama 3.2) LoRA 파인튜닝 (RunPod GPU 환경)

```bash
cd ai_agent_chatbot_system
uvicorn app.main:app --reload
# http://localhost:8000/docs 에서 API 테스트
```

## 6. opp_python: 파이썬 객체지향 프로그래밍

클래스 기초부터 SOLID·디자인 패턴까지 날짜별로 정리한 OOP 학습 기록입니다.

| 폴더 | 내용 |
|---|---|
| `class_object/`, `object_ex/` | 클래스와 객체, 성적표를 `딕셔너리 → 함수 → 클래스`로 리팩터링, 컴포지션(`Employee`–`Salary`–`WorkHistory`) |
| `생성자소멸자/`, `접근제어/` | `__init__`/`__del__`, public/protected/private, `@property` |
| `상속/` | `super()`, 메서드 오버라이딩, MRO, `isinstance`/`issubclass` |
| `game/` | 과제: 상속 + 컴포지션으로 만든 RPG 게임 (캐릭터·몬스터·무기·속성 상성) |
| `다형성/` | 추상 클래스(`abc`), 덕 타이핑, SOLID 5원칙, 디자인 패턴(Singleton, Factory, Strategy, Adapter 등) |

자세한 학습 일지는 [`opp_python/README.md`](./opp_python/README.md)에서 확인할 수 있습니다.

## 7. network_programming: TCP 네트워크 프로그래밍

`requests.post()` 한 줄 뒤에서 일어나는 일을 **외부 패키지 없이 소켓으로 직접 구현**하는 실습입니다.

| LAB | 주제 | 결과물 |
|---|---|---|
| 1 | 소켓 기초 | 소켓으로 직접 HTTP 요청 보내기 |
| 2 | Echo 서버 | bind/listen/accept, netstat으로 연결 상태 확인 |
| 3 | 프로토콜 | 줄바꿈·길이 헤더로 메시지 경계 처리, 명령어 서버 |
| 4 | 다중 접속 | 스레드 서버, Lock, timeout, 부하 테스트 |
| 5 | 채팅 서버 | broadcast, 송수신 스레드 분리, 사설 IP 접속 |
| 6 | 실무 도구 | 포트 점검기(`connect_ex`), 아침 점검 스크립트, UDP echo |

**과제 (`homework/`)**
- `health_check.py`: socket만으로 사내 웹서버 상태 코드·응답 시간 점검 (UP/WARN/DOWN)
- `stock/`: 줄 단위 프로토콜 기반 물류 재고 조회 서버·클라이언트 + 자동 채점(`test_stock.py`)

```bash
cd network_programming/lab/student/lab2_echo
python echo_server.py     # 터미널 A
python echo_client.py     # 터미널 B
```

자세한 커리큘럼은 [`network_programming/README.md`](./network_programming/README.md)에서 확인할 수 있습니다.

## 8. fastapi_basic: FastAPI 기초 단계별 실습

라우팅부터 DB 연동, ORM, 인증, 쓰레드·비동기 처리까지 FastAPI 웹 서버의 기본기를 단계별 폴더로 정리했습니다.

| 폴더 | 내용 |
|---|---|
| `step_start/`, `step_01/` | FastAPI 첫걸음: 데코레이터 라우팅, JSON 응답, Jinja2 템플릿(`/`, `/about`, `/contact`) |
| `step_routing/` | 경로 매개변수(`/items/{item_id}`)와 쿼리 매개변수 |
| `step_pydantic/` | Pydantic `BaseModel`로 요청 본문 검증, `Optional`·기본값 |
| `my_memo_app/` | 과제: [`Pydantic_실무과제_학생용.md`](./fastapi_basic/Pydantic_실무과제_학생용.md) 1~5 (메모 등록, 회원가입, 주문, 메모 수정, Todo CRUD + HTML) 및 결과 스크린샷 |
| `step_user_mysql/` | MySQL + PyMySQL 회원 관리. `v1`은 `main.py` 한 파일, `v2`는 `routers`·`crud`·`services`·`schemas`로 계층 분리 (Postman 컬렉션, 수업 교안 포함) |
| `student/` | 실무 과제: 상품 재고 관리 v1 (등록·검색·가격 수정·입출고·삭제, 업무 규칙별 409/400 처리) |
| `step_orm_basic/` | SQLAlchemy ORM: 모델·`create_all` → `Depends(get_db)` → `sessionmaker` → 조회 → 상품 API 실습 |
| `step_auth/` | 인증: 인코딩·해싱 → Basic Auth → JWT 구조 → JWT 로그인 API → Refresh Token(재발급·로그아웃·`jti`) → 세션 → 인증 메모 앱 실습 (단계별 `test_main.py`, HTML 교안 포함) |
| `step_thread/` | 쓰레드: `Thread` 시작·`join` → 인자·결과·데몬 → 경쟁 상태와 `Lock` → GIL(CPU vs I/O) → `ThreadPoolExecutor` → `Queue` 생산자·소비자 → FastAPI `def` vs `async def` → 종합 과제(한정 수량 주문 처리) → 백프레셔, 코루틴 큐 (수업안 포함) |
| `step_async/` | 비동기: 코루틴(`gather`·`create_task`) → FastAPI 비동기 엔드포인트 → `def` vs `async def` 성능 비교·`run_in_threadpool` → `httpx.AsyncClient`로 외부 API 동시 호출(`wait_for`, `return_exceptions`) → 종합 실습: Health Check API(`Semaphore`) (단계별 `test_main.py`, [실습 가이드](./fastapi_basic/step_async/비동기처리_실습가이드.md) 포함) |

```bash
cd fastapi_basic/step_auth/04_jwt_api
uvicorn main:app --reload     # http://localhost:8000/docs
pytest                        # step_auth 단계별 테스트
```

> 루트의 [`postman/`](./postman) 폴더에 `step_routing`, `refresh_token` 단계 요청 모음(Postman 컬렉션)이 있습니다.

## 9. fastapi_memo: 마이 메모 앱 LAB

빈 FastAPI 서버에서 시작해 **DB 저장 → 회원가입·로그인 → 사용자별 메모 → 웹 화면 → 예외 처리**까지 하나의 메모 앱을 LAB 단계로 키워 가는 실습입니다. 각 LAB에는 `TODO`를 채우는 `main.py`, 안내서 `LAB.md`, STEP별 PASS/FAIL 자동 점검 `check_lab.py`가 있습니다.

| LAB | 주제 | 핵심 개념 |
|---|---|---|
| 0 | FastAPI 시작 | 라우팅, JSON 응답, Jinja2 템플릿, 경로·쿼리 매개변수 |
| 1 | DB 연결과 메모 CRUD | SQLAlchemy 모델, Pydantic 스키마, `Depends(get_db)`, `reset_db.py` |
| 2 | 회원가입·로그인·세션 | bcrypt 해시, `SessionMiddleware`, `HTTPException(401)` |
| 3 | 내 메모만 보기 | `ForeignKey`·`relationship`, `get_current_user` 의존성, 소유자 필터(404) |
| 4 | 화면 붙이기 | Jinja2 + JavaScript `fetch`로 POST·PUT·DELETE, 개발자 도구 Network 탭 |
| 5 | 예외 처리와 마무리 | 중복 가입 400, rollback 후 500, 비로그인 303 Redirect, status별 화면 처리 |

```bash
mysql -u root -p < fastapi_memo/setup_mysql.sql
cd fastapi_memo/labs/student/lab1_db
python check_lab.py           # STEP별 자동 점검
uvicorn main:app --reload
```

자세한 실행 화면과 LAB별 안내는 [`fastapi_memo/README.md`](./fastapi_memo/README.md)에서 확인할 수 있습니다.

---

## 공통 실행 환경

각 프로젝트는 폴더마다 `requirements.txt`와 `.env`를 따로 사용합니다.

```bash
# 1. 프로젝트 폴더로 이동
cd <프로젝트 폴더>

# 2. 가상환경 생성 및 활성화
python -m venv .venv
.venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate

# 3. 패키지 설치
pip install -r requirements.txt

# 4. .env 작성 (.env.example 참고)
OPENAI_API_KEY=your-api-key
```

> `.env` 파일은 API 키가 들어 있으므로 저장소에 올리지 않습니다.
