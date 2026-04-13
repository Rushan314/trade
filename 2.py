import sqlite3

class CreateDb:
    def __init__(self):
        self.con = sqlite3.connect('db.sqlite')
        self.cur = self.con.cursor()

    def con_close(self):
        self.con.close()

db = CreateDb()


results = db.cur.execute('''
    SELECT MIN(price) FROM ice_cream
''')


for result in results:
    print(result)

db.con_close()

#2

class CreateDb:
    def __init__(self):
        self.con = sqlite3.connect('db.sqlite')
        self.cur = self.con.cursor()

    def con_close(self):
        self.con.close()

db = CreateDb()


results = db.cur.execute('''
    SELECT AVG(price) FROM ice_cream 
    WHERE category = 'Экзотическое'
''')


for result in results:
    print(result)

db.con_close()

#3


class CreateDb:
    def __init__(self):
        self.con = sqlite3.connect('db.sqlite')
        self.cur = self.con.cursor()

    def con_close(self):
        self.con.close()

db = CreateDb()

results = db.cur.execute('''
    SELECT SUM(price) FROM ice_cream 
    WHERE is_published = 1 AND is_on_main = 1
''')


for result in results:
    print(result)

db.con_close()