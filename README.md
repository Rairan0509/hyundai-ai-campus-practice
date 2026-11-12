# HYUNDAI AI Insight Campus 실습 저장소

현대 AI Insight Campus 과정에서 진행한 실습과 과제를 프로젝트별 폴더로 정리한 저장소입니다.
LangChain 기초부터 멀티모달 RAG, Streamlit 앱, FastAPI 기반 AI 에이전트 챗봇까지 단계적으로 다룹니다.

## 프로젝트 목록

| 폴더 | 주제 | 주요 기술 |
|---|---|---|
| [`test`](./test) | LangChain 순차 체인 기초 | LangChain LCEL, PromptTemplate, gpt-4o-mini |
| [`multimodal-rag`](./multimodal-rag) | 현대차 IR 자료(텍스트·표·그래프) 멀티모달 RAG | unstructured, MultiVectorRetriever, Chroma, gpt-4o-mini |
| [`fashionRAG-asisstant`](./fashionRAG-asisstant) | CLIP 이미지 검색 기반 패션 스타일링 어시스턴트 | CLIP(open-clip), Chroma, Fashionpedia, GPT 비전 |
| [`streamlit-assistant`](./streamlit-assistant) | FashionRAG를 Streamlit 웹 앱으로 구현 | Streamlit, CLIP, Chroma, LangChain |
| [`ai_agent_chatbot_system`](./ai_agent_chatbot_system) | 쇼핑몰 API + 의도 분류 AI 에이전트 챗봇 | FastAPI, PostgreSQL(pgvector), Redis, LangChain, sLLM(LoRA) |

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
