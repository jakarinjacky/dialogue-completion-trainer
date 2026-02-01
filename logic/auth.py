import sqlite3
DB="database.db"

def connect():
    return sqlite3.connect(DB)

def register(u,p):
    c=connect()
    cur=c.cursor()
    cur.execute("INSERT INTO users(username,password) VALUES(?,?)",(u,p))
    c.commit()

def login(u,p):
    c=connect()
    cur=c.cursor()
    cur.execute("SELECT * FROM users WHERE username=? AND password=?",(u,p))
    return cur.fetchone()
