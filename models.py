from sqlalchemy import Column,String,Boolean,DateTime,Integer,Text,ForeignKey
from .database import Base
import uuid
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import func
from sqlalchemy.orm import relationship


class User(Base):

    __tablename__ = "users"

    id = Column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    name=Column(String,nullable=False)
    email=Column(String,unique=True,nullable=False)
    hashed_password=Column(String,nullable=False)

    chat=relationship("ChatMessage",back_populates="owner")

class ChatMessage(Base):

    __tablename__ = "chat_history"

    id = Column(Integer,primary_key=True,index=True)
    user_id=Column(UUID(as_uuid=True),ForeignKey("users.id"))
    prompt=Column(Text)
    respone=Column(Text)
    created_at=Column(DateTime(timezone=True),server_default=func.now())

    owner = relationship("User",back_populates="chat")