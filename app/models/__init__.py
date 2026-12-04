from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.database import Base


class Member(Base):
    __tablename__ = "members"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, nullable=False, index=True)
    password = Column(String, nullable=False)
    name = Column(String, nullable=True)
    age = Column(Integer, nullable=True)
    del_yn = Column(String(1), nullable=False, default='N')
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    chats = relationship("Chat", back_populates="member")


class Chat(Base):
    __tablename__ = "chats"

    id = Column(Integer, primary_key=True, index=True)
    member_id = Column(Integer, ForeignKey("members.id"), nullable=False)
    request = Column(String, nullable=False)
    response = Column(String, nullable=False)
    del_yn = Column(String(1), nullable=False, default='N')
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    member = relationship("Member", back_populates="chats")

