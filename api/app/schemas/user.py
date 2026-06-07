from pydantic import Field, BaseModel

class UserBase(BaseModel):
    class Config:
        from_attributes = True
        