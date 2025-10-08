from pydantic import BaseModel, Field
import datetime


class ApplicationCreate(BaseModel):
    name: str
    user_name: str
    description: str

class Application(BaseModel):
    id: int
    name: str
    user_name: str
    description: str
    created_at: datetime.datetime = Field(default_factory=datetime.datetime.utcnow)