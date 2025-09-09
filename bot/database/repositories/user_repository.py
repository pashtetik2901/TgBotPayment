from sqlalchemy import select, and_
from bot.database.models import User
from bot.database.repositories.base import BaseRepository
from sqlalchemy.exc import IntegrityError

from datetime import datetime, timedelta


class UserRepository(BaseRepository):
    def __init__(self):
        super().__init__(User)

    async def cancel(self, user_id: int):
        stmt = select(self.model).where(self.model.user_id == user_id)
        result = await self.session.execute(stmt)
        user: User = result.scalar()
        if user:
            user.status = 'cancel'
            await self.session.commit()

    async def get_user_who_with_pay(self, time: datetime) -> list[User]:
        stmt = select(self.model).where(and_(
            self.model.last_pay >= time,
            self.model.last_pay - timedelta(days=3) <= time,
        ))
        result = await self.session.execute(stmt)
        return result.scalars().all()

    async def get_user_without_pay(self, time: datetime) -> list[User]:
        stmt = select(self.model).where(self.model.last_pay <= time)
        result = await self.session.execute(stmt)
        return result.scalars().all()

    async def update_last_pay(self, user_id: int, time: datetime, status: str = 'pay'):
        stmt = select(self.model).where(self.model.user_id == user_id)
        result = await self.session.execute(stmt)
        user: User = result.scalar()
        if user:
            if user.last_pay is None:
                user.last_pay = time
            elif user.last_pay <= datetime.now():
                user.last_pay = time
            else:
                user.last_pay = user.last_pay + timedelta(days=30)
            user.status = status
            await self.session.commit()
        else:
            print('нет такого пользователя')


    async def add_new_user(self, user_id: int, username: str):
        user = User(user_id, username, status='no_pay')
        try:
            self.session.add(user)
            await self.session.commit()
        except IntegrityError:
            print('Такой пользователь уже есть')

    async def get_by_telegram_id(self, telegram_id: int):
        stmt = select(self.model).filter_by(user_id=telegram_id)
        result = await self.session.execute(stmt)
        return result.scalars().first()

    async def get_by_username(self, username: str):
        stmt = select(self.model).filter(self.model.username.ilike(username))
        result = await self.session.execute(stmt)
        return result.scalars().first()
    
