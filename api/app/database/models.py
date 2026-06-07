from typing import List
from sqlalchemy import String, func, Integer, DateTime, ForeignKey
from sqlalchemy.orm import mapped_column, Mapped, relationship
from datetime import datetime
from .base import Base

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String)
    email: Mapped[str] = mapped_column(String)

    def __repr__(self) -> str:
        return f"<User(id={self.id}, email={self.email})>"


class EmailLog(Base):
    __tablename__ = "emaillogs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    recipient: Mapped[str] = mapped_column(String, nullable=False)
    
     # Controlled states
    status: Mapped[str] = mapped_column(String, nullable=False)
    # pending | processing | sent | failed
    
    retries: Mapped[int] = mapped_column(Integer,default=0)
    
    # Track lifecycle
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    
    sent_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), onupdate=func.now(), nullable=True)  
    
    # Error tracking
    error_message: Mapped[str] = mapped_column(String, nullable=True)
    
    # Relationship to Message
    message_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("messages.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )
    message: Mapped["Message"] = relationship("Message", back_populates="email_logs")
    
    def __repr__(self) -> str:
        return f"<EmailLog(id={self.id}, recipient={self.recipient})>"


class Message(Base):
    __tablename__ = "messages"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    content: Mapped[str] = mapped_column(String, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    # Link back to Logs
    email_logs: Mapped[List[EmailLog]] = relationship(
        "EmailLog",
        back_populates="message",
        cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<Message(id={self.id}, content={self.content[:30]}...)>"
    