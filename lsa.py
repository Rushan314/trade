import sqlite3

class CreateDb:
    def __init__(self):
        self.con = sqlite3.connect('db.sqlite')
        self.cur = self.con.cursor()

    def con_close(self):
        self.con.close()

db = CreateDb()

# можно изменять код ниже

# Напишите SQL запрос в строке.
db.cur.execute('''
    SELECT name, description 
    FROM ice_cream 
    WHERE is_published = 1 
    ORDER BY name DESC 
    LIMIT 2 OFFSET 1
''')


for result in db.cur:
    print(result)


db.con.commit()
db.con_close()