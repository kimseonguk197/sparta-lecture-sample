import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm_response = ChatOpenAI(model="gpt-4.1-mini", api_key=os.getenv("OPENAI_API_KEY"))

prompt = ChatPromptTemplate.from_messages([
    ("system",
     "당신은 쇼핑몰 고객센터 상담원입니다. 아래 [참고 정책]만 근거로 답변하세요.\n"
     "참고 정책이 없거나 질문과 관련이 없으면 \"적절한 정책이 없습니다.\"라고 답하세요.\n\n"
     "[참고 정책]\n{data}"),
    ("human", "{message}"),
])

chain = prompt | llm_response | StrOutputParser()


def generate_response_langchain(user_message: str, data: str | None) -> str:
    return chain.invoke({"message": user_message, "data": data or "없음"})
