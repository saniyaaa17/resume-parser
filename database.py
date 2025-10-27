import sqlite3

DB_NAME = "resumes.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS resumes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    filename TEXT,
                    upload_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )''')
    conn.commit()
    conn.close()
    print("Database initialized successfully.")

def log_resume(filename):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT INTO resumes (filename) VALUES (?)", (filename,))
    conn.commit()
    conn.close()

def get_resumes():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT * FROM resumes ORDER BY upload_time DESC")
    rows = c.fetchall()
    conn.close()
    return rows

  


