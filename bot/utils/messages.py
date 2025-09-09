class Messages:
    ERROR_CREATE_USER = "Ошибка создания пользователя"
    ERROR_USER_NOT_FOUND = "Пользователь не найден."
    ERROR_WRONG_PHONE_NUMBER = "Неверный формат номера телефона. Попробуйте снова."
    ERROR_WRONG_DATA = "Неверные данные"

    BUTTON_AUTHORIZE = "Авторизоваться"
    BUTTON_SELECT = "Выбрать"
    BUTTON_OK = "ОК"
    BUTTON_CANCEL = "Отмена"

    HELLO = "HELLO USER"

    @staticmethod
    def hello_message(NAME_CHANNEL = ''):
        first = f'Привет, здесь ты можешь преобрести/продлить подписку на канал.\n\n'
        second = f'Условия подписки:\n'
        third = f'1 месяц - 99 руб.\nДалее 990 руб/мес\n\n'
        #fourth = f'Для оформления подписки возпользуйтесь командой\n/subscribe'
        return first+second+third
    
    
    @staticmethod
    def rule_oferta():
        text = (
            f"Стоимость подписки 990 ₽ за 30 дней.\n\n"
            f"Бот запомнит вашу карту при оплате и следующие платежи будут списываться автоматически. Вы сможете отменить подписку в любой момент, написав боту команду /cancel.\n\n"
            "Нажмите кнопку чтобы перейти к оплате👇"
        )
        return text


