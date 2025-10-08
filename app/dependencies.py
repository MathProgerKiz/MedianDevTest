from contextlib import asynccontextmanager
from typing import AsyncIterable
from dishka import Provider, Scope, provide
from sqlalchemy.ext.asyncio import AsyncSession
from db.base import async_session_maker

from repositories.application_repo import ApplicationRepo
from services.application_service import ApplicationService

class AppProvider(Provider):

    @provide(scope=Scope.REQUEST)
    async def session(self) -> AsyncSession:
        async with async_session_maker() as session:
            return session

    @provide(scope=Scope.REQUEST)
    def repo(self, session: AsyncSession) -> ApplicationRepo:
        return ApplicationRepo(session)

    @provide(scope=Scope.REQUEST)
    def service(self, repo: ApplicationRepo) -> ApplicationService:
        return ApplicationService(repo)
