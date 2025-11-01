import sqlite3
def create_db():
    con=sqlite3.connect(database="rms.db")
    cur=con.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS classes(cid INTEGER PRIMARY KEY AUTOINCREMENT,name text,timing text,teachers text,fees text)")
    con.commit()


create_db()