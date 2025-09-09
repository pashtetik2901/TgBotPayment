from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

class Keyboards:

    @staticmethod
    def example_keyboard():
        return ReplyKeyboardMarkup(keyboard=[
            [
                KeyboardButton(text='Текст 1'),
                KeyboardButton(text='Текст 2'),

            ]
        ], resize_keyboard=True, one_time_keyboard=False, )
    
    @staticmethod
    def inline_cancel(user_id: int):
        return InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text='Да', callback_data=f'agree_cancel_{user_id}')],
            [InlineKeyboardButton(text='Нет', callback_data=f'disargee_cansel_{user_id}')]
        ])
    
    @staticmethod
    def inline_rule():
        return InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text='Правила📖', url='https://21match.tilda.ws/processingofpersonaldata')],
            [InlineKeyboardButton(text='✅ Я принимаю', callback_data='argee_rule')]
        ])
    
    @staticmethod
    def inline_subscribe():
        return InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text='Оплатить', callback_data='subscribe_callback')]
        ])