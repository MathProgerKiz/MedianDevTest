from sqlalchemy import  (
        Column, 
        Integer,
        String, 
        DateTime,
)

from sqlalchemy.orm import declarative_base
import datetime

Base = declarative_base()

class Application(Base):
    __tablename__ = "applications"

    id  = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=False)
    user_name = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

