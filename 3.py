import sqlite3

class CreateDb:
    def __init__(self):
        self.con = sqlite3.connect('db.sqlite')
        self.cur = self.con.cursor()

    def con_close(self):
        self.con.close()

db = CreateDb()

results = db.cur.execute('''
    SELECT category, AVG(price) FROM ice_cream 
    GROUP BY category
''')


for result in results:
    print(result)

db.con_close()