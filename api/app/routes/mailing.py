from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy import func, select
from sqlalchemy.exc import SQLAlchemyError, IntegrityError

# database modules
from app.database.session import AsyncSession, AsyncSessionLocal, get_db
from app.database.models import Message, EmailLog, User

# Schema
from app.schemas.message import MessageCreate, MessageProgress, MessageOut

# celery task
from app.tasks import send_email_task

router = APIRouter(prefix="/mailing", tags=["mailing"])

@router.post("/send-mail", status_code=status.HTTP_201_CREATED)
async def send_mail(message_data: MessageCreate, session: AsyncSession = Depends(get_db)):
    try:
        # 1. Create the Message
        db_message = Message(content=message_data.content)
        session.add(db_message)
        await session.flush() # Pushes to DB to get db_message.id without committing yet
        print("Message created with ID:", db_message.id)
        
        # 2. Fetch recipients
        stmt = select(User.email)
        result = await session.execute(stmt)
        emails = result.scalars().all()
        print(f"{len(emails)} recipients fetched.")
        
        # 3. Create EmailLog rows (PENDING state)
        logs = [
            EmailLog(
                recipient=email,
                status="PENDING",
                retries=0,
                message_id=db_message.id
            )
            for email in emails
        ]
        session.add_all(logs)
        print(f"{len(logs)} email logs created.")

        # 4. Atomic commit
        await session.commit()
        await session.refresh(db_message)
        
        # 5. Trigger Celery (Only happens if everything above succeeded)
        for log in logs:
            send_email_task.delay(log.id) #type: ignore
        
        return {"message": f"Email queued for message id: {db_message.id}"}
    
    except IntegrityError as e:
        await session.rollback()
        # print("Database integrity error:", e)
        raise HTTPException(status_code=400, detail="Data integrity error")
    # except SQLAlchemyError as e:
    #     await session.rollback()
    #     print(f"Database error: {e}")
    #     return {"error": "Failed to save message due to database error."}
    except Exception as e:
        await session.rollback()
        print(f"Unexpected error: {e}")
        # return {"error": "An unexpected error occurred while saving the message."}
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/{message_id}/progress", response_model=MessageProgress)
async def get_message_emailing_progress(message_id: int):
    async with AsyncSessionLocal() as session:
        stmt = select(
            func.count().label("total"),
            func.count().filter(EmailLog.status == "SENT").label("sent"),
            func.count().filter(EmailLog.status == "SENDING").label("sending"),
            func.count().filter(EmailLog.status == "FAILED").label("failed"),
        ).where(EmailLog.message_id == message_id)
        
        result = await session.execute(stmt)
        row = result.one()
        
        if row.total == 0:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Message Not Found!")
        
        progress = (row.sent / row.total) * 100
        
        return {
            "total": row.total,
            "sent": row.sent,
            "sending": row.sending,
            "failed": row.failed,
            "progress": round(progress, 2),
        }
        