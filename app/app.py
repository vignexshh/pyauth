from fastapi import FastAPI, Depends
from sqlalchemy import text
from app.db_dependency import get_db
from sqlalchemy.ext.asyncio import AsyncSession


app = FastAPI()

@app.get("/test-db")
async def test_db(db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(text("SELECT 1"))
        value = result.scalar()

        if value == 1:
            return {"status": "success", "message": "Connected to PostgreSQL"}
        else:
            return {"status": "error", "message": "Unexpected DB response"}

    except Exception as e:
        return {"status": "error", "message": str(e)}

