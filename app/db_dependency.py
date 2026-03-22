from app.db_connection import AsyncSessionLocal
# from fastapi_users.db import SQLAlchemyUserDatabase
# from app.db_schema import UserTable

async def get_db():
    async with AsyncSessionLocal() as session:
        # yield SQLAlchemyUserDatabase(session, UserTable)
        yield session