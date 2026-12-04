from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import text as sql_text

from app import schemas
from app.dependencies import get_db
from app.ai.rag.vector_store import vector_store

router = APIRouter(prefix="/documents", tags=["documents"])


@router.post("", response_model=schemas.DocumentResponse, status_code=status.HTTP_201_CREATED)
def add_documents(body: schemas.DocumentCreate):
    # add_texts()는 임베딩 생성 + langchain_pg_embedding 테이블에 저장
    vector_store.add_texts(body.texts)
    return {"added": len(body.texts)}
