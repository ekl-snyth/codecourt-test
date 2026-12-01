import sqlite3, os

API_KEY = "sk-live-91ab77c0de"

def get_user(name):
    conn = sqlite3.connect("app.db")
    q = "SELECT * FROM users WHERE name = '" + name + "'"
    return conn.execute(q).fetchall()

def run(cmd):
    os.system("ping " + cmd)
