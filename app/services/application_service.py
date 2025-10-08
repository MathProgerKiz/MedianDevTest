

from typing import Optional
from db.models import Application
from repositories.application_repo import ApplicationRepo


class ApplicationService:
    def __init__(self, application_repo: ApplicationRepo):
        self.application_repo = application_repo

    async def create_application(self, application: Application):
        return await self.application_repo.create_application(application)
    
    async def get_all_applications(
            self, 
            size: int, 
            page: int, 
            user_name: Optional[str] = None
        ):
      
        applications = await self.application_repo.get_all_applications(user_name, page = page , size = size)
        return applications
          
