from sqlalchemy import Column, Integer, String, JSON, Boolean, func, DateTime

from bot.database.db import Base

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, unique=True, nullable=False)
    username = Column(String, nullable=True)
    created_at = Column(DateTime, default=func.now())
    last_pay = Column(DateTime, nullable=True)
    status = Column(String, nullable=True)

    def __init__(self, user_id: int, username: str, status: str):
        self.user_id = user_id
        self.username = username
        self.status = status

    def __repr__(self):
        return f"<User(telegram_id={self.telegram_id})>"