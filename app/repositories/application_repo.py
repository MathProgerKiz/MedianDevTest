from typing import Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from db.models import Application
from db.schemas import ApplicationCreate

class ApplicationRepo:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_application(self, application: ApplicationCreate):

        db_app = Application(
            name=application.name,
            user_name = application.user_name,
            description=application.description
        )
        self.db.add(db_app)
        await self.db.commit()
        await self.db.refresh(db_app)
        return db_app
    
    async def get_all_applications(
        self,
        user_name: Optional[str] = None,
        page: int = 1,
        size: int = 10
    ):
        offset = (page - 1) * size
        query = select(Application)

        if user_name:
            query = query.where(Application.user_name.ilike(f"%{user_name.strip()}%"))

        query = query.offset(offset).limit(size)
        print(str(query))
        result = await self.db.execute(query)
        return result.scalars().all()