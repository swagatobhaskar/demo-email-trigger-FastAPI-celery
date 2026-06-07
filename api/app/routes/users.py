from fastapi import APIRouter, status, Depends
from typing import List
from sqlalchemy import select

from app.database.models import User
from app.database.session import AsyncSession, get_db
from app.schemas import user

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/", response_model=List[user.UserBase], status_code=status.HTTP_200_OK)
async def get_all_users(session: AsyncSession = Depends(get_db)):
    try:
        stmt = select(User)
        result = await session.execute(stmt)
        return result.scalars().all()
    except Exception as e:
        print("Error fetching users:", e)
        return []
