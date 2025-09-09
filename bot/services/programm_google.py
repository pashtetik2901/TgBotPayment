from bot.services.google_sheet_service import GoogleSheetsService
from bot.config import Config

gs_service = GoogleSheetsService(Config.SPREADSHEET_ID)

sheet_name = 'test_list'
headers = ['user_id', 'name', 'surname', 'email', 'number']

def get_data() -> list[dict]:
    gs_service.check_and_create_sheet(sheet_name, headers)
    data = gs_service.get_current_data(sheet_name)
    print(data)
    return data

def add_row(user_id: int, name: str, surname: str, email: str, number: str):
    gs_service.check_and_create_sheet(sheet_name, headers)

    result = get_data()

    check = False
    for row in result:
        if row.get('user_id') == user_id:
            check = True
            break
    
    if check:
        print('Такоой пользователь уже существует')
    else:
        data = {
            'user_id': user_id,
            'name': name,
            'surname': surname,
            'email': email,
            'number': number
        }

        gs_service.save_data(data, sheet_name)
        print('Пользователь добавлен')

