from fastapi import FastAPI, status, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from faker import Faker
from typing import List, Optional
import random
from contextlib import asynccontextmanager
from celery.result import AsyncResult

from app.tasks import long_task

from .schemas.product import UserProfile, Product
from app.routes import users, mailing

@asynccontextmanager
async def lifespan(app: FastAPI):
    # print("Lifespan Starting up...")
    # Startup code
    # e.g., initialize database, create tables, etc.
    from sqlalchemy import text
    from sqlalchemy.exc import ProgrammingError
    from app.database.session import engine
    from app.database.base import Base
    # Import your models here to ensure they are registered with Base.metadata
    from app.database.models import User, EmailLog
    # The easiest way is test whether PostgreSQL container is connecting
    # is to run a small DB query during FastAPI startup
    try:
        async with engine.begin() as conn:
            await conn.execute(text("SELECT 1"))
            # You can also test with Base.metadata.create_all.
            
            # Wrap create_all in try/except: Ignore duplicate errors (quick fix)
            try:
                print(Base.metadata.tables.keys())
                await conn.run_sync(Base.metadata.create_all)
            except ProgrammingError as e:
                print("Tables likely already exist, creation skipped: ", e)
                
        print("✅ Database connection successful. \n ✅ DB connected and tables ensured")
        
    except Exception as e:
        print("❌ Database connection failed:", e)
        
    # IMPORTANT (WHEN NOT USING ALEMBIC): Import your models here so they register with Base.metadata
    # from app.database.models import Project, ProjectMember
    
    # Following import and Base.metadata.create_all is only needed if not using Alembic for migrations  
    # async with engine.begin() as conn:
    #     await conn.run_sync(Base.metadata.create_all)
    yield
    # Shutdown code
    # e.g., close database connections, cleanup, etc.
    await engine.dispose()
    # print("Lifespan Shutting down...")

fake = Faker()

app = FastAPI(
    lifespan=lifespan,
    description="API for a FastAPI example project.",
    version="1.0.0",
    title="FastAPI with Faker"
    )

origins = [
    "http://127.0.0.1:5173",
    "http://localhost:5173",
    "http://0.0.0.0:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/random-user", response_model=UserProfile, status_code=status.HTTP_200_OK)
async def get_random_user():
    """Generate a single random user profile."""
    return UserProfile(
        id=fake.random_int(min=1000, max=9999),
        username=fake.user_name(),
        email=fake.email(),
        job=fake.job(),
        address=fake.address(),
        bio=fake.paragraph(nb_sentences=3)
    )
    
@app.get("/random-products", response_model=List[Product], status_code=status.HTTP_200_OK)
async def get_products(count: int = Query(default=5, le=20)):
    """Generate a list of random products (max 20)."""
    products = []
    categories = ["Electronics", "Home", "Books", "Clothing"]
    
    for _ in range(count):
        products.append(
            Product(
                uuid=fake.uuid4(),
                name=fake.catch_phrase(),
                price=round(random.uniform(5.0, 500.0), 2),
                category= random.choice(categories),
                in_stock= fake.boolean()
            ))
    return products

@app.get("/health")
async def health_check():
    """Simple status check with dynamic timestamp."""
    return {
        "status": "online",
        "server_time": fake.date_time_this_year(),
        "mock_version": "1.2.3"
    }
    
@app.get("/run-task")
def run_task():
    task = long_task.delay(15, 17) # type: ignore
    return {"task_id": task.id}
    
# Since Celery tasks are asynchronous, your backend returns the task_id immediately
# so the user isn't stuck waiting for the long process to finish.
# To get the actual result, you need to create a status endpoint

@app.get("/task-status/{task_id}")
def get_task_status(task_id: str):
    # Connect to the task result
    task_result = AsyncResult(task_id)
    
    return {
        "task_id": task_id,
        "status": task_result.status,
        "is_result_ready": task_result.ready(),
        "result": task_result.result if task_result.ready() else None
    }
    
app.include_router(users.router)
app.include_router(mailing.router)
