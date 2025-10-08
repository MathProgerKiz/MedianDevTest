from typing import Annotated, Optional
from dishka.integrations.fastapi import FromDishka, inject

from fastapi import APIRouter, Depends
from core.kafka import publish_application
from db.schemas import ApplicationCreate
from db.base import get_db, AsyncSession

from repositories.application_repo import ApplicationRepo
from services.application_service import ApplicationService


router = APIRouter(prefix="/applications", tags=["Applications"])




@router.post("/")
async def create_application(
    application: ApplicationCreate, 
    db: AsyncSession = Depends(get_db)
):

    application_obj = await ApplicationRepo(db).create_application(application)
    await publish_application(application)
    return application_obj

@router.get("/",response_model=None)  
@inject
async def get_all_applications(
    service: FromDishka[ApplicationService],
    size: int = 10,
    page: int = 1,
    user_name: Optional[str] = None
):
    applications = await service.get_all_applications(
        size=size,
        page=page,
        user_name=user_name
    )
    return applications
