from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app import models, schemas
from app.dependencies import get_db, get_current_member
from app.ai.rag.retriever import search_policy, search_policy_rdb
from app.ai.llm_use.llm_calling_langchain import generate_response_langchain

router = APIRouter(prefix="/chats", tags=["chat"])


@router.post("/vector", response_model=schemas.ChatResponse, status_code=status.HTTP_201_CREATED)
def create_chat(
    body: schemas.ChatRequest,
    db: Session = Depends(get_db),
    current_member: models.Member = Depends(get_current_member),
):
    # 벡터 유사도 검색
    context = search_policy(body.message)
    response_text = generate_response_langchain(body.message, context)
    return _save_chat(db, current_member.id, body.message, response_text)


@router.post("/rdb", response_model=schemas.ChatResponse, status_code=status.HTTP_201_CREATED)
def create_chat_rdb(
    body: schemas.ChatRequest,
    db: Session = Depends(get_db),
    current_member: models.Member = Depends(get_current_member),
):
    # 문장 text 대상 LIKE 검색
    context = search_policy_rdb(body.message)
    response_text = generate_response_langchain(body.message, context)
    return _save_chat(db, current_member.id, body.message, response_text)


def _save_chat(db: Session, member_id: int, request: str, response: str) -> models.Chat:
    chat_record = models.Chat(member_id=member_id, request=request, response=response)
    db.add(chat_record)
    db.commit()
    db.refresh(chat_record)
    return chat_record
