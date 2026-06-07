import asyncio
from sqlalchemy import insert, select, func
from sqlalchemy.exc import OperationalError
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import AsyncSessionLocal
from app.database.models import User

async def is_table_empty(session: AsyncSession, model) -> bool:
    stmt = select(func.count()).select_from(model)
    result = await session.execute(stmt)
    count = result.scalar_one()
    return count == 0

async def seed_users(session):
    if await is_table_empty(session, User):
        print("Seeding Users 👤")
        
        user1 = User(name="Aarav Sharma", email="aarav.sharma@example.com")
        user2 = User(name="Ishita Gupta", email="ishita.gupta@example.com")
        user3 = User(name="Rohan Das", email="rohan.das@example.com")
        user4 = User(name="Neha Kapoor", email="neha.kapoor@example.com")
        user5 = User(name="Vikram Patel", email="vikram.patel@example.com")
        user6 = User(name="Sneha Roy", email="sneha.roy@example.com")
        user7 = User(name="Aditya Verma", email="aditya.verma@example.com")
        user8 = User(name="Pooja Nair", email="pooja.nair@example.com")
        user9 = User(name="Rahul Banerjee", email="rahul.banerjee@example.com")
        user10 = User(name="Meera Iyer", email="meera.iyer@example.com")
        
        session.add_all([user1, user2, user3, user4, user5, user6, user7, user8, user9, user10])
        await session.commit()
        print("Users seeded successfully ✅")
    else:
        print("⚠️ users already exist. Skipping.")


async def main():
    try:
        async with AsyncSessionLocal() as session:
            await seed_users(session)
            
    except OperationalError as e:
        print("Database connection failed during seeding:", e)
        
# run it with
# docker compose exec backend python scripts/seed.py

if __name__ == '__main__':
    asyncio.run(main())
    