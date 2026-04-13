import sqlite3

class CreateDb:
    def __init__(self):
        self.con = sqlite3.connect('db.sqlite')
        self.cur = self.con.cursor()

    def con_close(self):
        self.con.close()

db = CreateDb()

# Используем существующее подключение из класса
db.cur.execute('''
    CREATE TABLE IF NOT EXISTS ice_cream (
        id INTEGER PRIMARY KEY,
        name TEXT,
        type TEXT,
        title TEXT,
        description TEXT,
        price REAL,
        is_published INTEGER,
        is_on_main INTEGER
    );
''')

# Данные (True -> 1, False -> 0)
ice_cream = [
    (1, 'Егор', 'Мужчина', 'Карамельное', 'Очень вкусное 5 из 10', 250, 1, 1),
    (2, 'Вася', 'Девушка', 'Шоколадное', 'Вкусное 4 из 10', 400, 1, 1),
    (3, 'Петя', 'Мужчина', 'Фисташковое', 'Очень вкусное 9 из 10', 150, 0, 1),
    (4, 'Иван', 'Мужчина', 'Клубничное', 'Вкусное 4 из 10', 150, 1, 0),
]

# Вставляем данные через объект db
db.cur.executemany('INSERT INTO ice_cream VALUES(?, ?, ?, ?, ?, ?, ?, ?);', ice_cream)

# Сохраняем изменения
db.con.commit()

# Закрываем соединение
db.con_close()

print("Таблица ice_cream успешно создана и данные добавлены!")

