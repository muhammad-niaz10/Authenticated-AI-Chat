from fastapi import APIRouter, HTTPException,Depends
from app.schemas import ChatRequest
from services.llm_service import model_reply
from app.auth import verify_token,current_user
from app.models import User,ChatMessage
from .auth_routes import get_db
from sqlalchemy.orm import Session
from app.database import session





router = APIRouter()

history_router=APIRouter()

@router.post("/chat")
def chat_with_ai(data: ChatRequest ,user: User = Depends(current_user),db:Session=Depends(get_db)):

    if not data.prompt.strip():
        raise HTTPException(status_code=400, detail="Prompt cannot be empty")

    try:

        chat_hist = db.query(ChatMessage)
        reply = model_reply(data.prompt)
        message=ChatMessage(
            user_id=user.id,
            prompt=data.prompt,
            respone=reply
             )

        db.add(message)
        db.commit()
        db.refresh(message)

        return {
            "resposne": reply
        }

    except RuntimeError as e:

        raise HTTPException(status_code=500, detail=str(e))


@history_router.get("/history")
def history(user:User=Depends(current_user),db:Session=Depends(get_db)):

    data = db.query(ChatMessage).filter(ChatMessage.user_id == user.id).all()

    return data