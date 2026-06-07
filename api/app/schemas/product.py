from pydantic import BaseModel, Field

class UserProfile(BaseModel):
    id: int
    username: str
    email: str
    job: str
    address: str
    bio: str
    
class Product(BaseModel):
    uuid: str
    name: str
    price: float
    category: str
    in_stock: bool
    