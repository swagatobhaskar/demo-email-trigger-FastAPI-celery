from pydantic import BaseModel

class MessageCreate(BaseModel):
    content: str
    
class MessageOut(MessageCreate):
    id: int
    created_at: str

    class Config:
        from_attributes = True

class MessageProgress(BaseModel):
    total: int
    sent: int
    pending: int
    processing: int
    failed: int
    progress: float
    