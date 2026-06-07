import time
# import asyncio

from .celery_app import celery_app

@celery_app.task
def long_task(x, y):
    time.sleep(10)
    return x + y

# def run_asyncio(coroutine):
#     return asyncio.run(coroutine)

@celery_app.task(bind=True, max_retries=3, autoretry_for=(Exception,), retry_backoff=True)
def send_email_task(self, log_id):
    
    from app.database.session import SessionLocal
    from app.database.models import EmailLog, Message
    
    with SessionLocal() as session:
        # Get the message
        log = session.get(EmailLog, log_id)
        
        if not log:
            return

        try:
            # 1. Mark "SENDING"
            log.status = "SENDING"
            session.commit()  # NO await here, it's SYNC.
            
            # 2. Get message content
            message = session.get(Message, log.message_id)
            print(f"Sending email to {log.recipient}")
            
            time.sleep(5)
            
            # 3. Mark "SENT"
            log.status = "SENT"
            session.commit()
            
            print(f"Successfully sent to {log.recipient}")
            
        except Exception as exc:
            log.status = "FAILED"
            log.retries += 1
            session.commit()
            
            raise self.retry(exc = exc, countdown=10)
        