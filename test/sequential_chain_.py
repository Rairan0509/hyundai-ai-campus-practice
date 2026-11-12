import os #운영체제 환경변수를 다루는 기본 모듈
from dotenv import load_dotenv #.env 파일을 읽어 주는 함수
from langchain_core.prompts import PromptTemplate #프롬프트 '틀'을 만드는 클래스
from langchain_core.output_parsers import StrOutputParser # 모델 응답에서 글자만 뽑아 주는 파서
from langchain_core.runnables import RunnablePassthrough #값을 통과시키며 새 키를 붙이는 부품
from langchain_openai import ChatOpenAI #OpenAI 채팅 모델 클래스

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

openai_llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=OPENAI_API_KEY,
    temperature=0.7
)

# 프롬프트 1
# 원본 리뷰{review}를 받아 한글로 번역합니다.
# input_variables로 사용할 변수 이름을 직접 알려주는 방식
prompt1= PromptTemplate(
    input_variables=["review"],
    template="다음 숙박 시설 리뷰를 한글로 번역하세요.\n\n{review}"
)

# 프롬프트 2
#번역본{translation}을 받아 한 문장으로 요약
#from_template 은 {translation}을 자동으로 변수로 인식
prompt2= PromptTemplate.from_template(
    "다음 숙박 시설 리뷰를 한 문장으로 요약하세요.\n\n{translation}"
)

# 프롬프트 3
#번역본{translation}을 읽고 0~10점 사이의 숫자만 답하게 한다.
prompt3= PromptTemplate.from_template(
    "다음 숙박 시설 리뷰를 읽고 0점부터 10점 사이에서 부정/긍정 점수를 매기세요."
    "숫자만 답하세요.\n\n{translation}"
)

# 프롬프트 4
# 번역본이 아닌 원본{review}를 넣어야 원래 언어를 알 수 있다.
prompt4= PromptTemplate.from_template(
    "다음 숙박 시설 리뷰에 사용된 언어가 무엇인가요? 언어 이름만 답하세요.\n\n{review}"
)

# 프롬프트 5(원본 언어 사용)
# -language : 프롬프트 4가 알아낸 언어
# -summary : 프롬프트 2가 만든 요약
prompt5= PromptTemplate.from_template(
    "다음 숙박 시설 리뷰 요약에 대해 공손한 답변을 작성하세요.\n"
    "답변 언어:{language}\n"
    "리뷰 요약:{summary}"
)

# 프롬프트 6(생성된 답변을 한국어로 번역)
# 프롬프트 5가 만든 첫번째 답변을(reply1)을 받아 한국어로 번역
prompt6= PromptTemplate.from_template(
    "다음 생성된 답변을 한국어로 번역해주세요.\n리뷰 번역 {reply1}"
)

# LCEL 체인 구성
# 공식: 프롬프트 | LLM | 출력파서

# 단계 1: 리뷰 번역 체인
translate_chain_component = prompt1 | openai_llm | StrOutputParser()

# 단계 2: 번역된 리뷰 요약 체인
summarize_chain_component = prompt2 | openai_llm | StrOutputParser()

# 단계 3: 감성 점수 평가 체인
sentiment_score_chain_component = prompt3 | openai_llm | StrOutputParser()

# 단계 4: 언어 식별 체인
language_chain_component = prompt4 |openai_llm | StrOutputParser()

# 단계 5: 첫 번째 답변 (원본 언어) 생성 체인
reply1_chain_component = prompt5 | openai_llm | StrOutputParser()

# 단계 6: 두 번째 답변(한국어 번역) 생성 체인
reply2_chain_component = prompt6 | openai_llm | StrOutputParser()


# RunnablePassthrough.assign

combined_lcel_chain = (
    RunnablePassthrough.assign(
        translation= lambda x: translate_chain_component.invoke({"review": x["review"]})
    )

    | RunnablePassthrough.assign(
        summary=lambda x: summarize_chain_component.invoke({"translation": x["translation"]}),
        sentiment_score = lambda x: sentiment_score_chain_component.invoke({"translation": x["translation"]}),
        language= lambda x: language_chain_component.invoke({"review": x["review"]}),
    )

    | RunnablePassthrough.assign(
        reply1=lambda x: reply1_chain_component.invoke({
            "language": x["language"],
            "summary": x["summary"]
        })
    )

    | RunnablePassthrough.assign(
        reply2= lambda x: reply2_chain_component.invoke({"reply1": x["reply1"]})
    )
)


# 리뷰 입력

review_text = """
The hotel was clean and the staff were very helpful.
the location was convenient, close to many attractions.
However, the room was a bit small and the breakfast options were limited.
Overall, a decent stay but there is room for improvement."""

try:
    result = combined_lcel_chain.invoke(input={"review": review_text})

    print(f'translation 결과: {result.get("translation", "N/A")} \n')
    print(f'summary 결과: {result.get("summary", "N/A")}\n')
    print(f'sentiment_score 결과: {result.get("sentiment_score", "N/A")}\n')
    print(f'language 결과: {result.get("language", "N/A")}\n')
    print(f'reply1 결과: {result.get("reply1","N/A")}\n')
    print(f'reply2 결과: {result.get("reply2","N/A")}\n')

except Exception as e:
    print(f"Error: {e}")