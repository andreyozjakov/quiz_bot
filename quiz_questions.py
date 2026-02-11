from typing import List, Dict

# Данные для вопросов квиза
quiz_data: List[Dict[str, any]] = [
    {'question': 'Что такое Python?', 'options': ['Язык программирования', 'Тип данных', 'Музыкальный инструмент', 'Змея на английском'], 'correct_option': 0},
    {'question': 'Какой тип данных используется для хранения целых чисел?', 'options': ['int', 'float', 'str', 'natural'], 'correct_option': 0},
    {'question': 'Какой тип данных используется для хранения вещественных чисел?', 'options': ['int', 'float', 'str', 'natural'], 'correct_option': 1},
    {'question': 'Какой тип данных используется для хранения строк?', 'options': ['int', 'float', 'str', 'natural'], 'correct_option': 2},
    {'question': 'Что такое функция в python?', 'options': ['Тип данных', 'Вспомогательная программа внутри основной программы', 'Список', 'Запрос'], 'correct_option': 1},
    {'question': 'Что такое список?', 'options': ['list', 'Данные', 'Программа', 'Структура данных для хранения нескольких значений в одной переменной'], 'correct_option': 3},
    {'question': 'Какой из этих фреймворков поддерживает python?', 'options': ['Unity', '.NET Framework', 'FastAPI', 'Spring'], 'correct_option': 2},
    {'question': 'Какая python-библиотека предназначена для анализа данных?', 'options': ['Pandas', 'Numpy', 'Math', 'Plotly'], 'correct_option': 0},
    {'question': 'Какая python-библиотека предназначена для интерактивной визуализации данных?', 'options': ['Pandas', 'Numpy', 'Matplotlib', 'Plotly'], 'correct_option': 3},
    {'question': 'Как называется функция которая, вызывается внутри самой себя?', 'options': ['Бинарный поиск', 'Рекурсия', 'Функция не может вызываться внутри самой себя', 'Сортировка'], 'correct_option': 1}
]