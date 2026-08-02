import sqlite3

def connect():
    return sqlite3.connect('users.db')

def create_table():
    with connect() as con:
        con.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tg_id TEXT UNIQUE,
            name TEXT,
            phone TEXT,
            age TEXT,   
            course TEXT
        ) 
        """)

def get_user(tg_id):
    with connect() as con:
        cur = con.cursor()
        cur.execute("""
        SELECT * FROM students WHERE tg_id=?
        """, (tg_id,))
        return cur.fetchone()

def add_user(tg_id, name, phone, age, course):
    with connect() as con:
        con.execute("""
        INSERT OR REPLACE INTO students
        (tg_id, name, phone, age, course)
        VALUES (?, ?, ?, ?, ?)
        """,(tg_id, name, phone, age, course))
        
def get_data(tg_id):
    with connect() as con:
        cur = con.cursor()
        cur.execute("""
        SELECT name, phone, age, course
        FROM students WHERE tg_id = ?
        """, (tg_id,))
        
        return cur.fetchone()
        
        
def update_name(tg_id, name):
    with connect() as con:
        con.execute("UPDATE students SET name=? WHERE tg_id=?", (name, tg_id))
        
def update_phone(tg_id, phone):
    with connect() as con:
        con.execute("UPDATE students SET phone=? WHERE tg_id=?", (phone, tg_id))
        
def update_age(tg_id, age):
    with connect() as con:
        con.execute("UPDATE students SET age=? WHERE tg_id=?", (age, tg_id))
        
def update_course(tg_id, course):
    with connect() as con:
        con.execute("UPDATE students SET course=? WHERE tg_id=?", (course, tg_id))