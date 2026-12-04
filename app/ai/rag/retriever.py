from sqlalchemy import text

from app.database import engine
from .vector_store import vector_store

# 1에 가까울수록 엄격한 필터링
SIMILARITY_THRESHOLD = 0.4


def search_policy(query: str) -> str | None:
    results = vector_store.similarity_search_with_relevance_scores(query, k=3)
    for doc, score in results:
        print(f"{score:.4f} | {doc.page_content}")
    relevant = [doc.page_content for doc, score in results if score >= SIMILARITY_THRESHOLD]
    if not relevant:
        return None
    return "\n".join(relevant)


def search_policy_rdb(query: str) -> str | None:
    # 입력한 message를 그대로 document 컬럼에 LIKE 검색
    with engine.connect() as conn:
        rows = conn.execute(
            text("SELECT document FROM langchain_pg_embedding WHERE document LIKE :query"),
            {"query": f"%{query}%"},
        ).fetchall()
    print(rows)
    if not rows:
        return None
    return "\n".join(row[0] for row in rows)
